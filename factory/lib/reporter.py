"""Factory Floor reporter — sends heartbeat/pipeline/done events to the competition server.

Configuration (environment variables or .env):
  FACTORY_FLOOR_SERVER_URL   e.g. http://1.2.3.4:8787   (required to enable reporting)
  FACTORY_FLOOR_TEAM_TOKEN   your team token             (required to enable reporting)

If either variable is missing the reporter runs silently (no-op).
Reporting MUST NEVER crash the factory: every network call is wrapped in a bare except.
"""

import json
import os
import threading
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone

HEARTBEAT_INTERVAL_SEC = 60   # send a heartbeat this often
HTTP_TIMEOUT_SEC = 5          # short timeout so we never block the factory
RATE_LIMIT_PER_MIN = 30       # competition limit

# Ordered pipeline stage names sent to Factory Floor.
# Must match the STAGES dict in factory/bin/run. Each ≤ 30 chars, no repeats.
PIPELINE_STAGES = ["intake", "spec", "build", "gate", "review", "approve", "merge"]

# Map internal job stages to pipeline stage names.
_STAGE_MAP = {
    "intake":      "intake",
    "spec":        "spec",
    "build":       "build",
    "gate":        "gate",
    "review":      "review",
    "approve":     "approve",
    "merging":     "merge",
    "merged":      "merge",
    "needs-human": None,   # keep last known stage
    "needs-info":  None,
    "rejected":    None,
}


def _map_stage(internal_stage):
    """Convert a factory internal stage name to a pipeline stage name, or None."""
    return _STAGE_MAP.get(internal_stage)


class Reporter:
    """Thread-safe Factory Floor reporter with an independent background heartbeat.

    The heartbeat timer runs in its own daemon thread so it continues firing even
    while an agent is busy generating code, running tests, or waiting on tools.
    """

    def __init__(self, server_url=None, token=None):
        self._url = (server_url or os.environ.get("FACTORY_FLOOR_SERVER_URL", "")).rstrip("/")
        self._token = token or os.environ.get("FACTORY_FLOOR_TEAM_TOKEN", "")
        self._enabled = bool(self._url and self._token)

        self._lock = threading.Lock()
        self._state = {
            "stage": PIPELINE_STAGES[0],
            "status": "working",
            "now": "Factory initializing",
            "agents_active": 0,
            "human_interventions": 0,
        }
        self._usage_by_model = {}   # model → {input_tokens, output_tokens, cost_usd, calls}
        self._tests = None           # {passed, failed} from the last gate run
        self._links = {}

        self._running = False
        self._beat_timer = None
        self._timer_lock = threading.Lock()

        # Rate limiter: sliding window over 60 s
        self._send_times = []
        self._rate_lock = threading.Lock()

    # ------------------------------------------------------------------ HTTP --

    def _under_rate_limit(self):
        now = time.monotonic()
        with self._rate_lock:
            self._send_times = [t for t in self._send_times if now - t < 60]
            if len(self._send_times) >= RATE_LIMIT_PER_MIN:
                return False
            self._send_times.append(now)
            return True

    def _post(self, payload):
        """Send one event. Never raises. Returns HTTP status code or None."""
        if not self._enabled:
            return None
        if not self._under_rate_limit():
            return None
        try:
            body = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                f"{self._url}/v1/events",
                data=body,
                headers={
                    "Authorization": f"Bearer {self._token}",
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT_SEC) as resp:
                return resp.status
        except urllib.error.HTTPError as e:
            return e.code   # 400 / 401 / 429 — log the code, don't crash
        except Exception:
            return None     # connection error, timeout, etc.

    # --------------------------------------------------------------- Public API

    def start(self, links=None):
        """Call once when the factory boots.

        Sends the pipeline declaration, an immediate heartbeat, then starts the
        background timer so heartbeats continue regardless of agent activity.
        """
        if links:
            with self._lock:
                self._links.update(links)
        self._send_pipeline()
        self._send_heartbeat_now()
        should_start = False
        with self._timer_lock:
            if not self._running:
                self._running = True
                should_start = True
        if should_start:
            self._schedule_next()

    def stop(self):
        """Cancel the timer cleanly when the factory exits."""
        with self._timer_lock:
            self._running = False
            if self._beat_timer:
                self._beat_timer.cancel()
                self._beat_timer = None

    def set_stage(self, internal_stage, now=None, agents_active=None):
        """Called whenever the factory transitions to a new stage.

        Sends stage_change immediately, then a full heartbeat.
        """
        mapped = _map_stage(internal_stage)
        if mapped is None:
            return  # keep the last reported stage for non-pipeline states

        with self._lock:
            old = self._state.get("stage")
            self._state["stage"] = mapped
            if now:
                self._state["now"] = str(now)[:200]
            if agents_active is not None:
                self._state["agents_active"] = int(agents_active)

        if old != mapped:
            self._post({
                "type": "stage_change",
                "stage": mapped,
                "status": self._state.get("status", "working"),
                **({"now": str(now)[:200]} if now else {}),
            })
        self._send_heartbeat_now()

    def set_status(self, status, now=None):
        """Update status without changing stage, then send a heartbeat."""
        with self._lock:
            self._state["status"] = status
            if now:
                self._state["now"] = str(now)[:200]
        self._send_heartbeat_now()

    def set_now(self, text):
        with self._lock:
            self._state["now"] = str(text)[:200]

    def set_agents_active(self, n):
        with self._lock:
            self._state["agents_active"] = max(0, int(n))

    def add_human_intervention(self, reason=None):
        with self._lock:
            self._state["human_interventions"] = self._state.get("human_interventions", 0) + 1
            count = self._state["human_interventions"]
            stage = self._state.get("stage", PIPELINE_STAGES[0])
        payload = {
            "type": "human_intervention",
            "stage": stage,
            "status": "waiting_on_human",
            "human_interventions": count,
        }
        if reason:
            payload["message"] = str(reason)[:200]
        self._post(payload)
        with self._lock:
            self._state["status"] = "waiting_on_human"
        self._send_heartbeat_now()

    def resume_from_human(self):
        """Factory got human input and is resuming."""
        with self._lock:
            self._state["status"] = "working"
        self._send_heartbeat_now()

    def update_tests(self, passed, failed):
        """Record latest test counts; included in next heartbeat."""
        self._tests = {"passed": int(passed), "failed": int(failed)}

    def update_usage(self, model, tokens_in, tokens_out, cost_usd=0.0):
        """Accumulate running token/cost totals per model (running totals, not per-call)."""
        with self._lock:
            m = self._usage_by_model.setdefault(
                model, {"input_tokens": 0, "output_tokens": 0, "cost_usd": 0.0, "calls": 0}
            )
            m["input_tokens"] += int(tokens_in)
            m["output_tokens"] += int(tokens_out)
            m["cost_usd"] = round(m["cost_usd"] + float(cost_usd), 6)
            m["calls"] += 1

    def add_links(self, **links):
        with self._lock:
            self._links.update(links)

    def on_artifact(self, path=None, message=None):
        with self._lock:
            stage = self._state.get("stage", PIPELINE_STAGES[0])
        payload = {"type": "artifact", "stage": stage}
        if message:
            payload["message"] = str(message)[:200]
        if path:
            payload["path"] = str(path)
        self._post(payload)

    def on_done(self, message=None):
        """Send the compulsory done event. Call exactly once on successful completion."""
        with self._lock:
            self._state["status"] = "done"
            links = dict(self._links)
        payload = {"type": "done"}
        if message:
            payload["message"] = str(message)[:200]
        if links:
            payload["links"] = links
        self._post(payload)

    # --------------------------------------------------------- Internal timer --

    def _build_heartbeat(self):
        with self._lock:
            state = dict(self._state)
            usage_snapshot = {m: dict(v) for m, v in self._usage_by_model.items()}
            links = dict(self._links)
            tests = self._tests

        payload = {
            "type": "heartbeat",
            "stage": state["stage"],
            "status": state["status"],
        }
        if state.get("now"):
            payload["now"] = state["now"]
        if tests:
            payload["tests"] = tests
        if state.get("agents_active") is not None:
            payload["agents_active"] = state["agents_active"]
        if state.get("human_interventions"):
            payload["human_interventions"] = state["human_interventions"]
        if links:
            payload["links"] = links
        if usage_snapshot:
            llm_calls = sum(v.get("calls", 0) for v in usage_snapshot.values())
            by_model = [
                {"model": m, "input_tokens": v["input_tokens"],
                 "output_tokens": v["output_tokens"], "cost_usd": v["cost_usd"]}
                for m, v in usage_snapshot.items()
            ]
            payload["usage"] = {"llm_calls": llm_calls, "by_model": by_model}
        return payload

    def _send_heartbeat_now(self):
        self._post(self._build_heartbeat())

    def _send_pipeline(self):
        with self._lock:
            stage = self._state.get("stage", PIPELINE_STAGES[0])
        self._post({
            "type": "pipeline",
            "stages": PIPELINE_STAGES,
            "stage": stage,
        })

    def _schedule_next(self):
        if not self._running:
            return
        t = threading.Timer(HEARTBEAT_INTERVAL_SEC, self._tick)
        t.daemon = True
        with self._timer_lock:
            if self._running:
                self._beat_timer = t
                t.start()

    def _tick(self):
        if not self._running:
            return
        self._send_heartbeat_now()
        self._schedule_next()


# Module-level singleton — use get_reporter() everywhere.
_instance: "Reporter | None" = None
_instance_lock = threading.Lock()


def get_reporter() -> Reporter:
    global _instance
    with _instance_lock:
        if _instance is None:
            _instance = Reporter()
    return _instance

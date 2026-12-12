"""Factory execution logger — appends structured JSONL to logs/factory-execution.log.

Mandatory security guarantee: secrets are NEVER written to the log file.
The redact() function strips known secret keys and bearer tokens before any write.

This module never raises. A logging failure must not crash the factory.
"""

import json
import re
import threading
from datetime import datetime, timezone
from pathlib import Path

# Resolved at import time; can be overridden via FactoryLogger(path=...) for tests.
_DEFAULT_LOG_PATH = Path(__file__).resolve().parents[2] / "logs" / "factory-execution.log"

# Secret key names (case-insensitive match against dict keys).
_SECRET_KEYS = frozenset({
    "token", "api_key", "apikey", "api-key", "password", "passwd", "secret",
    "credential", "credentials", "bearer", "authorization", "auth",
    "access_token", "refresh_token", "client_secret", "private_key",
    "factory_floor_team_token", "factory_floor_server_url",
    "openrouter_api_key", "openai_api_key", "anthropic_api_key",
    "key",   # generic "key" fields often hold secrets
})

# Regex to scrub bearer tokens embedded in strings.
_BEARER_RE = re.compile(r"Bearer\s+\S+", re.IGNORECASE)
# Regex to scrub Authorization header values.
_AUTH_HEADER_RE = re.compile(r"(authorization\s*:\s*)\S+", re.IGNORECASE)


def _is_secret_key(key: str) -> bool:
    return key.strip().lower().replace("-", "_") in _SECRET_KEYS


def redact(value, _key: str = ""):
    """Recursively redact sensitive values. Safe to call on any object."""
    try:
        if isinstance(value, dict):
            return {k: redact(v, k) for k, v in value.items()}
        if isinstance(value, (list, tuple)):
            return type(value)(redact(item) for item in value)
        if isinstance(value, str):
            if _is_secret_key(_key):
                return "[REDACTED]"
            value = _BEARER_RE.sub("Bearer [REDACTED]", value)
            value = _AUTH_HEADER_RE.sub(r"\1[REDACTED]", value)
            return value
        return value
    except Exception:
        return "[REDACTED]"


class FactoryLogger:
    """Append-only, thread-safe, secret-safe structured log writer."""

    def __init__(self, path=None):
        self._path = Path(path) if path else _DEFAULT_LOG_PATH
        self._lock = threading.Lock()
        self._ensure_dir()

    def _ensure_dir(self):
        try:
            self._path.parent.mkdir(parents=True, exist_ok=True)
        except Exception:
            pass

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    def log(self, event: str, **fields):
        """Append one JSONL entry. Never raises."""
        try:
            safe = redact(fields)
            entry = {"ts": self._now(), "event": str(event), **safe}
            line = json.dumps(entry, default=str) + "\n"
            with self._lock:
                with self._path.open("a", encoding="utf-8") as fh:
                    fh.write(line)
        except Exception:
            pass  # a log failure must never crash the factory

    # ---- Convenience wrappers ------------------------------------------------

    def startup(self, concurrency=None, issues_count=None, config_keys=None):
        self.log("startup", concurrency=concurrency,
                 issues_count=issues_count, config_keys=config_keys)

    def shutdown(self, jobs_merged=0, jobs_rejected=0):
        self.log("shutdown", jobs_merged=jobs_merged, jobs_rejected=jobs_rejected)

    def stage_change(self, job_id: str, from_stage: str, to_stage: str):
        self.log("stage_change", job_id=job_id, from_stage=from_stage, to_stage=to_stage)

    def job_created(self, job_id: str, issue_number):
        self.log("job_created", job_id=job_id, issue=issue_number)

    def job_merged(self, job_id: str, pr=None, branch=None):
        self.log("job_merged", job_id=job_id, pr=pr, branch=branch)

    def job_rejected(self, job_id: str, reason=""):
        self.log("job_rejected", job_id=job_id, reason=reason)

    def job_failed(self, job_id: str, stage: str, reason=""):
        self.log("job_failed", job_id=job_id, stage=stage, reason=reason)

    def agent_start(self, job_id: str, role: str, model: str, round_n=None):
        self.log("agent_start", job_id=job_id, role=role, model=model, round=round_n)

    def agent_done(self, job_id: str, role: str, model: str, ok: bool,
                   tokens_in=0, tokens_out=0, cost_usd=0.0,
                   duration_ms=0, steps=0, tool_calls=0, error=None):
        self.log("agent_done", job_id=job_id, role=role, model=model, ok=ok,
                 tokens_in=tokens_in, tokens_out=tokens_out, cost_usd=cost_usd,
                 duration_ms=duration_ms, steps=steps, tool_calls=tool_calls,
                 error=error)

    def gate_result(self, job_id: str, round_n: int, verdict: str,
                    passed=0, failed=0):
        self.log("gate_result", job_id=job_id, round=round_n,
                 verdict=verdict, passed=passed, failed=failed)

    def human_intervention(self, job_id: str, reason=""):
        self.log("human_intervention", job_id=job_id, reason=reason)

    def human_resumed(self, job_id: str):
        self.log("human_resumed", job_id=job_id)

    def reporter_sent(self, event_type: str, status_code=None, error=None):
        """Log that a Factory Floor report was attempted (never logs the token)."""
        self.log("reporter_sent", event_type=event_type,
                 status_code=status_code, error=error)

    def error(self, message: str, **fields):
        self.log("error", message=message, **fields)

    def factory_done(self, jobs_merged=0, jobs_rejected=0, total_issues=0):
        self.log("factory_done", jobs_merged=jobs_merged,
                 jobs_rejected=jobs_rejected, total_issues=total_issues)


# Module-level singleton.
_instance: "FactoryLogger | None" = None
_instance_lock = threading.Lock()


def get_logger(path=None) -> FactoryLogger:
    global _instance
    with _instance_lock:
        if _instance is None:
            _instance = FactoryLogger(path=path)
    return _instance

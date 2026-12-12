"""Tests for factory/lib/reporter.py

Monkey-patches Reporter._post directly so no network calls are made.
This avoids Windows DNS-hang issues with fake hostnames.

Run with: python -m pytest factory/tests/test_reporter.py -v
      or: python -m unittest factory.tests.test_reporter
"""

import json
import sys
import threading
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
import reporter as reporter_module
from reporter import Reporter, PIPELINE_STAGES


def _make_reporter():
    """Return a Reporter with real credentials but _post monkey-patched to no-op."""
    r = Reporter(
        server_url="http://fake-factory.internal",
        token="test-token",
    )
    return r


def _capture(r):
    """Attach a capture list to r._post and return the list."""
    sent = []

    def fake_post(payload):
        sent.append(payload)
        return 202

    r._post = fake_post
    return sent


# ---------------------------------------------------------------------------
# Pipeline events
# ---------------------------------------------------------------------------

class TestReporterPipeline(unittest.TestCase):

    def setUp(self):
        self.r = _make_reporter()
        self.sent = _capture(self.r)

    def tearDown(self):
        self.r.stop()

    def test_start_sends_pipeline(self):
        self.r.start()
        types = [p["type"] for p in self.sent]
        self.assertIn("pipeline", types)

    def test_pipeline_has_valid_stages(self):
        self.r.start()
        pipeline_events = [p for p in self.sent if p["type"] == "pipeline"]
        self.assertTrue(pipeline_events, "No pipeline event sent")
        stages = pipeline_events[0]["stages"]
        self.assertGreater(len(stages), 0)
        self.assertLessEqual(len(stages), 20)
        for s in stages:
            self.assertLessEqual(len(s), 30, f"Stage name too long: {s!r}")
        self.assertEqual(len(stages), len(set(stages)), "Stage names must be unique")

    def test_pipeline_stage_is_in_stages(self):
        self.r.start()
        pipeline_events = [p for p in self.sent if p["type"] == "pipeline"]
        self.assertTrue(pipeline_events)
        event = pipeline_events[0]
        self.assertIn(event["stage"], event["stages"])

    def test_start_sends_initial_heartbeat(self):
        self.r.start()
        types = [p["type"] for p in self.sent]
        self.assertIn("heartbeat", types)


# ---------------------------------------------------------------------------
# Heartbeat events
# ---------------------------------------------------------------------------

class TestReporterHeartbeat(unittest.TestCase):

    def setUp(self):
        self.r = _make_reporter()
        self.sent = _capture(self.r)

    def tearDown(self):
        self.r.stop()

    def test_heartbeat_contains_stage_and_status(self):
        self.r.start()
        hb = [p for p in self.sent if p["type"] == "heartbeat"]
        self.assertTrue(hb)
        self.assertIn("stage", hb[0])
        self.assertIn("status", hb[0])

    def test_stage_change_sends_immediate_heartbeat(self):
        self.r.start()
        before = len(self.sent)
        self.r.set_stage("spec", now="Writing spec")
        after = len(self.sent)
        self.assertGreater(after, before, "set_stage should trigger an immediate heartbeat")

    def test_stage_change_sends_stage_change_event(self):
        self.r.start()
        self.sent.clear()
        self.r.set_stage("build")
        types = [p["type"] for p in self.sent]
        self.assertIn("stage_change", types)

    def test_reported_stage_is_always_valid(self):
        self.r.start()
        self.r.set_stage("gate")
        for event in self.sent:
            if "stage" in event and "stages" not in event:
                self.assertIn(event["stage"], PIPELINE_STAGES,
                              f"stage {event['stage']!r} not in pipeline stages")

    def test_status_values_are_valid(self):
        valid = {"working", "blocked", "waiting_on_human", "done"}
        self.r.start()
        for event in self.sent:
            if "status" in event:
                self.assertIn(event["status"], valid,
                              f"Invalid status: {event['status']!r}")

    def test_now_field_max_200_chars(self):
        self.r.set_now("x" * 300)
        self.r.start()
        for event in self.sent:
            if "now" in event:
                self.assertLessEqual(len(event["now"]), 200)

    def test_background_timer_continues_during_long_task(self):
        """Heartbeat timer fires independently of a blocking main thread."""
        saved = reporter_module.HEARTBEAT_INTERVAL_SEC
        reporter_module.HEARTBEAT_INTERVAL_SEC = 0.15
        try:
            r2 = _make_reporter()
            sent2 = _capture(r2)
            r2.start()
            time.sleep(0.5)
            beats = [p for p in sent2 if p["type"] == "heartbeat"]
            self.assertGreaterEqual(len(beats), 2, "Expected ≥2 heartbeats in 0.5s with 0.15s interval")
            r2.stop()
        finally:
            reporter_module.HEARTBEAT_INTERVAL_SEC = saved

    def test_stop_cancels_timer(self):
        self.r.start()
        self.r.stop()
        self.assertFalse(self.r._running)


# ---------------------------------------------------------------------------
# Done event
# ---------------------------------------------------------------------------

class TestReporterDone(unittest.TestCase):

    def setUp(self):
        self.r = _make_reporter()
        self.sent = _capture(self.r)

    def tearDown(self):
        self.r.stop()

    def test_done_event_is_sent(self):
        self.r.start()
        self.r.on_done("All issues merged")
        done = [p for p in self.sent if p["type"] == "done"]
        self.assertTrue(done, "done event was not sent")

    def test_done_event_has_message(self):
        self.r.on_done("Load planner shipped, 44/44 tests passing")
        done = [p for p in self.sent if p["type"] == "done"]
        self.assertTrue(done)
        self.assertIn("message", done[0])

    def test_done_sets_status_done(self):
        self.r.on_done()
        with self.r._lock:
            self.assertEqual(self.r._state["status"], "done")


# ---------------------------------------------------------------------------
# Error handling — reporter must NEVER crash the factory
# ---------------------------------------------------------------------------

class TestReporterErrorHandling(unittest.TestCase):
    """Reporter must never crash the factory, regardless of server behaviour.

    These tests let the real _post() run so its try/except is exercised;
    urlopen is patched to raise immediately (no actual network call).
    """

    def test_timeout_does_not_crash(self):
        from unittest.mock import patch
        r = Reporter(server_url="http://fake-factory.internal", token="tok")
        with patch("urllib.request.urlopen", side_effect=TimeoutError("timed out")):
            try:
                r.start()
                r.on_done()
                r.stop()
            except Exception as exc:
                self.fail(f"Reporter raised an exception on timeout: {exc}")

    def test_server_500_does_not_crash(self):
        import urllib.error
        from unittest.mock import patch
        r = Reporter(server_url="http://fake-factory.internal", token="tok")
        err = urllib.error.HTTPError(
            url="http://fake/v1/events", code=500,
            msg="Internal Server Error", hdrs=None, fp=None,
        )
        with patch("urllib.request.urlopen", side_effect=err):
            try:
                r.start()
                r.stop()
            except Exception as exc:
                self.fail(f"Reporter raised with 500: {exc}")

    def test_server_401_does_not_crash(self):
        import urllib.error
        from unittest.mock import patch
        r = Reporter(server_url="http://fake-factory.internal", token="tok")
        err = urllib.error.HTTPError(
            url="http://fake/v1/events", code=401,
            msg="Unauthorized", hdrs=None, fp=None,
        )
        with patch("urllib.request.urlopen", side_effect=err):
            try:
                r.start()
                r.stop()
            except Exception as exc:
                self.fail(f"Reporter raised with 401: {exc}")

    def test_server_429_does_not_crash(self):
        import urllib.error
        from unittest.mock import patch
        r = Reporter(server_url="http://fake-factory.internal", token="tok")
        err = urllib.error.HTTPError(
            url="http://fake/v1/events", code=429,
            msg="Too Many Requests", hdrs=None, fp=None,
        )
        with patch("urllib.request.urlopen", side_effect=err):
            try:
                for _ in range(5):
                    r._post({"type": "heartbeat"})
            except Exception as exc:
                self.fail(f"Reporter raised with 429: {exc}")
            r.stop()

    def test_missing_config_is_noop(self):
        """No server URL means reporter is disabled; no crash, no network call."""
        r = Reporter(server_url="", token="")
        self.assertFalse(r._enabled)
        try:
            r.start()
            r.set_stage("build")
            r.on_done()
            r.stop()
        except Exception as exc:
            self.fail(f"No-op reporter raised: {exc}")


# ---------------------------------------------------------------------------
# Rate limiting
# ---------------------------------------------------------------------------

class TestReporterRateLimit(unittest.TestCase):

    def test_rate_limit_not_exceeded(self):
        r = _make_reporter()
        call_count = [0]

        def counting_post(payload):
            call_count[0] += 1
            return 202

        # Bypass the Reporter._post monkey-patch and test _under_rate_limit directly.
        # We need to call the original _post logic minus the network; use a real post
        # but intercept at urlopen level via the rate limiter itself.
        # Simpler: test via _under_rate_limit only.
        allowed = sum(1 for _ in range(50) if r._under_rate_limit())
        r.stop()
        self.assertLessEqual(allowed, reporter_module.RATE_LIMIT_PER_MIN,
                             "Rate limit was exceeded")

    def test_rate_limit_resets_after_a_minute(self):
        r = _make_reporter()
        # Exhaust the rate
        for _ in range(reporter_module.RATE_LIMIT_PER_MIN):
            r._under_rate_limit()
        # Fake a minute passing
        with r._rate_lock:
            r._send_times = [t - 61 for t in r._send_times]
        # Should be allowed again
        allowed = r._under_rate_limit()
        r.stop()
        self.assertTrue(allowed, "Should be able to send after rate window resets")


# ---------------------------------------------------------------------------
# Human intervention
# ---------------------------------------------------------------------------

class TestReporterHumanIntervention(unittest.TestCase):

    def setUp(self):
        self.r = _make_reporter()
        self.sent = _capture(self.r)

    def tearDown(self):
        self.r.stop()

    def test_human_intervention_event_sent(self):
        self.r.add_human_intervention("Need spec clarification")
        events = [p for p in self.sent if p["type"] == "human_intervention"]
        self.assertTrue(events)

    def test_human_intervention_sets_status_waiting(self):
        self.r.add_human_intervention()
        with self.r._lock:
            self.assertEqual(self.r._state["status"], "waiting_on_human")

    def test_human_intervention_counter_increments(self):
        self.r.add_human_intervention()
        self.r.add_human_intervention()
        with self.r._lock:
            self.assertEqual(self.r._state["human_interventions"], 2)


if __name__ == "__main__":
    unittest.main()

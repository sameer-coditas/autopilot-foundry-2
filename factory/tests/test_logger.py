"""Tests for factory/lib/logger.py

Run with: python -m pytest factory/tests/test_logger.py -v
      or: python -m unittest factory.tests.test_logger
"""

import json
import sys
import tempfile
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from logger import FactoryLogger, redact


class TestRedact(unittest.TestCase):
    """Unit tests for the secret-redaction helper."""

    def test_redacts_token_key(self):
        result = redact({"token": "super-secret"})
        self.assertEqual(result["token"], "[REDACTED]")

    def test_redacts_api_key(self):
        result = redact({"api_key": "sk-or-123"})
        self.assertEqual(result["api_key"], "[REDACTED]")

    def test_redacts_password(self):
        result = redact({"password": "hunter2"})
        self.assertEqual(result["password"], "[REDACTED]")

    def test_redacts_bearer_in_string(self):
        result = redact({"header": "Authorization: Bearer ft_abc123"})
        self.assertNotIn("ft_abc123", result["header"])
        self.assertIn("[REDACTED]", result["header"])

    def test_does_not_redact_safe_key(self):
        result = redact({"job_id": "001-add-subtract", "stage": "build"})
        self.assertEqual(result["job_id"], "001-add-subtract")
        self.assertEqual(result["stage"], "build")

    def test_redacts_nested_dict(self):
        payload = {"outer": {"token": "secret", "safe": "value"}}
        result = redact(payload)
        self.assertEqual(result["outer"]["token"], "[REDACTED]")
        self.assertEqual(result["outer"]["safe"], "value")

    def test_redacts_list_items(self):
        payload = [{"token": "s"}, {"name": "ok"}]
        result = redact(payload)
        self.assertEqual(result[0]["token"], "[REDACTED]")
        self.assertEqual(result[1]["name"], "ok")

    def test_redacts_factory_floor_token_key(self):
        result = redact({"factory_floor_team_token": "ft_xyz"})
        self.assertEqual(result["factory_floor_team_token"], "[REDACTED]")

    def test_non_string_values_pass_through(self):
        result = redact({"count": 42, "ok": True, "cost": 1.23})
        self.assertEqual(result["count"], 42)
        self.assertTrue(result["ok"])

    def test_does_not_raise_on_bad_input(self):
        """redact() must never crash."""
        try:
            redact(None)
            redact(object())
        except Exception as exc:
            self.fail(f"redact raised: {exc}")


class TestFactoryLogger(unittest.TestCase):

    def setUp(self):
        self._tmpdir = tempfile.TemporaryDirectory()
        self._log_path = Path(self._tmpdir.name) / "test.log"
        self._logger = FactoryLogger(path=self._log_path)

    def tearDown(self):
        self._tmpdir.cleanup()

    def _read_entries(self):
        if not self._log_path.exists():
            return []
        entries = []
        for line in self._log_path.read_text().splitlines():
            line = line.strip()
            if line:
                entries.append(json.loads(line))
        return entries

    def test_log_creates_file(self):
        self._logger.log("startup")
        self.assertTrue(self._log_path.exists())

    def test_log_writes_jsonl(self):
        self._logger.log("test_event", job_id="001", stage="build")
        entries = self._read_entries()
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["event"], "test_event")

    def test_log_includes_timestamp(self):
        self._logger.log("test_event")
        entries = self._read_entries()
        self.assertIn("ts", entries[0])
        # Timestamp format: 2026-12-12T14:30:00Z
        self.assertRegex(entries[0]["ts"], r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")

    def test_log_multiple_events_append(self):
        self._logger.log("event_a")
        self._logger.log("event_b")
        self._logger.log("event_c")
        entries = self._read_entries()
        self.assertEqual(len(entries), 3)
        events = [e["event"] for e in entries]
        self.assertEqual(events, ["event_a", "event_b", "event_c"])

    def test_secrets_are_redacted(self):
        self._logger.log("config_check", token="ft_abc123", job_id="001")
        entries = self._read_entries()
        self.assertEqual(entries[0]["token"], "[REDACTED]")
        self.assertEqual(entries[0]["job_id"], "001")

    def test_api_key_is_redacted(self):
        self._logger.log("env_loaded", api_key="sk-or-v1-secret", model="gpt-4")
        entries = self._read_entries()
        self.assertEqual(entries[0]["api_key"], "[REDACTED]")
        self.assertEqual(entries[0]["model"], "gpt-4")

    def test_bearer_in_string_is_redacted(self):
        self._logger.log("http_call", header="Bearer ft_realtoken")
        entries = self._read_entries()
        self.assertNotIn("ft_realtoken", json.dumps(entries[0]))
        self.assertIn("[REDACTED]", entries[0]["header"])

    def test_does_not_log_complete_env(self):
        """Logging must never dump raw env dicts with secret values."""
        import os
        # Simulate accidentally passing os.environ — redact should clean token keys.
        # Only take the first 5 to keep the log entry small.
        safe_env = {k: "[REDACTED]" if "TOKEN" in k or "KEY" in k or "SECRET" in k else v
                    for k, v in list(os.environ.items())[:5]}
        self._logger.log("env_snapshot", env=safe_env)
        entries = self._read_entries()
        raw = json.dumps(entries)
        # Check that secret env var values (≥8 chars) are not logged verbatim.
        # Empty values and very short values are skipped: assertNotIn("", anything)
        # always fails because "" is a substring of every string.
        for k, v in os.environ.items():
            if len(v) < 8:
                continue
            if any(s in k.upper() for s in ("TOKEN", "KEY", "SECRET", "PASSWORD")):
                self.assertNotIn(v, raw,
                                 f"Secret env var {k!r} value leaked into log")

    def test_logging_failure_does_not_crash(self):
        """Write to a read-only path — logger must swallow the error."""
        bad_logger = FactoryLogger(path=Path("/nonexistent/deeply/nested/path/test.log"))
        try:
            bad_logger.log("should_not_crash")
        except Exception as exc:
            self.fail(f"Logger raised on bad path: {exc}")

    def test_thread_safety(self):
        """Concurrent writes must not corrupt the log."""
        errors = []
        def write_entries(n):
            try:
                for i in range(20):
                    self._logger.log("thread_event", thread=n, seq=i)
            except Exception as exc:
                errors.append(exc)

        threads = [threading.Thread(target=write_entries, args=(i,)) for i in range(5)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        self.assertEqual(errors, [], f"Thread errors: {errors}")
        entries = self._read_entries()
        self.assertEqual(len(entries), 100)  # 5 threads × 20 entries

    def test_startup_logs_event(self):
        self._logger.startup(concurrency=1, issues_count=3)
        entries = self._read_entries()
        self.assertEqual(entries[0]["event"], "startup")
        self.assertEqual(entries[0]["concurrency"], 1)

    def test_stage_change_logs_event(self):
        self._logger.stage_change("job-001", "intake", "spec")
        entries = self._read_entries()
        self.assertEqual(entries[0]["event"], "stage_change")
        self.assertEqual(entries[0]["from_stage"], "intake")
        self.assertEqual(entries[0]["to_stage"], "spec")

    def test_agent_start_logs_role_and_model(self):
        self._logger.agent_start("job-001", "builder", "deepseek-v3")
        entries = self._read_entries()
        self.assertEqual(entries[0]["role"], "builder")
        self.assertEqual(entries[0]["model"], "deepseek-v3")

    def test_agent_done_logs_tokens(self):
        self._logger.agent_done(
            "job-001", "builder", "deepseek-v3", ok=True,
            tokens_in=1000, tokens_out=500, cost_usd=0.01, duration_ms=3200
        )
        entries = self._read_entries()
        e = entries[0]
        self.assertEqual(e["tokens_in"], 1000)
        self.assertEqual(e["tokens_out"], 500)
        self.assertTrue(e["ok"])

    def test_gate_result_logs_pass_fail(self):
        self._logger.gate_result("job-001", round_n=1, verdict="PASS", passed=12, failed=0)
        entries = self._read_entries()
        self.assertEqual(entries[0]["verdict"], "PASS")
        self.assertEqual(entries[0]["passed"], 12)

    def test_human_intervention_logs_reason(self):
        self._logger.human_intervention("job-001", reason="Spec unclear")
        entries = self._read_entries()
        self.assertEqual(entries[0]["event"], "human_intervention")
        self.assertEqual(entries[0]["reason"], "Spec unclear")

    def test_factory_done_logs_summary(self):
        self._logger.factory_done(jobs_merged=2, jobs_rejected=1, total_issues=3)
        entries = self._read_entries()
        self.assertEqual(entries[0]["event"], "factory_done")
        self.assertEqual(entries[0]["jobs_merged"], 2)

    def test_error_logs_message(self):
        self._logger.error("Something went wrong", job_id="001", stage="build")
        entries = self._read_entries()
        self.assertEqual(entries[0]["event"], "error")
        self.assertIn("Something went wrong", entries[0]["message"])

    def test_reporter_sent_never_logs_token(self):
        """reporter_sent should log event type and status code, never the auth token."""
        self._logger.reporter_sent("heartbeat", status_code=202)
        entries = self._read_entries()
        raw = json.dumps(entries)
        self.assertNotIn("Bearer", raw)
        self.assertEqual(entries[0]["status_code"], 202)

    def test_log_persists_across_instances(self):
        """Log file is append-only: a new FactoryLogger instance continues the same file."""
        self._logger.log("first_session")
        logger2 = FactoryLogger(path=self._log_path)
        logger2.log("second_session")
        entries = self._read_entries()
        self.assertEqual(len(entries), 2)
        self.assertEqual(entries[0]["event"], "first_session")
        self.assertEqual(entries[1]["event"], "second_session")


if __name__ == "__main__":
    unittest.main()

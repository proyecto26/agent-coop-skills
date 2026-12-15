"""Exercise the released watcher without credentials, network access or real sleeps."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("watch", ROOT / "skills/player-one/scripts/watch.py")
watch = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(watch)


class WatchTests(unittest.TestCase):
    def setUp(self):
        self.record = dict(id="pr", state="OPEN", baseRefOid="base", headRefOid="a",
                           statusCheckRollup=[{"status": "PENDING"}])
        self.comments = [[{"body": "private text"}], [{"body": "later page"}]]
        self.reviews = [[]]
        self.inline = [[]]
        self.calls = []
        self.now = 0

        def run(command, **kwargs):
            self.calls.append(command)
            self.assertGreater(kwargs["timeout"], 0)
            self.assertNotIn("shell", kwargs)
            self.assertEqual(command[0], "gh")
            if command[1] in ("issue", "pr"):
                self.assertEqual(command[2], "view")
                body = self.record
            else:
                self.assertEqual(command[1:6], ["api", "--method", "GET", "--paginate", "--slurp"])
                endpoint = command[-1]
                body = (self.comments if "/issues/" in endpoint else
                        self.reviews if "/reviews?" in endpoint else self.inline)
            return subprocess.CompletedProcess(command, 0, stdout=json.dumps(body).encode())

        for obj, name, fn in ((watch.subprocess, "run", run),
                              (watch.time, "monotonic", lambda: self.now),
                              (watch.time, "sleep", self.advance)):
            mock = patch.object(obj, name, fn)
            mock.start()
            self.addCleanup(mock.stop)

    def advance(self, seconds):
        self.now += seconds

    def observe(self, since=None, seconds=65):
        return watch.watch("owner/repo", 4, True, since, seconds)

    def test_changes(self):
        for change in [lambda: self.comments[1][0].update(body="edited"),
                       lambda: self.inline[0].append({"id": 42}),
                       lambda: self.reviews[0].append({"state": "APPROVED"}),
                       lambda: self.record.update(headRefOid="b"),
                       lambda: self.record.update(baseRefOid="new"),
                       lambda: self.record["statusCheckRollup"][0].update(status="SUCCESS")]:
            before = self.observe()
            change()
            after = self.observe(before["digest"])
            self.assertEqual(after["event"], "changed")
            self.assertNotIn("private text", json.dumps(after))

    def test_terminal(self):
        for state in ("CLOSED", "MERGED"):
            self.record.update(state=state)
            self.assertEqual(self.observe()["event"], "terminal")

    def test_deadline(self):
        before = self.observe()
        self.assertEqual(self.observe(before["digest"])["event"], "timeout")
        self.assertEqual(self.now, 65)

    def test_poll(self):
        before = self.observe()

        def wake(seconds):
            self.advance(seconds)
            self.comments.append([{"body": "fixed"}])

        with patch.object(watch.time, "sleep", wake):
            self.assertEqual(self.observe(before["digest"])["event"], "changed")
        self.assertEqual(self.now, 30)

    def test_issue(self):
        self.record = dict(id="issue", state="OPEN")
        result = watch.watch("owner/repo", 4, False, None, 30)
        self.assertEqual(result["event"], "snapshot")
        self.assertEqual(len(self.calls), 2)
        self.assertIsNone(result["head"])

    def test_error_redaction(self):
        error = io.StringIO()
        with patch.object(watch.sys, "argv", ["watch.py", "owner/repo", "--pr", "4"]), \
                patch.object(watch.subprocess, "run", side_effect=OSError("private text")), \
                contextlib.redirect_stderr(error):
            self.assertEqual(watch.main(), 1)
        self.assertNotIn("private text", error.getvalue())

    def test_incomplete_snapshot(self):
        del self.record["headRefOid"]
        with self.assertRaises(ValueError):
            self.observe()

    def test_bad_arguments(self):
        for args in [["repo/..", "--issue", "1"], ["o/r", "--pr", "0"],
                     ["o/r", "--pr", "1", "--seconds", "1801"],
                     ["o/r", "--issue", "1", "--since", "invalid"]]:
            with patch.object(watch.sys, "argv", ["watch.py", *args]), \
                    contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                watch.main()
        self.assertEqual(self.calls, [])

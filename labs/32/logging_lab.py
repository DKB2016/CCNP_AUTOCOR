import json
import logging
import unittest

ALLOWED = {"build", "prevalidation", "deploy", "postvalidation"}

def event(run, stage, ok):
    if not isinstance(run, str) or not run.isascii() or not run.isalnum() or len(run) > 32:
        raise ValueError("invalid run ID")
    if stage not in ALLOWED or type(ok) is not bool:
        raise ValueError("invalid event")
    return {"run": run, "stage": stage, "ok": ok}

def emit(logger, run, stage, ok):
    record = event(run, stage, ok)
    logger.log(logging.INFO if ok else logging.ERROR,
               json.dumps(record, sort_keys=True))

def diagnose(records, run):
    order = ["build", "prevalidation", "deploy", "postvalidation"]
    selected = [r for r in records if r["run"] == run]
    for index, stage in enumerate(order):
        if index >= len(selected):
            return "missing:" + stage
        row = selected[index]
        if row["stage"] != stage:
            return "unexpected:" + row["stage"]
        if row["ok"] is not True:
            return "failed:" + stage
    return "success" if len(selected) == len(order) else "unexpected:extra"

class Tests(unittest.TestCase):
    def test_logging(self):
        logger = logging.getLogger("lab32")
        with self.assertLogs(logger, level="INFO") as captured:
            emit(logger, "run1", "deploy", False)
        self.assertEqual(captured.records[0].levelno, logging.ERROR)
        self.assertEqual(json.loads(captured.records[0].getMessage()),
                         event("run1", "deploy", False))

    def test_injection(self):
        with self.assertRaises(ValueError):
            event("run\n1", "build", True)

    def test_failure(self):
        rows = [event("run1", "build", True),
                event("run2", "build", False),
                event("run1", "prevalidation", False)]
        self.assertEqual(diagnose(rows, "run1"), "failed:prevalidation")

    def test_missing(self):
        self.assertEqual(diagnose([], "run1"), "missing:build")

    def test_success(self):
        rows = [event("run1", s, True) for s in
                ["build", "prevalidation", "deploy", "postvalidation"]]
        self.assertEqual(diagnose(rows, "run1"), "success")
        self.assertEqual(diagnose(rows + rows[:1], "run1"), "unexpected:extra")

if __name__ == "__main__":
    unittest.main()

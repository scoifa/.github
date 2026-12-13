import json
import subprocess
import sys
import unittest
from pathlib import Path

HOOK = Path(__file__).with_name("project_hook.py")


def finish(message, *, retried=False):
    process = subprocess.run(
        [sys.executable, str(HOOK), "SubagentStop"],
        input=json.dumps({"last_assistant_message": message, "stop_hook_active": retried}),
        capture_output=True,
        text=True,
        timeout=5,
        check=True,
    )
    return json.loads(process.stdout)


class ReviewerHandoffTest(unittest.TestCase):
    def test_complete_report_passes(self):
        report = (
            "- **Findings:** The current deadline is clear.\n"
            "- **Files changed**: None.\n"
            "- Validation: Read the source document.\n"
            "- Unresolved issues: None."
        )
        self.assertEqual(finish(report), {})

    def test_empty_or_unstructured_report_requests_continuation(self):
        for message in (None, "", "  ", "Done."):
            with self.subTest(message=message):
                self.assertEqual(finish(message)["decision"], "block")

    def test_blank_field_is_missing(self):
        report = (
            "Findings: None.\n"
            "Files changed: **  **\n"
            "Validation: None.\n"
            "Unresolved issues: None."
        )
        result = finish(report)
        self.assertEqual(result["decision"], "block")
        self.assertIn("Files changed", result["reason"])

    def test_incomplete_retry_warns_without_repeating(self):
        result = finish("Findings: None.", retried=True)
        self.assertNotIn("decision", result)
        self.assertIn("Validation", result["systemMessage"])

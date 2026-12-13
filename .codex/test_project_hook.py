import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import project_hook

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


class PostToolUseTest(unittest.TestCase):
    def test_staged_findings_point_to_the_cached_diff(self):
        clean = subprocess.CompletedProcess([], 0, stdout="")
        finding = subprocess.CompletedProcess([], 2, stdout="fixture line")
        with patch.object(project_hook, "git", side_effect=[clean, finding]):
            result = project_hook.main("PostToolUse", {})
        message = result["hookSpecificOutput"]["additionalContext"]
        self.assertIn("git diff --cached --check", message)
        self.assertNotIn("fixture line", message)

    def test_git_failure_reports_incomplete_check(self):
        failure = subprocess.CompletedProcess([], 128, stdout="", stderr="fixture error")
        with patch.object(project_hook, "git", return_value=failure):
            result = project_hook.main("PostToolUse", {})
        message = result["hookSpecificOutput"]["additionalContext"]
        self.assertIn("could not finish", message)
        self.assertNotIn("fixture error", message)

    def test_clean_diffs_are_quiet(self):
        clean = subprocess.CompletedProcess([], 0, stdout="")
        with patch.object(project_hook, "git", return_value=clean):
            self.assertEqual(project_hook.main("PostToolUse", {}), {})

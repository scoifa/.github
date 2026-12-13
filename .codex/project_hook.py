"""Small local checks for the community repository's Codex hooks."""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT_FIELDS = ("Findings", "Files changed", "Validation", "Unresolved issues")
DESTRUCTIVE = re.compile(
    r"^\s*(?:mkfs(?:\.\w+)?|diskpart(?:\.exe)?|format-volume|clear-disk)\b"
    r"|^\s*dd\b[^;\n]*\bof=/dev/"
    r"|^\s*git(?:\.exe)?\s+push\b[^;\n]*\s(?:--force(?:-with-lease|-if-includes)?\b|-f\b|\+\S+)"
    r"|^\s*git(?:\.exe)?\s+add\b[^;\n]*[\s/\\](?:id_ed25519|id_rsa|\.env)(?=\s|$)",
    re.IGNORECASE | re.MULTILINE,
)


def git(*args):
    return subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True,
        encoding="utf-8", errors="replace", timeout=3, check=False,
    )


def context(event, message):
    return {"hookSpecificOutput": {"hookEventName": event, "additionalContext": message}}


def review_handoff(payload):
    message = payload.get("last_assistant_message")
    lines = message.splitlines() if isinstance(message, str) else ()
    present = set()
    for line in lines:
        label, separator, details = line.lstrip(" \t#*-_").partition(":")
        if separator and details.strip(" \t*_"):
            present.add(label.strip(" \t*_").casefold())

    missing = ", ".join(field for field in REPORT_FIELDS if field.casefold() not in present)
    if not missing:
        return {}
    if payload.get("stop_hook_active"):
        return {"systemMessage": f"Ask the reviewer to report {missing} before integration."}
    return {
        "decision": "block",
        "reason": (
            f"Add {missing} to the reviewer handoff and return the full report. "
            "Use one labeled line per field and write None where applicable."
        ),
    }


def main(event, payload):
    if event == "SessionStart":
        status = git("status", "--short")
        roadmap = (ROOT / "ROADMAP.md").read_text(encoding="utf-8").split("## Decide")[0]
        return context(event, f"Community checkout changes: {len(status.stdout.splitlines())}.\n{roadmap[:3500]}")
    if event == "PreToolUse":
        command = payload.get("tool_input", {}).get("command", "")
        if isinstance(command, str) and DESTRUCTIVE.search(command):
            return {
                "hookSpecificOutput": {
                    "hookEventName": event,
                    "permissionDecision": "deny",
                    "permissionDecisionReason": "SCOIFA policy flags an explicit disk write, force push, or credential path.",
                }
            }
    if event == "PostToolUse":
        for args in (("diff", "--check"), ("diff", "--cached", "--check")):
            result = git(*args)
            command = "git " + " ".join(args)
            if result.returncode == 2 and result.stdout:
                return context(event, f"Run {command} to inspect the diff check findings.")
            if result.returncode:
                return context(event, f"{command} could not finish. Check the Git error locally.")
    if event == "PreCompact":
        return {"systemMessage": "Preserve the current objective, decisions, exact test results, blockers and next action. Use ROADMAP.md and DECISIONS.md for durable project context."}
    if event == "SubagentStop":
        return review_handoff(payload)
    if event == "Stop":
        status = git("status", "--short")
        if status.stdout.strip():
            return {"systemMessage": "The community checkout has local changes. Report their status, actual checks and any unfinished acceptance criteria."}
    return {}


if __name__ == "__main__":
    print(json.dumps(main(sys.argv[1], json.load(sys.stdin))))

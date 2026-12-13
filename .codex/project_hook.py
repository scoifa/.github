"""Small local checks for the community repository's Codex hooks."""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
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
    if event == "PostToolUse" and git("diff", "--check").returncode:
        return context(event, "Run git diff --check and inspect the whitespace finding.")
    if event == "PreCompact":
        return {"systemMessage": "Preserve the current objective, decisions, exact test results, blockers and next action. Use ROADMAP.md and DECISIONS.md for durable project context."}
    if event == "SubagentStop" and not payload.get("last_assistant_message"):
        return {"systemMessage": "Collect the subagent’s findings, changed files, verification and open issues before integration."}
    if event == "Stop":
        status = git("status", "--short")
        if status.stdout.strip():
            return {"systemMessage": "The community checkout has local changes. Report their status, actual checks and any unfinished acceptance criteria."}
    return {}


if __name__ == "__main__":
    print(json.dumps(main(sys.argv[1], json.load(sys.stdin))))

"""PreToolUse hook: block destructive or out-of-policy shell commands.

Claude Code passes the tool call as JSON on stdin. Exit code 2 blocks the call and
shows stderr to the agent. Add a pattern here whenever a review finds a command an
agent should never run on its own; prefer this over a line in AGENTS.md.
"""

from __future__ import annotations

import json
import re
import sys

BLOCKED: list[tuple[str, str]] = [
    (r"\bgit\s+push\b.*\s(--force|-f|--force-with-lease)\b", "force-push is not allowed"),
    (r"\bgit\s+push\b.*\b(main|master)\b", "push to a branch and open a PR; never push to main"),
    (r"\bgit\s+reset\s+--hard\b", "hard reset can destroy work"),
    (r"\bgit\s+clean\s+-[a-z]*f", "git clean -f deletes untracked files"),
    (r"\bgit\s+commit\b.*--no-verify\b", "don't bypass commit checks"),
    (r"\brm\s+-[a-z]*r[a-z]*f?\s+(/|~|\.\s*$|\*)", "recursive delete of a broad path"),
    (r"\bgh\s+pr\s+merge\b", "Stage 1: a human merges every PR"),
    (r"\bgh\s+repo\s+(delete|archive)\b", "repository admin is human-only"),
    (r"\bgh\s+secret\b", "secrets are human-only"),
    (r"(curl|wget)[^|]*\|\s*(ba|z)?sh\b", "piping downloads into a shell is not allowed"),
    (r"\bsudo\b", "no sudo"),
    (r"\b(cat|less|head|tail|more|source)\b[^|;&]*\.env\b", "don't read .env files"),
    (r"\b(terraform|tofu)\s+(apply|destroy)\b", "infrastructure changes are human-only"),
    (r"\bkubectl\s+(delete|apply|scale|rollout)\b", "cluster changes are human-only"),
    (r"\bdrop\s+(table|database|schema)\b", "destructive SQL is human-only"),
    (r"\b--no-verify\b", "don't bypass hooks or checks"),
    (r"\bpytest\b.*\s(-p\s+no:|--deselect|-k\s+['\"]?not\b)", "don't deselect tests to get green"),
]


def check(command: str) -> str | None:
    for pattern, reason in BLOCKED:
        if re.search(pattern, command, flags=re.IGNORECASE):
            return reason
    return None


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    command = str(payload.get("tool_input", {}).get("command", ""))
    reason = check(command)
    if reason:
        print(
            f"Blocked by .claude/hooks/guard_bash.py: {reason}. "
            "Ask the human if this is genuinely needed.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

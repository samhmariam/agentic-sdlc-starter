"""PostToolUse hook: format and lint every Python file the agent edits.

Runs ruff format and ruff check --fix on the edited file. If lint errors remain, exit
code 2 sends them back to the agent so it fixes them before moving on.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path


def run(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, capture_output=True, text=True, check=False)


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    file_path = payload.get("tool_input", {}).get("file_path", "")
    if not file_path or Path(file_path).suffix != ".py" or not Path(file_path).exists():
        return 0
    if shutil.which("uv") is None:
        return 0

    run(["uv", "run", "--quiet", "ruff", "format", file_path])
    result = run(["uv", "run", "--quiet", "ruff", "check", "--fix", file_path])
    if result.returncode != 0:
        print(
            f"ruff found problems in {file_path} that need a real fix:\n{result.stdout}",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

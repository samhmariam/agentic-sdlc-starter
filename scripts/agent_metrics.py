"""Friday-retro numbers and the Stage 1 -> 2 promotion gate.

Reads merged PRs through the gh CLI and the corrections log, then prints:
agent PRs merged, corrections, reverts, checks added, and whether the gate is met.

Usage: uv run python scripts/agent_metrics.py [--since YYYY-MM-DD]
"""

from __future__ import annotations

import argparse
import json
import subprocess
from dataclasses import dataclass
from pathlib import Path

LOG = Path(__file__).resolve().parents[1] / "docs" / "agentic-sdlc" / "corrections-log.md"
GATE_AGENT_PRS = 10
GATE_CHECKS_ADDED = 3


@dataclass(frozen=True)
class Pr:
    number: int
    title: str
    labels: frozenset[str]

    @property
    def is_revert(self) -> bool:
        return "revert" in self.labels or self.title.lower().startswith("revert")


def merged_prs(since: str | None) -> list[Pr]:
    search = f"merged:>={since}" if since else ""
    out = subprocess.run(
        [
            "gh",
            "pr",
            "list",
            "--state",
            "merged",
            "--limit",
            "1000",
            "--search",
            search,
            "--json",
            "number,title,labels",
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    return [
        Pr(
            number=item["number"],
            title=item["title"],
            labels=frozenset(label["name"] for label in item["labels"]),
        )
        for item in json.loads(out)
    ]


def checks_added(log: Path) -> int:
    """Count log rows whose last column links a check (ignores the header and example row)."""
    if not log.exists():
        return 0
    count = 0
    for line in log.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 5 or cells[0] in {"Date", ""} or set(cells[0]) <= {"-", " "}:
            continue
        check = cells[4]
        if check and not check.startswith("_"):
            count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--since", help="Only count PRs merged on or after this date")
    args = parser.parse_args()

    prs = merged_prs(args.since)
    agent = [p for p in prs if "agent" in p.labels]
    corrected = [p for p in agent if "correction" in p.labels]
    reverts = [p for p in prs if p.is_revert]
    checks = checks_added(LOG)
    revert_rate = len(reverts) / len(agent) if agent else 0.0

    print(f"Merged PRs:            {len(prs)}")
    print(f"  by agents:           {len(agent)}")
    print(f"  agent, corrected:    {len(corrected)}")
    print(f"Reverts:               {len(reverts)}  ({revert_rate:.1%} of agent PRs)")
    print(f"Checks added (log):    {checks}")
    print()
    gate = len(agent) >= GATE_AGENT_PRS and checks >= GATE_CHECKS_ADDED
    print(f"Stage 1 -> 2 numeric gate: {'MET' if gate else 'not yet'}")
    print("  Also confirm by hand: every feature went grill -> PRD -> issues,")
    print("  CI is required on main, and no secrets leaked.")


if __name__ == "__main__":
    main()

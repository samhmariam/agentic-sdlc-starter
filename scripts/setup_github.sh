#!/usr/bin/env bash
# One-time GitHub setup for the Stage 1 MVP: labels and branch protection on main.
# Needs: gh CLI logged in with admin rights on the repo.
# Usage: scripts/setup_github.sh [owner/repo]   (defaults to the current repo)
set -euo pipefail

REPO="${1:-$(gh repo view --json nameWithOwner -q .nameWithOwner)}"
echo "Configuring $REPO"

label() {
  gh label create "$1" --repo "$REPO" --color "$2" --description "$3" --force >/dev/null
  echo "  label: $1"
}

label "agent"       "5319e7" "PR written mainly by a coding agent"
label "human"       "0e8a16" "PR written mainly by a human"
label "risk:low"    "c2e0c6" "Low risk: Eng reviews"
label "risk:medium" "fbca04" "Medium risk: Peer reviews"
label "risk:high"   "b60205" "High risk: Peer reads code, TL approves"
label "slice"       "1d76db" "Vertical slice from a PRD"
label "hitl"        "d4c5f9" "Needs a human in the loop"
label "afk"         "bfdadc" "Agent may run unattended (Stage 2+)"
label "correction"  "e99695" "Reviewer had to correct agent output"
label "revert"      "000000" "Reverts an earlier PR"

echo "  protecting main"
gh api --method PUT "repos/$REPO/branches/main/protection" \
  -H "Accept: application/vnd.github+json" \
  --input - >/dev/null <<'JSON'
{
  "required_status_checks": {
    "strict": true,
    "contexts": ["lint, types, tests", "secret scan", "PR has author and risk labels"]
  },
  "enforce_admins": false,
  "required_pull_request_reviews": {
    "required_approving_review_count": 1,
    "dismiss_stale_reviews": true
  },
  "restrictions": null,
  "allow_force_pushes": false,
  "allow_deletions": false,
  "required_conversation_resolution": true
}
JSON

echo "Done. Main now needs green CI, one approving review and resolved conversations."

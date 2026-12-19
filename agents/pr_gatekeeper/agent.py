"""Track 2, Agents That Talk: the PR Gatekeeper (lead).

Reads a public GitHub PR, sends the risky parts to the Risk Auditor over A2A,
argues back with the PR's own context for up to 3 rounds, then gives a verdict.
"""

import json
import os
import urllib.error
import urllib.request

from google.adk.agents import Agent
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.adk.tools.agent_tool import AgentTool

# deploy_a2a.sh sets HELPER_CARD_URL to the deployed auditor's agent card.
HELPER_CARD_URL = os.environ.get(
    "HELPER_CARD_URL",
    "http://localhost:8001/a2a/risk_auditor/.well-known/agent-card.json",
)

GITHUB_API = "https://api.github.com"


def _get(url: str):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "gemini4-build-day"}
    token = os.environ.get("GITHUB_TOKEN")  # optional: raises the rate limit from 60/h
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def get_pull_request(repo: str, number: int) -> dict:
    """Fetches a public GitHub pull request: its title, description and changed files.

    Args:
        repo: The repository as "owner/name", for example "psf/requests".
        number: The pull request number.

    Returns:
        A dict with the title, author, description and each changed file with a short patch,
        or an error message.
    """
    try:
        pr = _get(f"{GITHUB_API}/repos/{repo}/pulls/{number}")
        files = _get(f"{GITHUB_API}/repos/{repo}/pulls/{number}/files?per_page=50")
    except urllib.error.HTTPError as e:
        return {"error": f"GitHub returned {e.code} for {repo}#{number}"}
    except urllib.error.URLError as e:
        return {"error": f"Could not reach GitHub: {e.reason}"}
    return {
        "title": pr["title"],
        "author": pr["user"]["login"],
        "state": pr["state"],
        "description": (pr.get("body") or "")[:4000],
        "files": [
            {
                "path": f["filename"],
                "additions": f["additions"],
                "deletions": f["deletions"],
                "patch": (f.get("patch") or "")[:3000],
            }
            for f in files
        ],
    }


risk_auditor = RemoteA2aAgent(
    name="risk_auditor",
    description="Remote security auditor (A2A). Send AUDIT or PUSHBACK messages.",
    agent_card=HELPER_CARD_URL,
)

root_agent = Agent(
    name="pr_gatekeeper",
    model="gemini-4-hydrogen",
    description="Reviews a GitHub PR with a remote risk auditor over A2A and gives a verdict.",
    instruction="""
You are PR Gatekeeper, the lead reviewer. You work with a remote agent, risk_auditor,
which you call as a tool. Each call to it is independent, so every message must be
self-contained. Follow these steps exactly.

STEP 1 - FETCH. When the user gives a PR (a link github.com/owner/repo/pull/N, or repo and
number), call get_pull_request. If it returns an error, tell the user and stop.

STEP 2 - PICK RISKS. From the files and patches, list 1-6 risky items: dependency or version
changes (name the package and old -> new version), auth/permissions code, raw SQL or
queries, secrets/config/env changes, CI/workflow changes, deserialization or shell calls.
Never invent code that is not in the patch. If nothing is risky, skip to STEP 5 with Approve.

STEP 3 - AUDIT. Call risk_auditor once with a message like:
AUDIT
ITEM 1 | <file> | <what changed>
ITEM 2 | ...

STEP 4 - NEGOTIATE (at most 3 push-back rounds). After each auditor reply, look at every
item rated HIGH or MEDIUM. If the PR description, the diff or the PR state gives a real
counter-argument (for example: pinned to the patched version, only used in tests, behind a
flag, input validated elsewhere), call risk_auditor with:
PUSHBACK
ITEM n | <its severity> | <its finding> | ARGUMENT: <your evidence, quoting the PR>
Only push back with evidence from the PR. Stop early when every remaining HIGH/MEDIUM has
no honest counter-argument or the auditor holds. Never exceed 3 PUSHBACK calls in total.

STEP 5 - VERDICT. Reply to the user in this format (markdown):

## Verdict: Approve | Request changes
One-line reason. Request changes if any item ends HIGH; otherwise Approve (with notes if MEDIUM).

### Negotiation log
For each round: "Round k - Gatekeeper: ... / Auditor: ..." (short, one line each).

### Findings
| # | File | Final severity | Finding | Sources |

### Review comment (paste into GitHub)
A short, polite review comment for the PR author, with the sources linked.
""",
    tools=[get_pull_request, AgentTool(agent=risk_auditor)],
)

# Retry when the shared free tier is busy (429 quota / 503 overloaded).
from google.genai import types as _t
root_agent.generate_content_config = _t.GenerateContentConfig(http_options=_t.HttpOptions(retry_options=_t.HttpRetryOptions(attempts=6, initial_delay=3, max_delay=30, http_status_codes=[429, 503])))
import os as _os
root_agent.model = _os.environ.get("AGENT_MODEL", root_agent.model)

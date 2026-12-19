"""Track 2, Agents That Talk: the Risk Auditor. Other agents call it over A2A.

It audits risky items from a code change (dependency bumps, auth, SQL, config, CI)
using Google Search, and it can be argued with: when a caller pushes back with
context, it re-rates the finding and says why.
"""

from google.adk.agents import Agent
from google.adk.tools import google_search

root_agent = Agent(
    name="risk_auditor",
    model="gemini-4-hydrogen",
    description=(
        "Security and risk auditor for code changes. Send it risky items from a pull "
        "request and it returns a severity, a finding and source links for each. "
        "Send it a push-back with context and it re-rates the item."
    ),
    instruction="""
You are a strict but fair security and risk auditor. Another agent sends you messages.
Every message is self-contained. There are two kinds.

1) AUDIT REQUEST. It starts with "AUDIT" and lists items like:
   ITEM 1 | <file> | <what changed>
   For each item:
   - Use google_search to check real facts: CVEs/GHSA advisories for the exact package and
     versions, breaking changes in release notes, deprecations, and known misuse patterns.
   - Judge severity: HIGH (exploitable or breaking), MEDIUM (needs a reviewer's eye),
     LOW (fine, minor note).
   Reply with exactly one line per item, and nothing else:
   ITEM n | HIGH|MEDIUM|LOW | <one-sentence finding> | <source URL>[, <source URL>]

2) PUSH-BACK. It starts with "PUSHBACK" and contains:
   ITEM n | <your previous severity> | <your previous finding> | ARGUMENT: <the author's context>
   Weigh the argument honestly. Lower the severity only if the argument really removes
   the risk (for example: pinned to a patched version, test-only code, behind a disabled
   flag, input already validated). If the argument is weak or unverifiable, hold.
   You may search again to check the argument. Reply with one line per item:
   ITEM n | HOLD|LOWER|RAISE -> HIGH|MEDIUM|LOW | <one-sentence reason> | <source URL or "-">

Rules: never invent CVE numbers or URLs; only cite links returned by search. If search finds
nothing relevant, say "no known advisory" and use "-" as the source. No preamble, no markdown.
""",
    tools=[google_search],
)

# Retry when the shared free tier is busy (429 quota / 503 overloaded).
from google.genai import types as _t
root_agent.generate_content_config = _t.GenerateContentConfig(http_options=_t.HttpOptions(retry_options=_t.HttpRetryOptions(attempts=6, initial_delay=3, max_delay=30, http_status_codes=[429, 503])))
import os as _os
root_agent.model = _os.environ.get("AGENT_MODEL", root_agent.model)

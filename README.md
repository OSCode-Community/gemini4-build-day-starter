# Gemini 4 Build Day starter

**OSCode × Google for Developers** · Saturday 19 December 2026 · Quad AI, Bengaluru

Build a small AI agent on **Gemini 4 Hydrogen** with Google's **Agent Development Kit (ADK)** and put it live on **Cloud Run**. You build in **pairs**, and your agent has to be working at a public URL by **2:30 PM** to be judged.

## What's inside

| Folder | What it is |
|---|---|
| `agents/my_agent` | A blank agent with one tool. Start here if you have your own idea. |
| `agents/monday_morning` | **Track 1, Monday Morning Agent.** Summarises a GitHub pull request for a reviewer. |
| `agents/a2a_helper` + `agents/a2a_lead` | **Track 2, Agents That Talk.** The lead agent hands planning to the helper over A2A. |
| `agents/read_everything` | **Track 3, Read Everything.** Reads the links and PDFs you give it and answers with citations. |
| `setup.sh` | One-time Google Cloud setup: turns on the services and stores your API key as a secret. |
| `deploy.sh` | Deploys one agent to Cloud Run and prints its live URL. |
| `deploy_a2a.sh` | Deploys the two Track 2 agents and connects them. |

Copy whichever example is closest to your idea, rename the folder, and make it yours.

## Before Saturday (15 minutes)

Follow the setup guide we shared to redeem your $5 credit, create a project and set a $5 budget alert. Then:

**1. Open Cloud Shell.** Go to [console.cloud.google.com](https://console.cloud.google.com), pick your project, and click the **>_** icon (top right). It already has `gcloud`, Python and git, so there's nothing to install on your laptop.

**2. Get the code**

```bash
git clone https://github.com/OSCode-Community/gemini4-build-day-starter.git gemini4-starter
cd gemini4-starter
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

**3. Add your keys.** Get a Gemini API key at [aistudio.google.com/apikey](https://aistudio.google.com/apikey), then:

```bash
cp .env.example .env
nano .env        # paste your API key and your project ID, then Ctrl+O, Enter, Ctrl+X
```

**4. One-time cloud setup**

```bash
./setup.sh
```

**5. Deploy the blank agent once, to check everything works**

```bash
./deploy.sh agents/my_agent
```

The first deploy takes 3–5 minutes. When it prints `Your agent is live: https://...`, open the link, pick `my_agent` in the top-left and say hi. If that works, you're ready for Saturday.

## On the day

**Try your agent locally first.** It's much faster than deploying every change:

```bash
adk web agents
```

In Cloud Shell, click **Web Preview → Preview on port 8000**. Pick your agent from the drop-down and chat with it.

**Deploy when it works:**

```bash
./deploy.sh agents/<your_agent>
```

For Track 2, deploy both agents together:

```bash
./deploy_a2a.sh agents/<your_helper> agents/<your_lead>
```

## Building your agent

An agent is a folder with three files:

```
agents/my_cool_agent/
├── __init__.py        # one line: from . import agent
├── agent.py           # your agent, in a variable called root_agent
└── requirements.txt   # extra Python packages (keep google-adk in it)
```

In `agent.py`:

```python
from google.adk.agents import Agent

def get_weather(city: str) -> dict:
    """Returns the weather for a city."""   # the docstring tells Gemini when to use it
    return {"city": city, "weather": "sunny, 28°C"}

root_agent = Agent(
    name="my_cool_agent",            # must match the folder name
    model="gemini-4-hydrogen",
    instruction="You are a cheerful weather assistant.",
    tools=[get_weather],
)
```

- **Tools:** any Python function with type hints and a docstring. Gemini decides when to call it.
- **Built-in tools:** `google_search` and `url_context` from `google.adk.tools`.
- **MCP:** plug in any MCP server with `McpToolset`.
- **A2A:** talk to another agent with `RemoteA2aAgent` (see `agents/a2a_lead`).

## Staying inside $5

`deploy.sh` already does this for you:
- Cloud Run **scales to zero** when nobody is using your agent, so you pay nothing while idle.
- It never runs more than **2 small instances** (512 MB).
- Your API key lives in **Secret Manager**, never in your code or your repo.

Gemini 4 Hydrogen is on the **free tier** of the Gemini API, and nothing here needs GPUs, Vertex AI training, GKE or Cloud SQL. Set the $5 budget alert anyway, so you get an email if anything looks off.

## The day

| Time | What happens |
|---|---|
| 11:00 AM | Check-in, credit check, find your partner and table |
| 11:15 AM | GDE talk: what Gemini 4 and ADK change for builders |
| 11:30 AM | Live build-along: an ADK agent deployed to Cloud Run |
| 11:45 AM | Build time starts |
| 12:45 PM | Prompt Golf break with snacks |
| 1:30 PM | Lunch (keep building while you eat) |
| **2:30 PM** | **Submissions close** |
| 2:40 PM | Judging at the tables |
| 2:55 PM | Top 5 demos on stage |
| 3:10 PM | Winners and group photo |

## Submitting (by 2:30 PM)

One submission per pair, on the submission form:

1. Your **team name and table number**
2. Your **live Cloud Run URL**, so judges can open it and try your agent.
3. Your **public GitHub repo**. Check that `.env` is **not** in it, since `.gitignore` already excludes it.

At 2:30 mentors open every link, and only agents that work live go on to judging.

**Judging:** does it work live on Google Cloud? How well does it use Gemini 4 and ADK? Would a real team actually use it?

## If something breaks

| Problem | Fix |
|---|---|
| `Permission denied` or `PERMISSION_DENIED` on deploy | Run `./setup.sh` again. It's safe to repeat. |
| `Billing account not configured` | Your credit isn't linked to the project yet. Check the setup guide's first step. |
| Agent page loads but replies with an error | Your API key is wrong. Fix it in `.env`, then run `./setup.sh` and deploy again. |
| `adk: command not found` | Run `source .venv/bin/activate` first. |
| Track 2 lead can't reach the helper | Use `./deploy_a2a.sh`, not `deploy.sh`, so the helper's URL gets wired in. |
| Still stuck? | Raise your hand, and a mentor will come to you. |

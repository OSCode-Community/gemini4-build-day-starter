# Setup guide: do this before Saturday

**Gemini 4 Build Day** · Sat 19 Dec · Quad AI, HSR Layout, Bengaluru

This takes about **20 minutes**. Do it at home, so on Saturday you walk in and start building straight away. You only need a laptop, a browser and a Google account. **Nothing to install**, because everything runs in your browser.

When you're done, you'll have a test agent live on the internet. 🎉

---

## Step 1. Redeem your $5 Google Cloud credit

> 🔜 **The credit link or code is coming in the participants' WhatsApp group by Friday.** This step will be updated as soon as it's out.

1. Open the credit link we share, signed in with the Google account you'll use on Saturday.
2. Accept the terms. This creates a **billing account** that holds your $5 credit.
3. You **don't need a credit card** for the credit.

## Step 2. Create a Google Cloud project

1. Go to [console.cloud.google.com](https://console.cloud.google.com).
2. Click the project picker at the top, then **New project**.
3. Name it something like `gemini4-yourname`, then click **Create**.
4. Make sure it's linked to the billing account with your credit: go to **☰ Menu → Billing**. If it says the project has no billing account, click **Link a billing account** and pick the one from Step 1.
5. Note your **Project ID** (shown under the project name, for example `gemini4-priya-482913`). You'll need it in Step 5.

## Step 3. Set a $5 budget alert (2 minutes, please don't skip)

This emails you if anything ever gets close to $5, so there are no surprises.

1. Go to **☰ Menu → Billing → Budgets & alerts → Create budget**.
2. Name: `Build Day`. Under **Projects**, pick your project, then click **Next**.
3. Budget type: **Specified amount**, amount **$5**, then click **Next**.
4. Leave the alerts at **50%, 90% and 100%**, then click **Finish**.

## Step 4. Get your Gemini API key (free)

1. Go to [aistudio.google.com/apikey](https://aistudio.google.com/apikey).
2. Click **Create API key**. Let AI Studio create it in **its own default project**, *not* the Cloud project from Step 2. That keeps Gemini on the **free tier**, so it never touches your credit.
3. Copy the key and keep it private. **Never post it in the group or put it on GitHub.**

## Step 5. Open Cloud Shell and get the starter code

1. Back in [console.cloud.google.com](https://console.cloud.google.com), make sure your project from Step 2 is selected at the top.
2. Click the **>_** icon (top right) to open **Cloud Shell**, a terminal in your browser. Click **Authorize** if it asks.
3. Copy and paste this, then press Enter:

```bash
git clone https://github.com/OSCode-Community/gemini4-build-day-starter.git gemini4-starter
cd gemini4-starter
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

The install takes a minute or two.

## Step 6. Add your keys

```bash
cp .env.example .env
nano .env
```

In the editor:
- Replace `paste-your-gemini-api-key-here` with your key from Step 4.
- Replace `your-project-id` with your Project ID from Step 2.

Save with **Ctrl+O**, then **Enter**, and exit with **Ctrl+X**.

## Step 7. One-time cloud setup

```bash
./setup.sh
```

It turns on the services you need and stores your API key safely. When it says **All set!**, move on. If it asks to enable an API, type **y**.

## Step 8. Deploy your test agent 🚀

```bash
./deploy.sh agents/my_agent
```

- The first deploy takes **3–5 minutes**.
- If it asks *"Allow unauthenticated invocations?"*, type **y**.
- At the end you'll see **`Your agent is live: https://...`**

Open that link, pick **`my_agent`** in the top-left drop-down, and say hi. If it replies, **you're all set for Saturday!** 🎉

---

## ✅ Done checklist

- [ ] $5 credit redeemed
- [ ] Project created and linked to the credit
- [ ] $5 budget alert set
- [ ] Gemini API key created in AI Studio
- [ ] Test agent live at a link and replying

When all five are ticked, reply **"setup done ✅"** in the participants' group.

## Stuck?

| What you see | What to do |
|---|---|
| `Billing account not configured` or `billing is disabled` | Your project isn't linked to the credit. Redo Step 2.4. |
| `PERMISSION_DENIED` | Run `./setup.sh` again. It's safe to repeat. |
| `adk: command not found` | Run `source .venv/bin/activate`, then try again. |
| The agent page opens but replies with an error | Your API key is wrong. Fix it with `nano .env`, run `./setup.sh`, then `./deploy.sh agents/my_agent` again. |
| Cloud Shell closed and you lost your place | Open it again, run `cd gemini4-starter && source .venv/bin/activate`, and carry on. |
| Something else | Post a screenshot in the participants' group and we'll help. |

See you Saturday! 💙

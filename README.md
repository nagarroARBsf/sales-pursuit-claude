<div align="center">

# 🎯 Sales Pursuit for Claude

**Your Salesforce pipeline, research and lead work — inside Claude.**

Daily briefings, account research, call prep, pipeline reviews, forecasts, lead import and record enrichment,<br>
working on **your own Salesforce org** and **your own Apify account**.

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![Claude Desktop](https://img.shields.io/badge/Claude-Desktop%20%7C%20claude.ai%20%7C%20Cowork%20%7C%20Code-D97757)
![Salesforce](https://img.shields.io/badge/Salesforce-Hosted%20MCP-00A1E0?logo=salesforce&logoColor=white)
![Apify](https://img.shields.io/badge/Apify-MCP-97D700)
![Auth](https://img.shields.io/badge/auth-per--user%20OAuth-success)

[**⬇️ Download the plugin**](https://github.com/nagarroARBsf/sales-pursuit-claude/raw/main/dist/sales-pursuit-0.1.0.zip) ·
[Quick start](#-quick-start-claude-desktop) ·
[Admin setup](#-admin-setup) ·
[What you can ask](#-what-you-can-ask) ·
[Troubleshooting](#-troubleshooting)

</div>

---

## ✨ What it does

| | Skill | Ask Claude… |
|---|---|---|
| ☀️ | **daily-briefing** | "What's on my plate today?" |
| 📞 | **call-prep** | "Prep me for my call with Acme" |
| 🔎 | **account-research** | "Research Northwind Logistics" |
| 📊 | **pipeline-review** | "Review my pipeline" |
| 📈 | **forecast** | "Forecast this quarter" |
| 📝 | **call-summary** | "Summarise this call" *(paste notes or a transcript)* |
| ✉️ | **draft-outreach** | "Draft outreach to the facilities director at Acme" |
| ⚔️ | **competitive-intelligence** | "Battlecard for <competitor>" |
| 🏅 | **score-governance** | "Score this lead" · "Is this opportunity healthy?" |
| 🔄 | **dormant-lead-reengagement** | "Which cold leads should I re-engage?" |
| 📥 | **lead-ingestion** | "Import these leads" *(attach a CSV, spreadsheet or business card)* |
| 🧩 | **record-enrichment** | "Enrich lead Aisha Koh" |
| 🪪 | **identity-employment-verification** | "Is this the same person who used to be at Contoso?" |

> [!IMPORTANT]
> **Nothing is written to Salesforce without your OK.** Every create, update or delete is shown to you first — as a *Current → Proposed* table — and happens only after you say yes.

## 🧭 How it works

```mermaid
flowchart LR
    Rep([👤 Sales rep]) --> Claude[Claude Desktop<br/>+ Sales Pursuit plugin]
    Claude -- "OAuth as the rep" --> SF[(Salesforce<br/>Hosted MCP)]
    Claude -- "OAuth as the rep" --> AP[Apify MCP<br/>LinkedIn · News]
    Claude --> WS[Web search]
```

- **The plugin** = 14 skills (the know-how) + the Apify connector definition.
- **Connectors** = Salesforce and Apify, each signed in **per person** with OAuth. No shared passwords, no API keys in the plugin.
- **No Nagarro server.** Claude talks directly to Salesforce and Apify. See [PRIVACY.md](PRIVACY.md).

---

## 🚀 Quick start (Claude Desktop)

> [!NOTE]
> **Who does what?** Steps 1–2 are done **once per company** by admins (see [Admin setup](#-admin-setup)). If your admins have done them, skip to **Step 3**.
> On a **Pro / Max** plan you are your own admin — do every step yourself.

### ✅ Before you start
- [ ] Claude Desktop installed and signed in ([download](https://claude.ai/download)) on a Pro, Max, Team or Enterprise plan
- [ ] Your Salesforce admin has created the **External Client App** and given you (or your Claude Owner) its **Consumer Key** → [Salesforce setup](docs/salesforce-eca-setup.md)
- [ ] An Apify account (free tier is fine to start) → [apify.com](https://apify.com)

### Step 1 · Turn on code execution
**Settings → Capabilities →** turn on **Code execution and file creation**.
<sub>Team / Enterprise: an Owner turns this on for everyone under **Organization settings → Capabilities**.</sub>

### Step 2 · Add the Salesforce connector
**Settings → Connectors → Add custom connector**
<sub>Team / Enterprise: only an Owner can add it, under **Organization settings → Connectors**. Members then just connect (Step 5).</sub>

| Field | Value |
|---|---|
| **Name** | `Salesforce` |
| **Remote MCP server URL** | `https://api.salesforce.com/platform/mcp/v1/platform/sobject-all` |
| **Advanced → OAuth client** | **Use your own OAuth client** |
| **Client ID** | *the Consumer Key from your Salesforce admin* |
| **Client secret** | *leave blank* |

Click **Add**.

### Step 3 · Install the plugin
1. **[⬇️ Download `sales-pursuit-0.1.0.zip`](https://github.com/nagarroARBsf/sales-pursuit-claude/raw/main/dist/sales-pursuit-0.1.0.zip)** (don't unzip it).
2. In Claude Desktop open **Customize → Plugins → Add → Upload plugin**.
3. Choose the downloaded zip. **Sales Pursuit** appears with its skills.

<details>
<summary><b>Alternative: install from this GitHub repo instead of a zip</b></summary>

**Customize → Plugins → Add → Add marketplace** → enter `nagarroARBsf/sales-pursuit-claude` → install **sales-pursuit**.
Updates then arrive from the repo automatically. (Needs access to this repository.)

</details>

### Step 4 · Connect Salesforce
1. **Settings → Connectors → Salesforce → Connect**.
2. Your browser opens the Salesforce login. Sign in to **your** org.
   <sub>Login page doesn't know your org? Click **Use Custom Domain** and enter your My Domain (e.g. `acme`).</sub>
3. Click **Allow**. The connector shows **Connected** ✅.

### Step 5 · Connect Apify
1. **Customize → Plugins → Sales Pursuit → Connectors** tab.
2. Next to **apify** click **Connect**, sign in to **your** Apify account and approve.
   <sub>A notice that the app "was registered dynamically and wasn't verified by Apify" is expected.</sub>

### Step 6 · Try it 🎉
Start a **new chat**. In the **＋ / tools** menu check that **Salesforce** and **Apify** are switched on, then ask:

```text
What's on my plate today?
```

The first time, Claude asks for your Salesforce username so it can scope everything to *your* records.

---

## 🛠 Admin setup

<details open>
<summary><b>Salesforce admin — once per org</b></summary>

1. Turn on **Hosted MCP Servers** and the **`sobject-all`** server.
2. Create an **External Client App** with:

   | Setting | Value |
   |---|---|
   | Callback URLs | `https://claude.ai/api/mcp/auth_callback` <br> `http://localhost:8080/callback` *(Claude Code only)* |
   | OAuth scopes | `mcp_api`, `refresh_token`, `offline_access` |
   | Require PKCE | **On** |
   | Require secret for Web Server Flow | **Off** |
   | Permitted users | Your sales reps (permission set or profile) |

3. Copy the **Consumer Key** and send it to your Claude Owner. It is not a secret.

Full walkthrough: **[docs/salesforce-eca-setup.md](docs/salesforce-eca-setup.md)**

</details>

<details open>
<summary><b>Claude Owner (Team / Enterprise) — once per company</b></summary>

1. **Organization settings → Capabilities** → turn on **Code execution and file creation**.
2. **Organization settings → Connectors → Add custom connector** → Salesforce, as in [Step 2](#step-2--add-the-salesforce-connector).
3. **Organization settings → Connectors** → allow the **Apify** connector:
   `https://mcp.apify.com?tools=data-slayer/linkedin-profile-scraper,andok/google-news-scraper,storage&telemetry-enabled=false` with OAuth client **Register automatically**.
4. **Organization settings → Plugins & skills → Add**:
   - **Upload plugin** → the zip from [`dist/`](dist/), **or**
   - **Sync from GitHub** → this repository (updates flow automatically).

   Set **Default access** to **Installed by default** so reps get it without doing Step 3.
5. Tell reps to do **Steps 4–6**.

</details>

<details>
<summary><b>Claude Code (terminal)</b></summary>

```bash
claude plugin marketplace add nagarroARBsf/sales-pursuit-claude
claude plugin install sales-pursuit@sales-pursuit

claude mcp add --transport http salesforce \
  https://api.salesforce.com/platform/mcp/v1/platform/sobject-all \
  --client-id <Consumer Key> --callback-port 8080
```
Then run `/mcp` and authenticate **salesforce** and **apify**.

</details>

---

## 💬 What you can ask

<details>
<summary><b>Show example prompts</b></summary>

| Goal | Prompt |
|---|---|
| Start the day | *"Morning briefing"* · *"What's on my plate today?"* |
| Get ready for a meeting | *"Prep me for my 2pm with Contoso"* |
| Pipeline health | *"Which deals are stalled?"* · *"Review my pipeline for this quarter"* |
| Forecast | *"Best / likely / worst case for Q1"* |
| Qualify | *"Is lead Raj Patel ready for an opportunity?"* |
| Prioritise | *"Rank my open leads and tell me who to call first"* |
| Research | *"Research Titan Auto and its recent expansion news"* |
| Enrich | *"Enrich lead Maria Lopez"* → review the table → *"yes"* |
| Import | Attach a CSV → *"Import these leads"* |
| Outreach | *"Draft an intro email to the ops head at Metro Parcel"* |
| After a call | Paste notes → *"Summarise this call and propose Salesforce updates"* |

</details>

### 🏢 Make it yours
Tell Claude your company profile once — what you sell, who you sell to, how your channels work — or put it in a **Project's instructions**. Sales Pursuit uses it for product fit, prioritisation and channel rules. Template: [`business-context.md`](plugins/sales-pursuit/skills/sales-pursuit-core/references/business-context.md).

---

## 🩺 Troubleshooting

| Symptom | Fix |
|---|---|
| `redirect_uri_mismatch` on Salesforce login | The External Client App's callback must be exactly `https://claude.ai/api/mcp/auth_callback` |
| "App not approved" / access denied | Your user isn't a permitted user of the External Client App — ask your Salesforce admin |
| Salesforce connected but no tools / "No such server" | `sobject-all` isn't enabled, or your profile lacks API access |
| Claude says the Salesforce connector is missing | In the chat's **＋ / tools** menu, switch **Salesforce** on |
| Apify says credits exhausted | Top up in the [Apify Console](https://console.apify.com); Claude continues with web search |
| Skills don't trigger | Check **Code execution** is on (Step 1) and the plugin is enabled under **Customize → Plugins** |
| Upload rejected | Upload the zip as downloaded — don't unzip and re-zip the folder |

> [!TIP]
> Menu names can differ slightly between Claude versions and between personal and organisation accounts. If a menu isn't where this guide says, look under **Settings**, **Customize** or **Organization settings**.

---

## 📁 Repository layout

```text
.claude-plugin/marketplace.json     ← marketplace catalog (for "Add marketplace" / "Sync from GitHub")
plugins/sales-pursuit/              ← the plugin
  .claude-plugin/plugin.json
  .mcp.json                         ← Apify connector
  CONNECTORS.md
  skills/<skill>/SKILL.md           ← 14 skills (+ references/)
dist/sales-pursuit-<version>.zip    ← ready-to-upload plugin
docs/salesforce-eca-setup.md        ← Salesforce admin guide
scripts/build_zip.py                ← rebuilds the zip
```

**Maintainers:** after changing anything under `plugins/`, bump `version` in `plugin.json`, run `python3 scripts/build_zip.py`, update the download links above and [CHANGELOG.md](CHANGELOG.md), then commit.

---

<div align="center">

[Privacy](PRIVACY.md) · [Changelog](CHANGELOG.md) · [License](LICENSE)

Built by **Nagarro** for Salesforce sales teams on Claude.

</div>

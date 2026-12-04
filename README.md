# Sales Pursuit for Claude

Sales Pursuit is a Claude plugin for sales reps. In claude.ai, Claude Desktop, Cowork and Claude Code it gives Claude sales skills that work on **your own Salesforce org** and **your own Apify account**:

| Skill | Ask Claude things like |
|---|---|
| daily-briefing | "What's on my plate today?" |
| call-prep | "Prep me for my call with Acme" |
| account-research | "Research Northwind Logistics" |
| pipeline-review | "Review my pipeline" |
| forecast | "Forecast this quarter" |
| call-summary | "Summarise this call" (paste notes or a transcript) |
| draft-outreach | "Draft outreach to the facilities director at Acme" |
| competitive-intelligence | "Battlecard for <competitor>" |
| score-governance | "Score this lead", "Is this opportunity healthy?" |
| dormant-lead-reengagement | "Which cold leads should I re-engage?" |
| lead-ingestion | "Import these leads" (with a CSV, spreadsheet or business card) |
| record-enrichment | "Enrich lead Aisha Koh" |
| identity-employment-verification | "Is this the same person who used to be at Contoso?" |

Every Salesforce create, update or delete is shown to you first and happens only after you say yes.

## Setup

### 1. Salesforce admin (once per org)
Follow [docs/salesforce-eca-setup.md](docs/salesforce-eca-setup.md): enable Hosted MCP Servers and create an External Client App. Hand the **Consumer Key** to your Claude Org Owner.

### 2. Claude Org Owner (Team / Enterprise, once)
1. **Organization settings → Capabilities**: turn on **Code execution and file creation** (skills need it).
2. **Organization settings → Connectors → Add custom connector**:
   - Name: `Salesforce`
   - URL: `https://api.salesforce.com/platform/mcp/v1/platform/sobject-all`
   - Advanced → OAuth client: **Use your own OAuth client**, Client ID = the Consumer Key, secret blank
3. **Organization settings → Connectors**: also add the Apify connector, URL `https://mcp.apify.com?tools=data-slayer/linkedin-profile-scraper,andok/google-news-scraper,storage&telemetry-enabled=false`, with OAuth client **Register automatically**.
4. **Organization settings → Plugins & skills → Add → Sync from GitHub**: this repository. Set Sales Pursuit to **Installed by default** (or **Available to install**).

### 3. Each rep
1. In Claude, open **Customize → Plugins → Sales Pursuit → Connectors**.
2. **Connect** Salesforce (sign in to your org) and **Connect** Apify (sign in to your Apify account).
3. Optional: tell Claude your company profile once, or keep it in a Project's instructions. See `business-context.md` in the plugin.

### Individual Pro / Max users
Add both connectors yourself (**Settings → Connectors → Add custom connector**, same URLs and OAuth settings as above). Then go to **Customize → Plugins → Add → Add marketplace** and enter this repository.

### Claude Code
```bash
claude plugin marketplace add nagarroARBsf/sales-pursuit-claude
claude plugin install sales-pursuit@sales-pursuit
claude mcp add --transport http salesforce \
  https://api.salesforce.com/platform/mcp/v1/platform/sobject-all \
  --client-id <Consumer Key> --callback-port 8080
```
Then run `/mcp` and authenticate Salesforce and Apify.

## Privacy
See [PRIVACY.md](PRIVACY.md). The plugin has no server of its own: Claude talks directly to Salesforce and Apify with each rep's own sign-in.

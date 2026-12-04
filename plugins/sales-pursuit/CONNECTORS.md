# Connectors

Sales Pursuit works with these connectors. Skills check which ones are connected and adapt.

| Connector | Required | What it gives Sales Pursuit | How it's connected |
|---|---|---|---|
| **Salesforce** (Salesforce Hosted MCP, `sobject-all`) | Yes, for anything touching your CRM | Read, search, create and update records in **your own** org, as you | Your Claude admin adds it once; each rep clicks **Connect** and signs in to Salesforce |
| **Apify** | Recommended | LinkedIn profile and Google News actors for enrichment and identity checks, on **your own** Apify account | Bundled in the plugin; each rep clicks **Connect** and signs in to Apify |
| **Web search** | Built in | Company research, news, public profiles | No setup |
| Email, calendar, call transcripts | Optional | Richer briefings, call prep and follow-ups | Any Claude connector you already use (for example Gmail, Google Calendar, Outlook) |

## Placeholders
Some skills write `~~email`, `~~calendar` or `~~CRM`. These mean "whichever connector of that kind you have connected". For example, `~~email` is Gmail or Outlook if connected. If none is connected, Claude gives you the draft to copy instead.

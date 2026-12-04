---
name: lead-ingestion
description: >
  Import leads into Salesforce from an uploaded file or pasted text: read and
  normalise the rows, classify each one against existing Leads, Contacts and
  Accounts, show counts and get confirmation, create the new leads with the
  Salesforce connector, then rank the highest-priority new leads. Trigger whenever the
  user uploads or pastes lead/contact data (spreadsheet, CSV, business card,
  badge scan, event list, photo of a card or list, pasted names and emails), or
  asks to "import leads", "bulk create leads", "add these leads to Salesforce",
  "load this list", "process this attendee sheet", or "create leads from this file".
---

# Lead Ingestion

> Sales Pursuit: follow the `sales-pursuit-core` skill for Salesforce queries and writes (the rep's own org, via the Salesforce connector) and for Apify research.

Turn a file or list of leads into clean Salesforce Lead records: classified against what is already in the CRM, confirmed with the rep, created, and ranked so the rep knows who to work first.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                        LEAD INGESTION                            │
├─────────────────────────────────────────────────────────────────┤
│  READ      pasted text or uploaded file → rows                   │
│            normalise: FirstName, LastName, Company, Email, ...  │
│  MAP       getObjectSchema(Lead) → column → field mapping        │
│  CLASSIFY  parallel SOQL vs Lead / Contact / Account             │
│            New Prospect · Existing Lead · Existing Contact ·     │
│            Potential Duplicate · Incomplete Record               │
│  CONFIRM   counts + mapping, walk exceptions one by one          │
│  CREATE    createSobjectRecord per confirmed New Prospect        │
│  RANK      score-governance Model 1 → who to work first          │
│  NEXT      offer enrichment (record-enrichment), never automatic │
└─────────────────────────────────────────────────────────────────┘
```

## Getting Started

Triggered when the rep brings leads or asks to import them:
- "Import these leads" (with a spreadsheet attached)
- "Add everyone from this event list to Salesforce"
- "Create leads from this business card"
- "Bulk-create leads from the attached CSV"

When several files are in the conversation and the rep says "the file I just uploaded", use the most recent one. Create nothing until the rep confirms.

## Tools Used

| Tool | Purpose |
|------|---------|
| File reading (built in) | Read the uploaded spreadsheet, CSV, PDF, image or text. For spreadsheets, use code execution if available to read every row. |
| `getObjectSchema` | Lead field API names, required fields, picklist values (LeadSource, Status), `createable` |
| `soqlQuery` | Classify rows against existing Lead, Contact and Account records |
| `createSobjectRecord` | Create each confirmed New Prospect lead |
| `score-governance` skill | Model 1 (Lead Priority) to rank the leads just created |

## Execution Flow

### Step 1: Read the leads
- Pasted text: parse directly from the message.
- Spreadsheet or CSV: read all rows (use code execution for large files; never sample).
- Business card, badge or photo of a list: read the image.
- PDF, DOCX, TXT: read the text.

If a file can't be read, say so and ask for a CSV, an image or pasted text. Use the file name in the output header, or "pasted text" when there is no file.

Normalise every row to FirstName, LastName, Company, Email, Phone, Title and LeadSource (infer from context: Event, Referral, Web, Call), plus any notes.

### Step 2: Map columns to Lead fields
Call `getObjectSchema({"objects": "Lead"})` in the same round as Step 3's queries. Map each input column to a Lead field API name that exists and is createable. Required: `LastName` and `Company` (plus any other field the schema marks required without a default). Picklist values (for example `LeadSource`, `Status`) must match the schema exactly; if a value doesn't fit, leave the field empty. Unmapped columns go into `Description` as "Imported note: …" only if the rep agrees.

### Step 3: Classify against Salesforce (one parallel round)
```
soqlQuery Lead    WHERE IsConverted = FALSE AND (Email IN (...) OR (LastName IN (...) AND Company IN (...)))
soqlQuery Contact WHERE Email IN (...) OR (LastName IN (...) AND Account.Name IN (...))
soqlQuery Account WHERE Name IN (...)
```
Duplicate checks look across the whole org the rep can see, not just records they own, so they don't create a lead someone else already has. Batch the IN lists (up to ~200 values per query).

Label each row: **New Prospect**, **Existing Lead**, **Existing Contact**, **Potential Duplicate** (fuzzy or partial match, needs a decision) or **Incomplete Record** (missing LastName or Company).

### Step 4: Present and confirm
```markdown
## Lead Ingestion: [file name]

| Classification | Count |
|---|---|
| New Prospect | [n] |
| Existing Lead | [n] |
| Existing Contact | [n] |
| Potential Duplicate | [n] |
| Incomplete Record | [n] |

**Field mapping:** Name → FirstName/LastName · Company → Company · Email → Email · Source → LeadSource ("Trade Show") · …

**Needs your decision:**
- [Name, Company]: potential duplicate of [existing record link]: create new, skip, or update the existing one?
- [Name]: missing Company: provide it or skip?

Shall I create the [n] New Prospect leads?
```
- Counts only, never a row-per-lead table. Show at most 3 sample rows if the mapping needs checking.
- Walk Potential Duplicates and Incomplete Records one at a time.
- Updating an existing record instead of creating one follows the write approval protocol in `sales-pursuit-core`.

### Step 5: Create
After an explicit yes:
- Call `createSobjectRecord({"sobject-name": "Lead", "body": {...}})` once per confirmed lead, with `body` as an object. Issue the calls in parallel batches of up to 10.
- Collect the returned Ids. On an error for one lead, keep going with the rest, then report failures with the reason. Don't retry Apex or validation errors (see `salesforce-conventions.md`).
- For more than ~100 leads, warn first that this takes many calls and suggest Salesforce Data Import Wizard as the alternative; continue only if the rep says so.

### Step 6: Rank the new leads
Use the `score-governance` skill, **Model 1 (Lead Priority)**, on the leads just created. Show one line with the result (created / skipped / failed counts), then a table of the **High Priority leads to work first** (at least 3, highest first, using Model 1's output columns), with a one-line reason each, and name the single lead to contact first. If fewer than 3 score High, fill with the next best and label them.

### Step 7: Offer enrichment
New leads hold only what the file contained. In one or two sentences, offer enrichment with the `record-enrichment` skill:
- 1 to 3 new leads: "Want me to enrich these 3 leads now (LinkedIn, company news, web)?"
- 4 or more: list name and company briefly and ask which to enrich ("a few names, the top 5, or all"). Enrichment uses the rep's Apify credits, so the rep picks.

Never start enrichment without a yes.

## Related Skills
- **score-governance**: Model 1 scoring used in Step 6
- **record-enrichment**: fills the new leads' enrichment fields after a yes in Step 7
- **account-research**: a full company brief on one lead after import

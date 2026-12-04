---
name: record-enrichment
description: >
  Fill in a Salesforce record's enrichment fields (current and previous employer
  and job title, identity match status, LinkedIn URLs, seniority, department, HQ,
  employee range, former customer, account entry opportunity, signals, confidence,
  source and summary) from external research, then update the record after the
  rep approves. Trigger when the rep asks to "enrich" a lead, contact, account or
  opportunity, to "fill in the missing fields", "research and update this record",
  or "find out more about this lead and update Salesforce", and after a lead
  import when the rep says yes to enrichment. For "is this the same person / did
  they change companies", also use identity-employment-verification; it owns the
  identity verdict this skill depends on.
---

# Record Enrichment

> Sales Pursuit: follow the `sales-pursuit-core` skill for Salesforce queries and writes (the rep's own org, via the Salesforce connector) and for Apify research.

Turn a thin Salesforce record into one a rep can act on, using only what external research can actually prove.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                      RECORD ENRICHMENT                           │
├─────────────────────────────────────────────────────────────────┤
│  SCHEMA    getObjectSchema → real API names, writable fields     │
│  READ      one soqlQuery for the record's current values         │
│  RESEARCH  Apify LinkedIn + Apify news + web search, in parallel │
│  VERIFY    same person? name + profile URL + chronology          │
│  MAP       evidence → field, one source URL per value            │
│  APPROVE   current → proposed table, explicit yes                │
│  WRITE     one updateSobjectRecord call                          │
└─────────────────────────────────────────────────────────────────┘
```

## Getting Started
Enrichment applies when a record exists, its enrichment fields are empty, and the gap can be filled from public sources. The output is a changed Salesforce record, not a research report. If the rep wants to *know* something rather than have the record *changed*, use `account-research` instead.

Before starting, read `references/enrichment-fields.md` (field list, evidence rules, confidence criteria).

## Tools Used

| Step | Tool | Notes |
|---|---|---|
| Field names | `getObjectSchema` | Authority on API names, types, picklist values and `updateable` |
| Read the record | `soqlQuery` | One query, complete field list: identifying fields, every enrichment field, Account Engagement fields |
| Person research | Apify LinkedIn profile actor | Title, employer, tenure, career chronology, profile URL |
| Company research | Web search, Apify news actor | Company profile, funding, expansion, leadership signals |
| Write | `updateSobjectRecord` | Once, with every approved field; `body` is an object |

## Execution Flow

### Step 1: Scope and cost
- One record: go ahead.
- 2 to 3 records: confirm the list in one line, then go.
- 4 or more: enrichment uses the rep's Apify credits and takes a research pass per record. Ask which ones to enrich, then work in batches of up to 3, with one approval table per batch.

### Step 2: Schema and research (one parallel round)
Issue together:
- `getObjectSchema` for the object
- for a person (Lead, Contact): the Apify LinkedIn actor, and the `identity-employment-verification` skill
- the Apify news actor for the company, when recent signals would inform Account Entry Opportunity
- web searches for the person and the company

If the Apify connector isn't connected, use web search and say so in the summary.

### Step 3: Read the record
Once the schema is back, run one `soqlQuery` for the record selecting Id, the identifying fields (name, company, email, title), every enrichment field the schema has, and any Account Engagement (Pardot) fields. Fetch Apify dataset items in this same round. Run at most one more targeted search to settle a specific contradiction.

Drop at this step, and never write:
- anything the schema marks not `updateable` (one such field makes Salesforce reject the whole update)
- the **Account Engagement / Pardot fields** (Score, Grade, First/Last Activity, Comments, Notes, Created Date, Campaign, Hard Bounced, URL). Read them and reflect them in the Enrichment Summary.
- fields that already hold a value, unless research positively contradicts it (report the contradiction rather than silently replacing it)

If the org has none of the enrichment fields, say so and offer the findings as a research summary instead (or as a Task or note, with approval).

### Step 4: Verify identity before any employment claim
Common names are the standard failure: two people, same name, different companies. Before proposing Current or Previous Employer or Job Title, confirm name, profile URL and career chronology all line up and the role stays in a comparable function, following `identity-employment-verification`. If identity doesn't check out, propose no employment field and say why.

### Step 5: Map evidence to fields

| Field | Propose it when | Leave it empty when |
|---|---|---|
| Current Employer / Current Job Title | A verified profile shows the current role | Identity unconfirmed, or sources disagree |
| Previous Employer / Previous Job Title | The chronology shows the immediately prior role | Only the current role is visible |
| Identity Match Status | You ran the verification and reached a verdict | You did not run it |
| Former Customer | **Salesforce** shows a prior closed-won relationship | Inferred from the web (this is a CRM fact only) |
| Account Entry Opportunity | The move or role credibly opens an account not already engaged | It's just a new name at a known account |
| Lead / Company LinkedIn URL | You retrieved the URL and confirmed it is this person or company | You would be guessing from a name pattern (never fabricate one) |
| Seniority Level / Department | The verified profile states or clearly implies it, and it is one of the schema's exact picklist values | No picklist value fits, or identity is unconfirmed |
| Company HQ Location / Employee Count Range | A company-level source states it | Only a vague or outdated mention exists |
| Real Estate Signal / Facility Square Footage | A dated news or real-estate source reports a specific lease or expansion | You'd be extrapolating from unrelated growth |
| ESG Initiative Flag | A company source documents an ESG or sustainability initiative | No evidence (leave the checkbox untouched; don't write `false`) |
| Enrichment Confidence | Anything else is proposed: High (2+ independent sources agree), Medium (one solid source), Low (partial or conflicting) | Nothing else is proposed |
| Enrichment Date | Anything else is proposed: today's date | Nothing else is proposed |
| Enrichment Source | Always, when anything else is proposed | Nothing is proposed |
| Enrichment Summary | Always, when anything else is proposed: 3 to 5 lines (who they are now, what changed, why it matters commercially, engagement signals from the record, what stayed unresolved), each claim next to its source URL | Nothing is proposed |

Conflicting sources mean unresolved, not "take the newest". Leave the field empty and name the conflict in the summary.

### Step 6: Approve, then write
Follow `sales-pursuit-core/references/write-approval-protocol.md`:
1. Show a table with Field | Current | Proposed | Source for every field you propose.
2. Ask "Shall I update [record link]?"
3. After a yes, call `updateSobjectRecord` **once** with all approved fields: `{"sobject-name": "Lead", "id": "00Q...", "body": {"Current_Employer__c": "Acme Corp", ...}}`.
4. On an error, fix the field it names and retry once with the remaining fields. Never a third attempt; never retry Apex or validation errors.

If research proved nothing, don't propose a write. Say what you looked for and what you found.

### Step 7: Report honestly
Say what was written, what was not, and why. "Employer and title updated; identity match left blank because two people share this name at different firms" is a good outcome. Nine fields with two guessed is not.

## Output Format
Approval request:
> **[Aisha Koh](<record link>)**: proposed enrichment
>
> | Field | Current | Proposed | Source |
> |---|---|---|---|
> | Current Employer | (empty) | Northwind Logistics | [LinkedIn](https://...) |
> | Current Job Title | (empty) | Facilities Director | [LinkedIn](https://...) |
> | Enrichment Confidence | (empty) | Medium | |
>
> **Not proposed:** Identity Match Status (the LinkedIn chronology doesn't cover 2023).
> Shall I update Aisha's record?

After the write:
> **[Aisha Koh](<record link>)**: enriched. **Updated:** Current Employer, Current Job Title, Enrichment Confidence, Source, Summary. **Suggested focus:** she moved into a buying role at a target account; a warm intro through her previous company's contacts is worth trying.

## Related Skills
- **identity-employment-verification**: the identity verdict that gates every employment field
- **account-research**: a company brief when the rep wants to read research rather than change a record
- **lead-ingestion**: the bulk import that creates the thin records this skill fills
- **score-governance**: prioritising the enriched records afterwards

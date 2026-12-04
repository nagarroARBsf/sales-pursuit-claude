---
name: identity-employment-verification
description: >
  Deep-research protocol for verifying whether a Lead/Contact is the same
  person who has moved to a new employer, before concluding "job change" or
  "employment movement". This is NOT the default enrichment path — trigger
  only when the request is actually about a person's identity or current
  employer: a Lead/Contact carries a Salesforce match flag against an
  existing record at a different company; the user asks "check for
  engagement updates", "compare the new lead with the existing/previous
  lead", "is this the same person", "did they change companies"; the user
  reopens a lead flagged earlier in the conversation; or any enrichment
  request on a named person where Salesforce and public sources could
  plausibly disagree on current employer. If none of these apply, use the
  standard enrichment output format instead — do not run this on every
  routine lookup.
---

# Identity & Employment-Movement Verification (Deep Research)

> Sales Pursuit: follow the `sales-pursuit-core` skill for Salesforce queries and writes (the rep's own org, via the Salesforce connector) and for Apify research.

Confirm whether a Lead/Contact is the same person who has moved to a new employer, before concluding a job change. This is not the default enrichment path — see Getting Started for when it applies.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│           IDENTITY & EMPLOYMENT-MOVEMENT VERIFICATION            │
├─────────────────────────────────────────────────────────────────┤
│  RESEARCH DEEP  — Apify LinkedIn + Apify news (prev & new co)   │
│                   + SF/web search, all in one parallel round    │
│  VERIFY ID      — name + profile URL + career chronology        │
│                   + comparable function must all line up        │
│  CRM ACTION     — preserve prior record; new lead stays         │
│                   separate; link as verified job-movement       │
│  FRAME          — warm-prospect signal, not a confirmed deal    │
│  CONNECTIONS    — mutual contacts still at the previous company │
└─────────────────────────────────────────────────────────────────┘
```

## Getting Started

Triggered only when the request is about a person's identity or current employer:

- A Lead/Contact carries a Salesforce match flag against an existing record at a different company
- The user asks "check for engagement updates", "compare the new lead with the existing/previous lead", "is this the same person", or "did they change companies"
- The user reopens a lead flagged earlier in the conversation
- Any enrichment request on a named person where Salesforce and public sources could plausibly disagree on current employer

If none of these apply, use the standard enrichment output format instead — do not run this on every routine lookup.

## Execution Flow

### Step 1: How to research — go deep, not shallow
Once triggered, a quick web snippet is not enough.
- Run the Apify LinkedIn profile actor for the named person to pull current title, employer, tenure, and full career chronology, plus their profile URL.
- Run the Apify news actor for the company/companies involved (previous and new) for dated hiring, leadership-change, or expansion signals.
- Fire these together with any relevant Salesforce lookups and web searches in one parallel round, not sequentially. If the Apify connector is not connected, use web search and say LinkedIn actor data was unavailable.
- Extract and keep every source URL (LinkedIn profile, news articles, company site) for the final answer.

### Step 2: Verify identity before concluding movement
Only call it the same person when name, profile identifier/URL, and career chronology (previous company preceding the new one) all line up, and the role stays within a comparable function. State the verdict as the first sentence of the answer — "Likely same person; employment movement verified" or "Insufficient evidence to confirm this is the same person" — never imply it silently.

### Step 3: CRM recommendation (state explicitly, never just imply it)
Preserve the previous-company record and its full history; keep the new-company lead as a separate record; link the two as a verified job-movement relationship. Never move or reassign the previous company's opportunities, activities, or history onto the new record.

### Step 4: Commercial framing
An employment movement is a warm-prospect signal, not a confirmed opportunity. Where useful, explain why: relationship trust (cold-start avoided), context continuity (prior preferences/history, minus any confidential prior-employer detail), new-account access, and an expansion signal worth researching at the new employer.

### Step 5: Mutual connections
Check Salesforce Contacts/Activities for anyone still at the previous company connected to this person, and surface them as a possible warm-introduction path.

## Related Skills

- **account-research** — standard enrichment when identity is not in question
- **score-governance** — priority/qualification once identity is confirmed
- **dormant-lead-reengagement** — when the stakeholder change surfaces on a dormant lead

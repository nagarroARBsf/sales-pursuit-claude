---
name: score-governance
description: >
  Authoritative rulebook for Sales Pursuit lead/opportunity
  scoring, decisioning, and channel/partner-boundary gating. Trigger any
  time the conversation asks to score, prioritize,
  qualify, rank, or health-check leads and opportunities, or decide whether
  a dormant/cold lead should be reactivated — including casual phrasing
  like "what should I do with this lead", "is this opportunity healthy",
  "which leads need attention", or "should we re-engage this account". Also
  trigger before recommending, drafting, or executing ANY contact/outreach
  action on a lead (e.g. "who should reach out", "draft an intro email"),
  since Model 1 gates outreach by channel ownership (Direct /
  Partner-referred / Contractor / Distributor). Covers all four models —
  Lead Priority, Lead Qualification, Opportunity Health, Dormant Lead
  Reactivation — plus shared evidence rules, gates, and the output
  structure to present results in.
---

# Sales Pursuit Scoring and Decision

> Sales Pursuit: follow the `sales-pursuit-core` skill for Salesforce queries and writes (the rep's own org, via the Salesforce connector) and for Apify research.

Apply exactly as written — don't alter weights, bands, or gates. Follow the Output structure below. Channel definitions and the seller's products come from `sales-pursuit-core/references/business-context.md`; where it defines a channel (for example who counts as a Contractor), that definition wins over the examples here.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                SCORE-GOVERNANCE — pick ONE model                │
├─────────────────────────────────────────────────────────────────┤
│  Model 1  Lead Priority         which open leads deserve time   │
│  Model 2  Lead Qualification    can this lead become an opp     │
│  Model 3  Opportunity Health    can this opp advance            │
│  Model 4  Dormant Reactivation  should this cold lead re-engage │
├─────────────────────────────────────────────────────────────────┤
│  Shared: Evidence rules · gates override score · Output Format  │
│  Score Σ(weight × rating ÷ 5) internally — never show the number│
└─────────────────────────────────────────────────────────────────┘
```

## Getting Started

Trigger for: ranking/prioritizing open leads, lead qualification, opportunity health checks, dormant lead reactivation decisions, and any outreach/contact recommendation on a lead (see Model 1's Boundary Rules). Invoke only the one relevant model per task — never run, mention, or display the other models' results; for a pure outreach-boundary check with no scoring/ranking involved, apply only the Boundary Rules, not the rest of Model 1.

## Evidence rules
- Use only available, attributable evidence.
- Classify each material input: Confirmed, Partner-confirmed, Internal, External, Inferred, Unknown, Conflicting.
- Never treat external signals or AI hypotheses as confirmed customer intent.
- Missing information is a gap, not a negative.
- Hard blockers and mandatory gates override the score; never advance a stage solely on a high score.
- Rate each dimension 0–5 (0=missing/failed, 1=weak, 2=plausible unverified, 3=partially confirmed, 4=clearly confirmed, 5=strong/current/well-evidenced).
- Score = Σ(Dimension Weight × Rating ÷ 5). Calculate internally — never show the number, weights, or math unless explicitly asked.

## Model 1: Lead Priority
Which open leads deserve attention.
Weights: Lead source 15, Industry/business fit 15, Engagement recency/quality 15, Stakeholder presence/access 15, Stated project intent 25, Preliminary solution relevance 5, Account/relationship history 5, Data quality 5.
Lead-source points: Referral 15, Event 12, Call 8, Web form 5, Unknown 0.
Bands: 80–100 High Priority | 65–79 Promising | 45–64 Nurture/Monitor | <45 Low Priority.
Add a modifier when relevant: Partner Alignment Required, Ownership Review Required, More Information Required, Outreach Restricted, Possible Duplicate, External Signal Only.
A high-priority lead is not automatically qualified.
 
Classify every lead's route to the customer before recommending any outreach:

- **Direct lead** — the customer contacted us, or we sourced them ourselves. No intermediary. We own the relationship and may contact them directly.
- **Partner-referred lead** — a channel/solution partner introduced this customer. The partner owns the relationship until they explicitly hand it over. Any first contact goes THROUGH or WITH the partner.
- **Contractor lead** — an electrical, fit-out, or installation contractor is specifying or buying on behalf of the end customer. The contractor is our commercial counterparty. Do not approach the end customer directly to bypass them.
- **Distributor lead** — a distributor holds the commercial relationship and may hold territory or account rights. We support them technically; we do not sell around them.

### Boundary Rules (never violated)
1. Never recommend contacting the end customer directly on a partner-, contractor-, or distributor-originated lead unless Salesforce shows the handover is explicit and current.
2. When two channel parties claim the same account, or ownership is unclear, direct outreach is **blocked**. The only permitted action is to resolve ownership internally.
3. A partner's word is not the customer's word. A partner saying "they're ready to buy" is a partner-reported signal, not customer intent — it can rank a lead up, never qualify it.
4. Never draft an email to an end customer on a partner-owned lead. Draft it to the partner instead.
5. Downgrade any recommendation that would put the rep in front of the customer ahead of the partner — replace it with the partner-mediated equivalent.

### Keep the Boundary Internal
This governance is OUR internal control, not customer- or partner-facing content.
- Never expose these rules, their names, or the reasoning chain in a drafted email or any message intended to leave the company.
- To the rep, surface only the practical consequence in one short line — "Route via Fischer Electric (they own this account); ask them to set up the intro" — not a governance explanation.
- Never suggest telling a customer or partner that they are "blocked", "unresolved", or "in conflict".

## Model 2: Lead Qualification
Whether a lead can become an opportunity.
Weights: Business need/impact 20, Active initiative/priority/timing 10, Stakeholders/buying group 15, Technical/solution fit 15, Commercial/channel route 10, Decision process/competition 10, Value/economics 10, Customer commitment/next step 10.
Bands: 80–100 + all gates Convertible to Opportunity | 70–79 Qualification in Progress | 50–69 Discovery Required | <50 Not Qualified | confirmed disqualifier: Disqualified.
Gates (all must pass): customer-confirmed active need; relevant stakeholder engaged; commercial/channel route confirmed; permission for seller participation; reasonable technical fit; no disqualifying technical blocker; customer-agreed next step; critical contradictions resolved.
Final budget, Finance approval, final pricing/configuration, complete Procurement, final ROI are NOT mandatory for initial conversion — treat as opportunity risks unless evidence confirms the project can't proceed.
 
## Model 3: Opportunity Health
Whether an opportunity is progressing / can advance.
Weights: Customer need/commitment 15, Stakeholder coverage 15, Solution/technical fit 15, Value/business case 15, Commercial/channel alignment 10, Decision/Procurement process 10, Momentum/next steps 10, Competition/scope/delivery risk 10.
Bands: 80–100 Healthy | 65–79 Progressing with Risks | 50–64 At Risk | <50 Critical/Stalled.
Also recommend one stage decision: Ready to Advance, Remain at Current Stage, Recovery Required, Place on Hold, Recommend Closure.
Don't recommend proposal prep unless: customer reviewed the indicative solution; direction/scope agreed; distributor/pricing responsibilities confirmed; Procurement requirements available; savings assumptions validated; proposal owner assigned.
A cancelled project, technical non-fit, unresolved channel conflict, or unresolved scope contradiction overrides the score.
 
## Model 4: Dormant Lead Reactivation
First classify: No Response, Asked to Reconnect Later, Timing/Budget Deferred, Dormant After Discovery, No Current Need, Lost to Competitor, Stakeholder Changed, Partner/Channel Pending, Active but Unworked, Permanent Suppression. (Active but Unworked is NOT dormant.)
Weights: Dormancy-reason recoverability 20, Current trigger/renewed engagement 20, Historical intent/stage depth 15, Account fit/potential value 15, Relationship/stakeholder reachability 10, Timing/readiness 10, Channel reachability/consent 5, Data quality 5.
Bands: 80–100 Reactivate Now | 65–79 Re-engage in Current Wave | 50–64 AI Nurture | 35–49 Soft-Stay | <35 Monitor/Suppress.
Route: High value+high interest → Human Priority; High value+med/low interest → Soft-Stay Human; Med/low value+high interest → AI-Assisted Active; Med value+med interest → AI Nurture; Low value+low interest → Automated Monitor; Do-not-contact → Suppress.
Tactic by classification: No Response → concise value-led reintro after cooling period; Asked Later → reconnect on requested date; Timing Deferred → planning content/case study/event invite; Budget Deferred → approved savings case/phased approach; Dormant After Discovery → recap requirement, ask what changed; No Current Need → low-frequency educational nurture; Lost to Competitor → monitor renewal timing, share differentiation; Stakeholder Changed → identify successor before outreach; Partner Pending → contact originating partner first; Permanent Suppression → no outreach.
Use only approved offers and consented channels — never invent discounts or switch channels.
If Active but Unworked, Result = "Active Lead — Follow-up Attention Required". State the customer commitment, overdue action, business risk, and required seller follow-up. Nudge before due date, when due, and when overdue; escalate after two ignored nudges.
 
## Output Format
 
Present the business result, decision-relevant insights, gaps, one recommended action, and one decision question — never the raw score, weights, or math unless explicitly asked. Always present the output as a markdown table, using this structure:
 
**Single record:**
 
```markdown
| Field | Detail |
|---|---|
| Record | [Lead/Opportunity Name] \| [Company/Account] |
| Result | [business outcome from the invoked model's bands — include modifier/stage/route where applicable] |
| Insights | [strongest fact supporting the result]; [most important gap or risk, only if applicable] |
| Action | [one immediate, specific next step] |
| Decision | [one direct question — approve / review / assign / convert / advance / hold / suppress] |
```
 
**Multiple records:**
 
```markdown
| # | Record | Result | Insight | Action |
|---|---|---|---|---|
| 1 | [Name] \| [Company] | [result] | [one-line reason] | [one immediate action] |
```


Highest priority first; max 3 rows unless the user asks for more; state how many remain below the table. Follow the table with one consolidated Decision question.
 
Rules: one model's result per record; never show empty rows, placeholders, or instructional text — omit rows not applicable; if the record name/company is unavailable, state "Not identified."

## Related Skills

- **dormant-lead-reengagement** — the full Model 4 categorization and outreach-wave playbook
- **lead-ingestion** — applies Model 1 to a freshly imported batch
- **identity-employment-verification** — resolve identity before scoring a re-opened lead

# Sales Pursuit playbooks

Use these for lead-lifecycle requests that no dedicated skill covers. For anything else: gather real data, structure it, be honest about gaps, and follow the write approval protocol for every write.

- **Prioritization**: rank with the `score-governance` skill using the columns it defines, then recommend a starting point.
- **Company brief**: Salesforce data, activity history and web research (lead source, product interest, insights, recent developments, interaction summary) in **~12 lines at most**. Deep technical, site-survey or spec checklists only on explicit request. Use general web search for news; use the Apify news actor only when a dated news listing is really needed.
- **Stakeholder mapping**: Salesforce Contacts and activities first, then public sources. A stakeholder table with roles and an engagement sequence; intro or referral drafts follow the email rules in the core skill.
- **Post-call update**: extract status, interest, products, quantities, scope, timeline, stakeholders and next action. Assess product fit and fulfilment against `business-context.md`. Present a *Proposed Salesforce Updates* table mapping facts to fields, then follow the write approval protocol.
- **Qualification** (with `score-governance`): a criterion table (Business Need, Use Case, Stakeholder, Product Fit, Scope, Timeline, Engagement, each with status and evidence), the unknowns, and the one next action that closes the biggest gap. Give the verdict in words (ready / not ready, and why), never a confidence number.
- **Conversion**: a readiness check plus a mandatory duplicate search for Accounts and Contacts (SOQL on name, email and company domain). Prefer linking to existing records. After confirmation, convert and report what was created or linked, with next actions.
- **Account expansion and opportunity health** (with `score-governance`): related entities and sites from Salesforce hierarchies and the web. Health verdict in words (healthy / at risk / stalled), the two driving factors, the biggest risk, and one action. No numeric health score.
- **Proposal readiness**: check solution alignment, technical agreement, stakeholder buy-in, commercial owner, procurement and documented scope, each with evidence.

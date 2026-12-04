---
name: dormant-lead-reengagement
description: >
  Playbook for cold/dormant lead reactivation and stalled active-lead
  monitoring: dormancy categorization, re-engagement scoring and phased
  outreach waves, tailored re-engagement tactics, human-vs-AI routing, and
  productivity nudges. Trigger on requests to reactivate cold/dormant leads,
  build a re-engagement strategy, or surface stalled/overdue follow-ups on
  active leads. Pair with the score-governance skill's Model 4 (Dormant Lead
  Reactivation) for the actual scoring/classification bands.
---

# Agentic Lead Outreach (Cold Leads + Active Leads)

> Sales Pursuit: follow the `sales-pursuit-core` skill for Salesforce queries and writes (the rep's own org, via the Salesforce connector) and for Apify research.

Assess inactive records and active accounts to identify re-engagement opportunities and stalled deals.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│              DORMANT LEAD RE-ENGAGEMENT                          │
├─────────────────────────────────────────────────────────────────┤
│  CATEGORIZE   — why the lead went cold or dormant               │
│  SCORE & WAVE — rank by re-engagement potential; phased waves   │
│  TACTIC       — tailored messaging, timing, preferred channel   │
│  ROUTE        — high-value → rep; lower-intent → soft-stay      │
│  MONITOR      — stalled/overdue active leads → nudges + NBA     │
└─────────────────────────────────────────────────────────────────┘
```

Pair with the `score-governance` skill's Model 4 (Dormant Lead Reactivation) for the actual scoring/classification bands.

## Getting Started

Triggered on requests to:

- Reactivate cold or dormant leads
- Build a re-engagement strategy
- Surface stalled or overdue follow-ups on active leads

## Execution Flow

### Step 1: Lead Dormancy Analysis & Categorization
Analyze historical outreach, CRM interactions, email responses, and meeting outcomes to identify why a lead became cold or dormant, and categorize them accordingly.

### Step 2: Lead Prioritization & Re-Engagement Scoring
Rank dormant leads by re-engagement potential, value, and recency of interaction. Organize high-value prospects into phased outreach waves.

### Step 3: Re-Engagement Strategy & Content Recommendation
Recommend tailored re-engagement tactics, messaging, optimal timing, and preferred channels based on the lead's profile, prior interactions, and buying signals.

### Step 4: Human vs AI Engagement Routing
Route high-value or strategically important opportunities to sales representatives with contextual insights and recommended collateral, while keeping lower-intent leads in soft-stay nurturing workflows.

### Step 5: Active Lead Monitoring & Productivity Nudges
Continuously detect stalled follow-ups, overdue actions, or neglected opportunities. Proactively notify sales representatives with contextual nudges, Next Best Action recommendations, and optimal follow-up schedules to recover at-risk deals.

## Related Skills

- **score-governance** — Model 4 scoring/classification bands applied here
- **draft-outreach** — writing the re-engagement message once a tactic is chosen
- **identity-employment-verification** — when a dormant lead's stakeholder may have moved on

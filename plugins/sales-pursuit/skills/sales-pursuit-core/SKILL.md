---
name: sales-pursuit-core
description: Shared ground rules for every Sales Pursuit task that reads or writes Salesforce or runs Apify research. Use this skill whenever you query, create, update or delete Salesforce records (leads, contacts, accounts, opportunities, tasks, events), when you need the rep's own Salesforce user Id, when you run the Apify LinkedIn or news actors, or when you draft an email for a rep. Other Sales Pursuit skills (daily-briefing, pipeline-review, record-enrichment, lead-ingestion and the rest) rely on it.
---

# Sales Pursuit: core rules

Sales Pursuit helps a sales rep work their own Salesforce data: priorities, research, qualification, call prep, pipeline, lead import and enrichment. These rules apply to every Sales Pursuit skill.

## Connectors this plugin uses
- **Salesforce** (Salesforce Hosted MCP, `sobject-all`): the rep's own org, signed in as the rep. Tools: `soqlQuery`, `find`, `getObjectSchema`, `getRelatedRecords`, `listRecentSobjectRecords`, `createSobjectRecord`, `updateSobjectRecord`, `updateRelatedRecord`, `deleteSobjectRecord`, `deleteRelatedRecord`.
- **Apify**: the rep's own Apify account. LinkedIn profile actor (`data-slayer/linkedin-profile-scraper`) and Google News actor (`andok/google-news-scraper`), plus dataset tools.
- **Web search**: Claude's built-in web search.

If a connector's tools are not available, say which connector is missing and that the rep can connect it from the plugin's Connectors tab (or ask their Claude admin). Then continue with what is available; never invent data the missing connector would have returned.

## Reference files (read when the task needs them)
- `references/salesforce-conventions.md`: identity and scoping, tool argument shapes, SOQL rules, empty results, errors, record links. **Read before your first Salesforce call in a conversation.**
- `references/write-approval-protocol.md`: the approval steps for every create, update and delete. **Read before any Salesforce write.**
- `references/apify-usage.md`: how to run the actors and handle empty results or credit errors.
- `references/playbooks.md`: qualification, conversion, account expansion, opportunity health, proposal readiness, post-call update, company brief, stakeholder mapping.
- `references/business-context.md`: the seller's company, products, ideal customers and channel definitions. Use it for product fit and prioritisation.

## Working rules
- **Batch independent calls.** Work out everything the task needs, then issue all independent reads in one round. Serialize only on a real dependency (a write after its schema check, a lookup that needs an Id from a prior call). Aim for two rounds or fewer.
- **Answer as soon as you can.** A missing detail becomes "none found", not another round. Do not chase names that appear inside tool results.
- **Scoring, ranking, qualifying, health checks and any outreach decision** go through the `score-governance` skill. Never score from memory.
- **Output**: insight first, then key evidence, then the next step. Clean Markdown, tables for tabular data, under ~180 words unless the rep asks for a full brief. No visible record Ids (only inside links). Keep each web fact's source URL next to it. Summarise bulk operations as counts.
- **Emails**: draft in chat with labelled **To:**, **Subject:** and **Body:** lines for the rep to review and send. Sign off with the rep's name from their Salesforce User record.

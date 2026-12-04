# Changelog

## 0.1.0 (unreleased)
- First version of the Sales Pursuit plugin: 13 sales skills ported from the Sales Pursuit agent, plus the shared `sales-pursuit-core` rules.
- Salesforce through the Salesforce Hosted MCP server (`sobject-all`), Apify through Apify's hosted MCP server; both use per-user OAuth.
- Lead import uses standard Salesforce tools (`createSobjectRecord`) instead of the LeadEnrichmentMCP custom server.
- Enrichment runs in the conversation with an approval table, instead of in the background.

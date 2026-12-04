# Salesforce setup for Sales Pursuit (once per org)

Done by a **Salesforce admin**. It lets Claude sign each rep in to your org through the Salesforce Hosted MCP server. Nothing is stored by Nagarro; each rep's Salesforce session belongs to that rep.

> Check each step against Salesforce's current documentation: [Hosted MCP Servers: Create an External Client App](https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/create-external-client-app.html) and [Connect MCP Clients](https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/client-connection-overview.html).

## 1. Turn on Hosted MCP Servers
Setup → search **MCP** → enable the Salesforce Hosted MCP Servers and the `sobject-all` server for your org.

## 2. Create an External Client App
Setup → **External Client App Manager** → **New External Client App**. (A classic Connected App does not work for Hosted MCP.)

| Setting | Value |
|---|---|
| Enable OAuth | On |
| Callback URLs | `https://claude.ai/api/mcp/auth_callback` (claude.ai, Desktop, Cowork, mobile) and `http://localhost:8080/callback` (Claude Code) |
| OAuth scopes | Access Salesforce Hosted MCP Servers (`mcp_api`), Perform requests at any time (`refresh_token`, `offline_access`) |
| Require PKCE | On |
| Require secret for Web Server Flow | Off (Claude is a public client) |
| Permitted users | Admin-approved users are pre-authorized, then assign the permission set or profile for your sales reps; or "All users may self-authorize" |
| Refresh token policy | Valid until revoked, or your company's standard |

Save, then copy the **Consumer Key**. Give it to your Claude Org Owner. It is not a secret.

## 3. Endpoint
- Production: `https://api.salesforce.com/platform/mcp/v1/platform/sobject-all`
- Sandbox: use the `/sandbox/` variant from Salesforce's documentation.

## 4. Optional: enrichment fields
`record-enrichment` fills custom Lead fields (for example `Current_Employer__c`, `Enrichment_Confidence__c`) when they exist. Without them it still works: it proposes standard fields only and offers its findings as a summary. The field list is in `plugins/sales-pursuit/skills/record-enrichment/references/enrichment-fields.md`.

## Troubleshooting
- **`redirect_uri_mismatch`**: the callback URL must match exactly, including scheme and trailing slash.
- **`OAUTH_APP_ACCESS_DENIED` / app not approved**: the rep isn't a permitted user of the External Client App.
- **Tools missing after sign-in**: the rep's profile lacks API access, or the `sobject-all` server isn't enabled.

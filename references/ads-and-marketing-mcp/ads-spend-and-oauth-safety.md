# Ad-Spend Safety, OAuth Isolation & Marketing MCP Hygiene

Advertising MCP servers can directly create campaigns, alter bids/budgets, and access customer attribution or Conversions API PII—treat every write action as a high-risk financial operation.

## 1. Spend-Safety & Read-First Defaults
- **Writes disabled by default:** Enable read/reporting tools (`get_campaigns`, `google_ads_validate_query`, GA4 analytics) without write tools unless campaign mutation is explicitly requested.
- **Paused-by-default creation:** Any newly created campaign, ad group, or creative must be created with status **`PAUSED`** and previewed with exact daily/lifetime budget, geo targeting, and audience scope before the user approves activation.
- **Explicit approval gate on budget/status writes:** Never activate a paused campaign, raise budgets, or modify bidding strategies without explicit human confirmation.

## 2. Credential, OAuth & Privacy Boundaries
- **Prefer OAuth 2.1 PKCE or local-only `stdio` secrets:** Do not paste Google Ads developer tokens, Meta App Secrets, or TikTok access tokens into prompts or unvetted remote endpoints. Keep self-hosted `.env` files gitignored.
- **Account & MCC scoping:** Scope OAuth tokens/developer access strictly to intended ad accounts (`customer_id` / `ad_account_id`)—use sandbox/test accounts during development.
- **Conversions API & Customer List PII:** Hash customer identifiers properly where required and avoid sending raw customer lists/PII to third-party hosted MCP servers without verifying data-retention/DPA terms.

## 3. Token Efficiency & License Accuracy
- Prefer **dispatcher-based** tool families or `raw_data=true` JSON modes over loading hundreds of individual ad-platform tool schemas into the context window.
- Pin MCP dependencies statically (`references/agent-harness-security/mcp-dependency-and-supply-chain-review.md`).
- Note license differences: `google-ads-python`, `python-analytics-data`, `AdPort`, and `getmcpads-com/*` servers are `Apache-2.0`; `RoyAzran/mcp-ads`, `amekala/ads-mcp`, and `markifact-mcp` are `MIT`; `facebook-python-business-sdk` uses the **Facebook Platform License** (review terms before redistribution).

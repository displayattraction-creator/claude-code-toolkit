# GraphQL, gRPC & HTTP Request Smuggling / Cache Poisoning

## Standards Mapping
- **OWASP API Security Top 10:** API2, API3, API4 (Unrestricted Resource Consumption), API5 (BFLA), API8 (Security Misconfiguration)
- **OWASP Web Security:** A01, A04, A05
- **CWE:** CWE-444 (HTTP Request Smuggling), CWE-770 (Allocation of Resources Without Limits), CWE-285 (Improper Authorization)

---

## 1. Attack Techniques and Vulnerability Classes
- **GraphQL:** Missing field/resolver authorization, introspection leakage in production, alias/batching/deep-nesting DoS, and REST-vs-GraphQL authorization drift.
- **gRPC:** Exposed server reflection in production, missing per-method/per-object auth interceptors, unvalidated metadata headers.
- **HTTP Smuggling & Cache Poisoning:** Front-end/back-end desync (`Content-Length` vs `Transfer-Encoding`, HTTP/2 downgrade) or unkeyed headers (`X-Forwarded-Host`, `X-Original-URL`) cached for subsequent users.

## 2. How Vulnerabilities Occur
- GraphQL auth checks run only at the HTTP middleware boundary rather than inside object/field resolvers, or query depth/complexity limits are omitted.
- Reverse proxies/CDNs and origin servers disagree on ambiguous framing headers or include unkeyed headers in redirect/HTML generation without `Vary` or strict host allowlists.

## 3. Realistic Attacker Scenarios
A B2B GraphQL mutation lets a member query a nested organization resolver lacking tenant scoping, or an unkeyed `X-Forwarded-Host` header rewrites asset links in a cached public page.

## 4. Affected Technologies and Components
- Apollo Server, Strawberry, Graphene, gqlgen, Lighthouse, Envoy/gRPC-Gateway, Nginx/Cloudflare/ALB + origin servers.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local/staging review and synthetic fixtures only—never run batching DoS or shared-cache poisoning against live production caches.
- Verify GraphQL query depth/complexity limits, resolver-level tenant checks, gRPC interceptor auth, and proxy header trust config (`trusted_proxies`).

## 6. Expected Secure Behavior
- GraphQL enforces per-resolver/field authorization, query depth/cost caps, disabled production introspection (when non-public), and bounded batching.
- gRPC enforces default-deny auth interceptors per service/method and disables reflection in production.
- Proxies normalize HTTP/1.1 framing, reject ambiguous `CL`/`TE` headers, and allowlist `Host`/`X-Forwarded-*` exclusively from trusted proxy IPs.

## 7. Reliable Detection Methods
- Inspect GraphQL schema/resolver code for missing context tenant checks, `depthLimit`/cost plugins, gRPC reflection registration, and reverse-proxy header forwarding configs.

## 8. Finding Verification
- Confirm resolver authorization omission or missing query-cost limits in code/config (`FAIL`) and verify cache-key/header handling against local proxy config.

## 9. Framework-Specific Remediation
- Add resolver-level policy checks (e.g., DataLoader/context tenant filter), depth & complexity limits (`maxDepth`, `costLimit`), gRPC auth interceptors, and strict `Host` allowlists + `Vary` headers.

## 10. Regression Tests
Add automated tests asserting unauthenticated/cross-tenant GraphQL fields fail, oversized nested queries are rejected, and untrusted `X-Forwarded-Host` headers are ignored.

## 11. Post-Fix Verification
Re-run the API authorization and proxy configuration tests to confirm rejections hold.

## 12. False-Positive Possibilities
- Intentionally public GraphQL schemas where public read fields have no tenant isolation requirement (still require depth/rate limits).

## 13. Limitations and Untested Scenarios
- Live CDN/load-balancer HTTP/2 downgrade behavior cannot be verified from application source alone (`NOT TESTED` offline).

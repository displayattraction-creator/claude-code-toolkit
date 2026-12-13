# Self-Hosted PaaS, Reverse Proxies, BaaS & Observability Hardening

## Standards Mapping
- **OWASP Top 10:** A01:2021 Broken Access Control / A05:2021 Security Misconfiguration / A10:2021 SSRF
- **OWASP ASVS:** V13 Configuration / V14 Data & Infrastructure
- **CWE:** CWE-250 (Unnecessary Privileges), CWE-284 (Improper Access Control), CWE-918 (SSRF)

---

## 1. Attack Techniques and Vulnerability Classes
- **Docker Socket (`docker.sock`) Host Escape:** Control planes (`Portainer`, `Coolify`, `Dokploy`, `Traefik`, `Dozzle`, `Watchtower`) with direct `/var/run/docker.sock` access allow container creation or host root escalation if their UI/API is compromised.
- **Exposed Admin & Telemetry Surfaces:** Unauthenticated `Prometheus` (`/metrics`), `Netdata`, `Nginx Proxy Manager` (port `81`), `Traefik` dashboard, or `Redis` (`0.0.0.0:6379`) leaking infrastructure secrets or granting command execution.
- **Webhook SSRF & Header Spoofing:** Alert webhooks (`Uptime Kuma`, `Grafana`, `GlitchTip`) hitting cloud metadata (`169.254.169.254`) or internal subnets, and reverse proxies (`Caddy`, `Traefik`, `Nginx`) trusting spoofed `X-Forwarded-*` headers.
- **BaaS Over-Exposure:** Shipping `Supabase` `service_role`, `Hasura` admin secret, `Appwrite` API key, or `MinIO` root keys to clients, or leaving tables/buckets without RLS/ACLs.

## 2. How Vulnerabilities Occur
- Default Docker Compose examples bind admin ports on `0.0.0.0`, mount `docker.sock` read-write, or omit network segmentation and SSO/MFA.
- BaaS schemas disable RLS or collection permissions during rapid prototyping.

## 3. Realistic Attacker Scenarios
A developer exposes a `Dozzle` or `Traefik` dashboard publicly without authentication, leaking environment-variable secrets from container logs, or leaves `Redis` unauthenticated on a public interface.

## 4. Affected Technologies and Components
- PaaS & Panels (`Coolify`, `Dokploy`, `CapRover`, `Dokku`, `1Panel`, `Portainer`), Proxies (`Caddy`, `Traefik`, `Nginx Proxy Manager`), BaaS & Data (`Supabase`, `Appwrite`, `PocketBase`, `Hasura`, `Directus`, `NocoDB`, `Redis`, `MinIO`), Observability (`Grafana`, `Prometheus`, `GlitchTip`, `Sentry`, `Netdata`, `Dozzle`, `Beszel`, `Uptime Kuma`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local/staging IaC (`docker-compose.yml`, proxy config, RLS SQL/rules) inspection only. Check port bindings (`127.0.0.1:` vs `0.0.0.0:`), `docker.sock` mounts, auth enforcement on dashboards, and webhook URL validation.

## 6. Expected Secure Behavior
- Bind management/metrics UIs to `127.0.0.1` or private VPN/ZTNA interfaces behind SSO/MFA; isolate `docker.sock` behind a least-privilege read-only socket proxy when only read access is needed.
- Enforce `Redis` `requirepass`/ACL + loopback/private network binding; enable PostgreSQL RLS (`Supabase`), strict collection rules (`PocketBase`), and server-only admin keys.
- Strip untrusted `X-Forwarded-*` headers at edge proxies (`Caddy`/`Traefik`/`Nginx`); block private/metadata IP ranges on alert webhooks.

## 7. Reliable Detection Methods
- Review `docker-compose.yml` for `/var/run/docker.sock`, `0.0.0.0:` admin port mappings, missing `REDIS_PASSWORD` / auth env vars, and `scripts/secret_scan.py` over infra manifests.

## 8. Finding Verification
- Unauthenticated dashboard exposure, public `docker.sock` management endpoints, or missing BaaS RLS policies constitute verified configuration evidence (`FAIL`).

## 9. Framework-Specific Remediation
- Add `127.0.0.1:` bind prefixes, put dashboards behind authenticated reverse-proxy SSO/basic+MFA, enable `Supabase` RLS + `Appwrite`/`PocketBase` auth rules, pin container digests rather than blind floating-tag `Watchtower` rollouts in production, and verify non-OSI/copyleft licenses (`AGPL` on `MinIO`/`Grafana`, `RSALv2/SSPLv1/AGPLv3` on `Redis 8`, `MSCL-1.0-GPL` on `Directus`, `FSL` on `Sentry`).

## 10. Regression Tests
Add Compose/IaC static checks failing builds if `docker.sock` is mounted on public-facing containers or admin ports bind `0.0.0.0` without auth.

## 11. Post-Fix Verification
Re-inspect updated Compose/proxy manifests and confirm dashboards return `401`/`403` or stay unreachable outside the private admin network.

## 12. False-Positive Possibilities
- Internal-only lab networks explicitly isolated from internet routing (still require auth for defense-in-depth).

## 13. Limitations and Untested Scenarios
- Live firewall rules, cloud security groups, and runtime container escape defenses cannot be verified from repo manifests alone (`NOT TESTED` offline).

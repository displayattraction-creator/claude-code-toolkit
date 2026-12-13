# External Attack-Surface, DNS & Perimeter Hygiene

## Standards Mapping
- **OWASP Top 10:** A05:2021 Security Misconfiguration
- **OWASP ASVS:** V14 Configuration / V13 API and Web Service
- **CWE:** CWE-284 (Improper Access Control), CWE-940 (Improper Verification of Source of a Communication Channel), CWE-428 (Unquoted Search Path or Element)
- **NIST SSDF:** PW.9, RV.1

---

## 1. Attack Techniques and Vulnerability Classes
- **Dangling DNS & Subdomain Takeover:** Stale `CNAME` or `A` records pointing to deprovisioned SaaS/cloud resources (e.g., deleted storage buckets, PaaS apps, or CDN endpoints) claimed by third parties.
- **Email Domain Spoofing:** Missing or permissive `SPF` (`+all`/`?all`), missing `DKIM` signing, or `DMARC` policies stuck at `p=none` without reporting.
- **Exposed Management, Storage & Repository Artifacts:** Publicly listable object buckets, exposed `.git`/backup archives, or unauthenticated admin endpoints discovered via Certificate Transparency (CT) logs or path probing.
- **Host/OS Configuration Weaknesses & Egress Anomalies:** Unquoted Windows service paths, exposed administrative remote ports (RDP/SMB), or unmonitored outbound tunneling over DNS/ICMP.

## 2. How Vulnerabilities Occur
- Cloud services or SaaS integrations are deleted without removing the corresponding DNS records first.
- DNS TXT records for email authentication are omitted or left in monitoring-only mode indefinitely.
- Automated deployment scripts expose admin interfaces or storage ACLs publicly without network/IAM boundaries.

## 3. Realistic Attacker Scenarios
A retired marketing subdomain still has a `CNAME` pointing to a deprovisioned cloud app host, or a corporate domain lacks `DMARC` `p=reject`, allowing external actors to spoof domain emails.

## 4. Affected Technologies and Components
- DNS zones (Route53, Cloudflare DNS, Cloud DNS), SPF/DKIM/DMARC records, public S3/GCS/Azure Blob buckets, reverse proxies, and Windows/Linux host services.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Passive/authorized inspection of owned domains, DNS zone exports, IaC/Terraform configs, and local host configs only. Never scan third-party infrastructure or run brute-force/DoS tools against unauthorized targets.
- Check DNS `CNAME` targets against active owned resources, verify `SPF` (`-all`) and `DMARC` (`p=reject` or `p=quarantine`) TXT records, and audit storage bucket public-access blocks.

## 6. Expected Secure Behavior
- Deprovision DNS records *before* deleting the underlying cloud/SaaS target; enforce cloud `Block Public Access` on storage buckets.
- Configure strict `SPF` (`-all`), 2048-bit `DKIM`, and `DMARC` (`p=reject` with `rua=` telemetry).
- Restrict administrative protocols (RDP/SSH/SMB) behind VPN/ZTNA, quote all Windows service binary paths, and alert on EDR/AV tampering or anomalous DNS/ICMP egress.

## 7. Reliable Detection Methods
- Diff Terraform/DNS zone files against active cloud endpoints; run authorized passive DNS/SPF/DMARC checks and CI secret/IaC scanners (`scripts/secret_scan.py`, `checkov`, `trivy`).

## 8. Finding Verification
- Confirm dangling DNS targets resolve to an unclaimed vendor error state on owned domains (`FAIL` only on verified owned/authorized assets), or verify missing `SPF`/`DMARC` enforcement in DNS config.

## 9. Framework-Specific Remediation
- Delete stale DNS records atomically in the same IaC PR that removes the backing service; publish strict `SPF`/`DMARC` TXT records; enable bucket public-access blocks and private VPC endpoints.

## 10. Regression Tests
Add IaC/CI policy tests verifying DNS modules clean up records on resource destruction, storage buckets enforce `block_public_acls = true`, and admin ports are absent from public security groups.

## 11. Post-Fix Verification
Re-query owned DNS records and re-run static IaC/bucket ACL checks to confirm stale targets and public exposures are removed.

## 12. False-Positive Possibilities
- Parked or intentionally public static-asset buckets (verify explicit business requirement and lack of sensitive objects).

## 13. Limitations and Untested Scenarios
- Live external DNS propagation, CT log monitoring, and host EDR telemetry require authorized production/SOC access (`NOT TESTED` offline).

# SAML & Federated Enterprise SSO Security

## Standards Mapping
- **OWASP Top 10:** A07:2021 Identification and Authentication Failures
- **OWASP ASVS:** V2 Authentication / V3 Session Management
- **CWE:** CWE-347 (Improper Verification of Cryptographic Signature), CWE-290 (Authentication Bypass by Spoofing), CWE-294 (Replay)

---

## 1. Attack Techniques and Vulnerability Classes
- **XML Signature Wrapping (XSW):** Relocating a legitimately signed `<Assertion>` while injecting an unsigned/tampered `<Assertion>` that the application reads first.
- **NameID Comment Truncation:** Exploiting XML parser mismatches (e.g., `admin<!---->@example.com` vs. `admin@example.com`) between signature canonicalization and attribute extraction.
- **Signature Stripping & Key Confusion:** Removing `<ds:Signature>` or signing with an attacker-controlled IdP certificate when the SP accepts arbitrary embedded certificates.
- **Missing Audience/Recipient Validation & Assertion Replay:** Accepting assertions issued for a different Service Provider or replaying valid assertions inside their validity window.

## 2. How Vulnerabilities Occur
- Custom XML parsing reads `//NameID` or the first `<Assertion>` via XPath rather than strictly extracting attributes *only* from the exact XML node whose cryptographic signature was verified.
- SP metadata trusts embedded `<KeyInfo>` certificates instead of pinning the configured IdP X.509 certificate, or skips `InResponseTo` / assertion ID replay tracking.

## 3. Realistic Attacker Scenarios
An authenticated low-privilege user intercepts a SAML response in a staging test flow, wraps or injects an XML comment inside `NameID`, and tests whether the Service Provider resolves an admin identity.

## 4. Affected Technologies and Components
- `python3-saml`, `pysaml2`, `passport-saml` / `@node-saml/node-saml`, `onelogin/java-saml`, Spring Security SAML, custom XML SSO handlers.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Code/config review and local synthetic XML fixtures only.
- Verify signature enforcement (`wantAssertionsSigned`, `wantMessagesSigned`), pinned IdP certificates, strict `Audience`/`Recipient` checks, and `AssertionID` replay cache.

## 6. Expected Secure Behavior
- Reject unsigned responses/assertions unconditionally; verify signatures against pinned IdP certificates; extract `NameID`/attributes solely from the verified signed DOM subtree; enforce `Audience`, `Recipient`, `NotBefore`/`NotOnOrAfter`, and single-use `AssertionID` replay protection.

## 7. Reliable Detection Methods
- Inspect SAML library settings for `strict: false`, `wantAssertionsSigned: false`, missing `idpCert`, custom XML DOM queries (`getElementsByTagName`), or XML parsers without DTD disabled.

## 8. Finding Verification
- Confirm lax SAML verification flags or unpinned certificate checks in configuration/code (`FAIL`).

## 9. Framework-Specific Remediation
- Enable strict mode (`strict=True`), disable DTD/XXE on the XML parser, pin the exact IdP public certificate, validate `Audience` and ACS `Recipient` URLs, and store seen `AssertionID`s with TTL until `NotOnOrAfter`.

## 10. Regression Tests
Add unit tests ensuring unsigned assertions, mismatched `Audience`, comment-injected `NameID` fixtures, and replayed assertion IDs are rejected.

## 11. Post-Fix Verification
Re-run the SAML verification test suite and confirm all malformed/replayed assertions fail closed.

## 12. False-Positive Possibilities
- Legacy compatibility flags enabled solely in local mock-IdP unit tests (ensure production config remains strict).

## 13. Limitations and Untested Scenarios
- Upstream IdP tenant configuration (Okta/Entra/ADFS conditional access) cannot be audited from SP source code alone (`NOT TESTED`).

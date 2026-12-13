# Server-Side Template Injection (SSTI) & XML External Entity (XXE)

## Standards Mapping
- **OWASP Top 10:** A03:2021 Injection / A05:2021 Security Misconfiguration
- **OWASP ASVS:** V5 Validation, Sanitization & Encoding
- **CWE:** CWE-1336 (Improper Neutralization of Special Elements Used in a Template Engine), CWE-611 (Improper Restriction of XML External Entity Reference)
- **NIST SSDF:** PW.4, PW.8

---

## 1. Attack Techniques and Vulnerability Classes
- **SSTI:** Injecting template syntax (`{{...}}`, `${...}`, `<%= ... %>`) into server-rendered templates to read environment secrets or invoke host functions.
- **XXE:** Supplying crafted `<!DOCTYPE ...>` / `<!ENTITY ... SYSTEM ...>` XML payloads (including inside `.svg`, `.docx`, `.xlsx`, SOAP, or SAML parsers) to read local files or trigger SSRF.

## 2. How Vulnerabilities Occur
- Concatenating user input directly into template source strings (`jinja2.Template(user_str)`, `Twig::create($user_str)`) instead of passing user data strictly as context variables.
- Using default XML parsers (`xml.etree` / `lxml` with entity resolution enabled, Java `DocumentBuilderFactory` without disabling DOCTYPE, PHP `libxml` with external entities enabled).

## 3. Realistic Attacker Scenarios
A synthetic invoice exporter builds an HTML template string via f-string interpolation of a customer display name, or an SVG/XML importer parses uploaded XML with external DTD loading enabled.

## 4. Affected Technologies and Components
- Python (`Jinja2`, `Mako`, `lxml`, `xml.etree`), Node.js (`EJS`, `Pug`, `Handlebars`, `fast-xml-parser`/`libxmljs`), Java (`Freemarker`, `Thymeleaf`, `DocumentBuilderFactory`), PHP (`Twig`, `DOMDocument`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local/staging code review and synthetic inert markers only (e.g., testing harmless arithmetic `{{7*7}}` in a sandboxed fixture—never exfiltrate files or run OS commands).

## 6. Expected Secure Behavior
- Templates are loaded from static files/IDs with autoescaping enabled and user input passed strictly as bound data values; sandboxing alone is not relied on as the sole defense.
- XML parsers explicitly disable DTDs (`disallow-doctype-decl`) and external entities, or use `defusedxml` in Python.

## 7. Reliable Detection Methods
- Search for `Template(`, `render_template_string(`, `Environment(` without `autoescape=True`, and XML parser calls missing `defusedxml` or `FEATURE_SECURE_PROCESSING` / `disallow-doctype-decl`.

## 8. Finding Verification
- Confirm untrusted input reaches a template-compile sink or an XML parser with DTD/external-entity flags enabled before marking `FAIL`.

## 9. Framework-Specific Remediation
- **Python:** Never pass user input to `jinja2.Template()` / `render_template_string()`; use file-based templates and `defusedxml.ElementTree.fromstring()`.
- **Java:** Configure `DocumentBuilderFactory` with `disallow-doctype-decl=true`, `external-general-entities=false`, and `external-parameter-entities=false`.
- **Node/PHP:** Pass user strings only as template context parameters and reject `<!DOCTYPE` / `<!ENTITY` declarations in untrusted XML/SVG uploads.

## 10. Regression Tests
Add unit tests asserting benign template metacharacters (`{{7*7}}`) render literally and XML payloads containing `<!DOCTYPE` are rejected safely.

## 11. Post-Fix Verification
Re-run the unit/integration tests and confirm template strings render as inert text and DOCTYPE XML raises a validation error.

## 12. False-Positive Possibilities
- Static admin-only template strings that never receive external or user-controlled fragments.

## 13. Limitations and Untested Scenarios
- Transitive dependencies (PDF/Office converters) may embed separate XML/HTML renderers requiring runtime inspection (`NOT TESTED` offline).

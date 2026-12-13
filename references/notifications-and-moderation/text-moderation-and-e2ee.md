# Text Moderation & End-to-End Encrypted (E2EE) Messaging

Design patterns for filtering abusive text safely and choosing audited modern cryptographic messaging primitives.

## 1. Layered Text Moderation & Anti-Bypass Hygiene
- **Never rely on naive regex blacklists alone:**
  - Simple word lists (`badwords` `MIT`) are easily bypassed via zero-width characters, Unicode homoglyphs/confusables, leetspeak, or spacing, and complex user-constructed regexes risk **ReDoS** (catastrophic backtracking).
  - Normalize input first (`NFKC` Unicode normalization + strip invisible formatting characters) before matching.
- **Multi-Stage Pipeline:**
  1. Fast deterministic pre-filter (normalized lexical check + rate limits).
  2. ML / NLP scoring (`Detoxify` `Apache-2.0`, `Perspective API`, or LLM moderation prompts) for context-aware toxicity/harassment scoring.
  3. **`ALLOW` / `REVIEW` / `BLOCK` Escalation:** Send borderline scores to human review and log sanitized audit reasons rather than failing open.
- **Repository Check:** Verify upstream availability before depending on older word-filter packages (`surge-ai/better-profanity`, `rlawrence80/purgomalum`, and `jo3l/obscenity` URLs returned `UNAVAILABLE_OR_NOT_FOUND` on GitHub inspection).

## 2. End-to-End Encryption (E2EE) & Cryptography Selection
- **Use audited, actively maintained modern primitives—never roll custom crypto:**
  - **`libsodium` (`ISC`):** Standard high-level primitives (`X25519`, `Ed25519`, `XChaCha20-Poly1305` AEAD, `Argon2id` password hashing).
  - **`MLS` (IETF RFC 9420):** Standard for scalable, forward-secret, post-compromise-secure group E2EE messaging.
  - **`Matrix Rust SDK` (`Apache-2.0`) / `vodozemac`:** Modern audited Rust Olm/Megolm implementation.
  - **`libsignal` (`AGPL-3.0`):** Canonical Signal Protocol (`X3DH` + `Double Ratchet`)—note `AGPL` copyleft implications for proprietary/Apache-2.0 distribution.
- **Deprecation Warning (`matrix-org/olm`):** `libolm` was **officially deprecated on 2024-07-31**; do not adopt it for new systems—migrate to `vodozemac` / `matrix-rust-sdk` or `MLS`.
- **Key Management Invariant:** Private identity keys and ratchet states must stay on client devices (secure enclave/keychain/IndexedDB with strict XSS CSP protection)—never send private E2EE keys to application servers.

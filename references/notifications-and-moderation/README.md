# Notifications, Text Moderation & End-to-End Encryption (E2EE)

Cross-cutting engineering and security guidance for push notifications, real-time messaging, text/toxicity moderation, and end-to-end encrypted messaging protocols.

## On-Demand Loading
- [Push & Real-Time Notification Architecture](push-and-notification-architecture.md) — Server-only VAPID/FCM/OneSignal credentials, push-endpoint SSRF prevention, lock-screen PII hygiene, and accessible toast UI (`Sonner`, `React Hot Toast`, `Notistack`).
- [Text Moderation & E2EE Messaging Security](text-moderation-and-e2ee.md) — Layered profanity/toxicity filtering (Unicode homoglyph & ReDoS defenses) and modern E2EE protocol selection (`libsodium`, `MLS`, `matrix-rust-sdk` / `vodozemac`, `libsignal` AGPL note, `libolm` deprecation).

## Supporting Catalog
Query verified repositories across these pillars offline:
```bash
python scripts/engineering_tooling_catalog.py --pillar notifications --osi-permissive-only
python scripts/engineering_tooling_catalog.py --pillar text_moderation_and_e2ee
```

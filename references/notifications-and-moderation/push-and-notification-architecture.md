# Push & Real-Time Notification Architecture

Security and reliability rules for multi-channel notifications (`Novu`, `ntfy`, `Gotify`, `Apprise`, `FCM`, `OneSignal`, `Web Push` VAPID, `GoRush`, `Mercure`) and in-app toasts (`Sonner`, `React Hot Toast`, `Notistack`).

## 1. Credential & Endpoint Security
- **Keep push keys strictly server-side:** Never bundle `VAPID` private keys, Firebase Admin service-account JSON, OneSignal REST API keys, or `Gotify`/`ntfy` admin tokens into web or mobile client code.
- **Prevent Push-Endpoint SSRF:** When browsers submit a `PushSubscription.endpoint` for `web-push`, validate the URL scheme (`https://` only) and allowlist known browser push domains (FCM, Mozilla autopush, Apple push, Windows WNS)—never blindly `POST` to arbitrary user-supplied URLs.
- **Authenticate real-time channels:** Protect SSE/WebSocket hubs (`Mercure` `AGPL`, `Gotify` `MIT`, `ntfy` `Apache-2.0`) with short-lived per-topic/per-user JWTs rather than shared static tokens or guessable topic names.

## 2. Notification Payload & Lock-Screen Privacy
- **Minimize PII in push payloads:** Mobile/desktop push notifications appear on locked screens and pass through APNs/FCM relays. Send opaque event IDs or generic previews (`"You have a new secure message"`) instead of full message bodies, OTPs, medical/financial details, or PII; fetch sensitive details only after authenticated app open.
- **Verify token ownership on device unbind:** Bind device push tokens to authenticated `user_id` records and remove/invalidate them on logout to stop cross-user notification leakage on shared devices.

## 3. UI Toast & Delivery Hygiene
- Centralize toast notifications (`Sonner` for Radix/shadcn, `Notistack` for MUI, `React Hot Toast` for custom React) with `aria-live="polite"` (or `assertive` only for critical errors) and non-blocking dismissal.
- Check licenses before self-hosting hubs (`Mercure` is `AGPL`; `Novu`, `Gotify`, `GoRush`, `Dittofeed`, `Laudspeaker`, `web-push` are `MIT`; `ntfy` is `Apache-2.0`).

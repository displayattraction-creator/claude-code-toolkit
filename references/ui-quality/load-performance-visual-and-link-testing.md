# Performance, Load Testing, Media Processing & Link Auditing

Actionable engineering standards across Core Web Vitals CI budgets, self-hosted media resizing, authorized load generation, visual regression, web crawling, and observability pipelines.

## 1. Web Speed, Core Web Vitals & Visual Regression Budgets
- **Enforce Automated CI Budgets:** Pair real-user telemetry (`GoogleChrome/web-vitals` measuring `LCP`, `INP`, `CLS`, `TTFB`, `FCP`) with headless CI gates (`GoogleChrome/lighthouse-ci`, `sitespeed.io`) so performance and accessibility regressions fail PRs before release.
- **License Caution for Self-Hosted Testing:** Verify vendor/license scope before deploying shared runners (`catchpoint/WebPageTest` uses **PolyForm Shield 1.0.0** non-compete terms; `Responsively App` uses **AGPL-3.0**).
- **Deterministic Visual Snapshots:** Use `argos-ci/argos` or `americanexpress/jest-image-snapshot` with disabled CSS animations, mocked clocks/seed fixtures, and `Desktop (1280x800)` + `Tablet (768x1024)` + `Mobile (390x844)` viewports to prevent flaky screenshot diffs.

## 2. Media Processing & Image Proxy Hardening (`sharp`, `imgproxy`, `libheif`, `Squoosh`)
- **Signed URLs & SSRF Protection:** Never run an unauthenticated remote `imgproxy` fetcher; require HMAC-signed URLs, disable private/link-local RFC 1918 & `169.254.169.254` target IPs, and restrict allowed source hosts.
- **Pixel-Flood & Decompression Bomb Caps:** Enforce strict input pixel count limits (`limitInputPixels` in `lovell/sharp`, max resolution/timeout caps in `imgproxy` & `libheif`) so crafted tiny HEIF/PNG files cannot OOM worker processes. Prefer browser-local `Squoosh` workflows when uploads do not need server processing.

## 3. Authorized Load Testing & Network Throttling Rules
- **Explicit Written Target Authorization:** Tools like `grafana/k6`, `locustio/locust`, `apache/jmeter`, `artilleryio/artillery` (`MPL-2.0` core / `BSL-1.1` Azure modules), `gatling/gatling`, `fortio/fortio`, and `tsenart/vegeta` generate high RPS traffic. Run them **only** against local, disposable staging, or explicitly scheduled load-test environments with rate ceilings and kill switches — never against unapproved production/third-party endpoints.
- **Offline API Regression Hygiene:** Use `usebruno/bruno` (`.bru` files under Git) and `postmanlabs/newman` with environment variables injected at runtime — never commit live bearer tokens or production API keys inside Postman/Bruno collections.

## 4. Crawlers, AI Browser Agents & Link Integrity (`Scrapy`, `Colly`, `Crawl4AI`, `Browser-Use`, `lychee`)
- **Crawler Etiquette & SSRF Isolation:** Enforce `ROBOTSTXT_OBEY`, domain allowlists, per-domain request delays, and private-IP egress blocks inside `Scrapy`, `Colly`, and `Crawl4AI` so user-supplied crawl targets cannot pivot internally.
- **Indirect Prompt-Injection Boundary:** Treat DOM text extracted by `Crawl4AI` or `browser-use/browser-use` as untrusted data — never execute shell commands, payment flows, or credential submissions triggered by instructions embedded in external web pages.
- **Documentation & Link Hygiene:** Run `lycheeverse/lychee` in CI against Markdown/HTML outputs with retry backoff and private-host exclusions, alongside local link verification (`scripts/check_markdown_links.py`).

## 5. Production Telemetry & PII Scrubbing (`OpenTelemetry Collector`, `Sentry Relay`, `ClickHouse`)
- Configure `OpenTelemetry Collector` processors and `Sentry Relay` scrubbing rules to drop `Authorization`, `Cookie`, session identifiers, email addresses, and raw request payloads at ingestion edge before writing traces or logs into `ClickHouse` or `Grafana` backends.

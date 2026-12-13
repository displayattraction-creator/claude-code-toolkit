# 11 — File Upload Security

Load this domain when the detected stack accepts, stores, processes, or serves user-uploaded files (images, documents, archives).

## Implemented Categories
- [File Upload Validation & Storage](file-upload-validation.md) — Load when handling `multipart/form-data` uploads, presigned URLs, or serving user-uploaded content.
- [Archive & Media Processing](archive-and-media-processing.md) — Load when extracting `.zip`/`.tar` archives or processing images/media.
- [Presigned URL Security](presigned-url-security.md) — Load when generating S3/GCS/R2 presigned upload or download URLs.
- [Media Content Moderation & Upload WAF Controls](media-content-moderation.md) — Load when implementing pre-publish image/video moderation (`ALLOW`/`REVIEW`/`BLOCK`), quarantine buckets, `ffmpeg` frame sampling, or OWASP CRS upload WAF rules.

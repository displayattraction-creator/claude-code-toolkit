# Media Content Moderation & Upload WAF Controls

## Standards Mapping
- **OWASP Top 10:** A04:2021 Insecure Design / A05:2021 Security Misconfiguration
- **OWASP ASVS:** V12 Files and Resources
- **CWE:** CWE-434 (Unrestricted Upload of File with Dangerous Type), CWE-770 (Allocation of Resources Without Limits)

---

## 1. Attack Techniques and Vulnerability Classes
- **Bypassing Pre-Publish Moderation:** Publishing user-uploaded images or videos directly to public CDN URLs before async safety classification completes.
- **Parser/Codec Resource Exhaustion & Polyglots:** Uploading malformed videos, decompression bombs, or disguised executables to `ffmpeg`/image decoders.
- **Bias & Threshold Evasion:** Single-model detectors suffering false positives/negatives or missing video frames between sparse sampling intervals.

## 2. How Vulnerabilities Occur
- Presigned upload buckets serve objects immediately on public paths instead of routing uploads through a private quarantine prefix first.
- Moderation runs in-request (causing timeouts) or sends private user media to unapproved external APIs without user disclosure/consent.

## 3. Realistic Attacker Scenarios
A user uploads a video directly via a presigned S3 URL to the public media prefix and shares the URL immediately before an async moderation worker finishes scanning sampled frames.

## 4. Affected Technologies and Components
- Self-hosted ONNX detectors (`NudeNet` + `Falconsai` two-model stack like `Nudity Detector`), `ffmpeg` frame samplers (`NudeNet Video Moderation`), object storage (S3/R2/Backblaze B2), and upload WAFs (`OWASP Core Rule Set`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Use **strictly benign synthetic media** (e.g., `ffmpeg` `testsrc` solid-color/geometric clips or licensed non-NSFW studio samples)—never bundle, download, or generate unsafe/NSFW test fixtures.
- Verify quarantine buckets block public reads until a moderation verdict transitions to `ALLOW`.

## 6. Expected Secure Behavior
- **Quarantine-before-Publish:** Upload into a private quarantine prefix -> decode/re-encode inside a resource-bounded sandbox -> classify -> promote only `ALLOW` items to public/CDN paths.
- **Three-State Verdict (`ALLOW` / `REVIEW` / `BLOCK`):** Combine whole-image/frame signals with human-in-the-loop review queues for borderline `REVIEW` items; apply bias-compensation and cross-class conflict rules when stacking detectors.
- **Upload WAF Layer:** Enforce multipart size, extension, and magic-byte rules (`OWASP CRS` `Apache-2.0`) at the edge.

## 7. Reliable Detection Methods
- Trace upload handlers and S3/B2/R2 bucket policies to confirm unmoderated uploads cannot be read publicly before `status == "ALLOW"`.

## 8. Finding Verification
- Confirming an unmoderated upload is immediately readable via public/CDN URL before moderation completes is verified evidence (`FAIL`).

## 9. Framework-Specific Remediation
- Separate `uploads/quarantine/` (private) from `media/public/`; trigger async `ffmpeg` keyframe/FPS sampling + local ONNX classification (`onnxruntime`) inside isolated workers; move verified assets only on `ALLOW`.

## 10. Regression Tests
Test with benign synthetic clips/images that quarantined objects return `403`/`404` publicly until worker verdict `ALLOW` promotes them, and oversized/disguised files are rejected.

## 11. Post-Fix Verification
Re-run the upload state-machine tests and confirm quarantined URLs remain inaccessible before promotion.

## 12. False-Positive Possibilities
- Non-explicit medical, artistic, or benign body-part detections (`FACE`, `FEET`, `BELLY`)—route ambiguous scores to `REVIEW` queues rather than auto-deleting user data.

## 13. Limitations and Untested Scenarios
- Classifier accuracy, bias drift, and adversarial image perturbations cannot be evaluated statically (`NOT TESTED` offline).

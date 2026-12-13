# Programmatic Video, Neural TTS & Generative Media Workflows

Safe selection, licensing, and security guardrails for programmatic video rendering, neural speech synthesis, diffusion pipelines, and talking-avatar models.

## 1. Programmatic Video & Animation (Prefer OSI-Permissive Tools First)
- **OSI-Permissive Defaults (`MIT`):** `Motion Canvas` (TypeScript canvas + live preview), `Manim Community` / `3b1b/manim` (Python mathematical/technical animations), and `MoviePy` (FFmpeg editing/compositing).
- **Commercial License Check (`Remotion`):** `remotion-dev/remotion` uses the **Remotion License** (free for individuals and small teams up to 3 people; larger organizations require a commercial license).
- **Rendering Verification:** Never claim an MP4 or animation rendered unless the output file was actually generated, exists on disk, and opens cleanly; mark unexecuted renders as `UNAVAILABLE` / `NOT TESTED`.

## 2. Neural Text-to-Speech (TTS) & Voice Safety
- **Fast Local / Permissive TTS:** `Piper` (`MIT`, ONNX/VITS), `Kokoro` (`Apache-2.0`), `Qwen3-TTS` (`Apache-2.0`), `Parler-TTS` (`Apache-2.0`), `Bark` (`MIT`), and `TTS Lab` (`MIT`).
- **Weight vs. Code License Trap (`Coqui TTS`):** Code is `MPL-2.0`, while XTTS/pretrained weights may carry non-commercial `CPML` terms—verify model cards before commercial deployment.
- **Voice-Cloning Consent Gate (`F5-TTS`, `Coqui TTS`):** Never synthesize or clone a real person's voice without explicit, documented permission from the speaker; block impersonation or fraud use cases.

## 3. Diffusion Image, Video & Talking-Avatar Security
- **Prefer `.safetensors` over `pickle` Checkpoints:** Load diffusion/video weights (`Diffusers` `Apache-2.0`, `FLUX.1`/`FLUX.2`, `Wan2.1`/`Wan2.2`, `LTX-Video`/`LTX-2`) via `.safetensors` rather than raw `.ckpt`/`.pt` pickle files to prevent arbitrary code execution on load (see [Insecure Deserialization](../01-backend-security/insecure-deserialization.md)).
- **Audit Node/Extension Plugins:** `ComfyUI` (`GPL`) custom nodes and `Stable Diffusion WebUI` (`AGPL`) extensions run arbitrary local Python code—inspect source and pin commits before installing.
- **Verify Separate Weight & Community Licenses:** `FLUX.1`/`FLUX.2`/`LTX-2` pair `Apache-2.0` code with separate model weight terms, and `HunyuanVideo` uses the non-OSI `Tencent Hunyuan Community License`.
- **Talking-Avatar & Lip-Sync Consent (`EchoMimic` `Apache-2.0`, `MuseTalk` `MIT`, `SadTalker` `Apache-2.0`):** Require explicit likeness consent, avoid non-consensual synthetic media, and preserve synthetic-media provenance/disclosure markers.

Query all 27 cataloged media repositories offline via:
```bash
python scripts/engineering_tooling_catalog.py --pillar programmatic_video_and_animation
python scripts/engineering_tooling_catalog.py --pillar neural_tts_and_voice
python scripts/engineering_tooling_catalog.py --pillar generative_image_and_video
```

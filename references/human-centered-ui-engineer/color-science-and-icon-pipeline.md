# Color Science, Contrast Systems & Icon Asset Pipeline

Engineering guide for generating accessible, contrast-verified color palettes and lightweight SVG/PWA icon pipelines without proprietary lock-in.

## 1. Contrast-First Color Architecture
Instead of picking arbitrary hex codes and checking WCAG contrast afterward:
- **Adaptive Contrast Generation (`Leonardo`, `Apache-2.0`):** Specify target WCAG contrast ratios (`4.5:1` body text, `3:1` large text/UI components) against light/dark backgrounds and generate interpolated scales that adapt cleanly across themes.
- **Perceptual Color Spaces (`Color.js`, `MIT`; `Material Color Utilities`, `Apache-2.0`; `Chroma.js`, `BSD`):** Work in OKLCH or HCT perceptual space rather than raw HSL so equal lightness changes look visually uniform across hues.
- **Ready-Made Accessible Token Scales:** `Radix Colors` (`MIT`, 12-step semantic light/dark pairing), `Open Color` (`MIT`), `Open Props` (`MIT`, CSS custom properties), `Tailwind CSS` (`MIT`), `DaisyUI` (`MIT`), `Primer CSS` (`MIT`), `Spectrum CSS` (`Apache-2.0`), `Ant Design` (`MIT`).
- **Verified Link Hygiene:** Some community gallery URLs (`Tints.dev`, `Huemint`, `Happy Hues` repo links or `Coolors`/`Color Hunt` org links) are unavailable or org-only on GitHub—verify live official sites before referencing them.

## 2. Lightweight SVG & PWA Icon Pipeline
- **Preferred Permissive SVG Icon Libraries:**
  - `Lucide` (`ISC`), `Tabler Icons` (`MIT`), `Phosphor Icons` (`MIT`), `Iconify` (`MIT`, 275k+ icons via unified JSON/SVG).
  - Always tree-shake imports (import individual icon components rather than entire icon bundles) and set `aria-hidden="true"` on decorative icons or an explicit label on icon-only controls.
- **App Icon, Favicon & Font Generation:**
  - Use permissive utilities (`Faviforge` `MIT`, `Fantasticon` `MIT`, `Icon Gen AI` `MIT`) for generating multi-size favicons/SVG-to-font builds.
  - Check licenses before adopting icon generators (`NeedIcons` is `AGPL`, `Icon Toolkit` is `GPL`, and `PWA Icons` / `PWA Manifest` lack a root license file).
- **Discover Offline:** Query `python scripts/engineering_tooling_catalog.py --pillar color_design --osi-permissive-only` or `--pillar icons`.

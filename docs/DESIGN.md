# Domain Radar site: design brief

**Positioning.** The free, private Android app that keeps you from losing a domain to a missed renewal. Product page, not a company page.
**Audience.** Founders, freelancers and small-team admins who own a handful of domains and have been burned (or fear being burned) by an expiry.
**Tone.** Plain, precise, honest about limits (FAQ states that registry data can be wrong). No hype, no fake numbers, no reviews.

## Direction and reasoning
Stitch project: https://stitch.google.com/projects/745792965349226330 (id 745792965349226330; desktop screen 6d457976bc144712b5c81892e65766b1, mobile 531c3c984d954e6494221cf03f158358).
Variants compared: Grid & Indigo (a654f860b6e1465eaa19d82c4a147321), Centered Hero (e33e4d05474c4a9785a19945b97a94c8), Layered Split (ecbf91544a3948f29812c2bc797b0725).
Chosen: the baseline split hero (copy left, phone right, radar rings behind) on the app's own dark neon-cyan brand. It shows the product on first screen and matches the app icon and store listing; the centered hero is generic, the layered one fights the screenshot for attention. A light theme follows `prefers-color-scheme`, with a darker blue accent because neon cyan fails contrast on light.

## Tokens (style.css `:root`)
- Dark: bg `#04050b`, surface `#0a0d1c`, line `#232a4a`, text `#f4f6ff`, muted `#a3a9c7`, accent cyan `#3df2ff`, violet `#8b5cff` (glow only).
- Light: bg `#f6f7fb`, surface `#fff`, text `#0e1226`, muted `#51587a`, accent `#0b5fd6`.
- Type: Inter variable (Latin + Cyrillic, unicode-range split), JetBrains Mono 500 for eyebrows/chips. h1 `clamp(2.4rem, 1.3rem+4.8vw, 4.5rem)`, h2 `clamp(1.75rem..2.75rem)`, body 17px/1.65.
- Spacing: section padding `clamp(4rem, 8vw, 7rem)`, container 74rem, gutter `clamp(1.25rem, 4vw, 2.5rem)`, radius 12px.
## Components
Header with Play CTA, hero with CSS/SVG radar (sweep animation only under `prefers-reduced-motion: no-preference`), hairline feature grid, numbered steps, scroll-snap screenshot strip (focusable region on mobile, 3-up grid on desktop), privacy facts, `<details>` FAQ (no JS), final CTA, footer with Google trademark notice. Buttons min 44px high. Skip link and visible focus ring on every page.
## Images
Real app screenshots only (from the store raw screenshots), exported to WebP + JPEG fallback at 560px wide (25-55 KB each) in `img/`; sources in `assets-src/`. JPEG is used instead of PNG for the fallback to stay under the size budget; no AVIF encoder was available. No Gemini imagery: the radar art is inline SVG. No Play badge asset exists, so the CTA is a text button.
## Generation
`python3 tools/build.py` generates EN and RU from one template, so the two stay in sync.

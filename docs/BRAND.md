# Domain Radar: brand book

Version 3.1, 14 December 2026 (new mark, section 5); 3.0 of 13 December 2026. Replaces the "Cross-section" (v2, graphite and phosphor) and the neon v1 (cyan,
violet, magenta gradients). This file is the source of truth; the public page `/brand/` and the app theme
(`app/src/main/java/com/blinkov/whois/ui/theme/Theme.kt` in the app repository) are built from it. If they
disagree, this file wins and the other one is fixed in the same change.

How it was made: brand-guideline practice says a brand book should start from purpose and values, explain why
each rule exists, show the rules on real screens with do and don't examples, list colours with exact values and
measured contrast, and live online as a reference people actually use, not a PDF in a drawer
([Frontify](https://frontify.com/en/guide/brand-guidelines), [Shopify](https://www.shopify.com/blog/brand-guidelines),
[DesignRush](https://www.designrush.com/trends/brand-book)). For the Android app the colour roles follow Material 3:
one muted brand colour, neutrals for most of the surface, and the brand colour not painted on every component
([Material 3 theming codelab](https://developer.android.com/codelabs/m3-design-theming),
[Android colour guide](https://developer.android.com/design/ui/mobile/guides/styles/color)).

---

## 1. Purpose

Domain Radar keeps people from losing a domain to a renewal they forgot. It reads public registry records, counts
the days, and reminds the owner in time. It is a small, quiet tool by Blinkov ("Small tools. No noise.").

**Values.** Calm, not alarm. Exact, not approximate. Private by default. Honest about limits.

**Personality.** A careful neighbour who keeps an eye on your garden while you are away. Not a security
console, not a crypto dashboard, not a game.

## 2. Why lilac

The previous looks were dark, neon and glassy. They read as "hacker tool" or "AI product" and looked like dozens
of other apps. Domain Radar is about something calm: dates, gardens of domains you tend, renewals that come
round every year like lilac in spring.

- **Lilac (`#C9B8E8`)** is the brand field: soft, light, rare among utilities, easy to recognise in a row of icons.
- **Leaf (`#2F6B3A`)** is the only accent: the green of lilac leaves, and the colour of "all is well, still time".
  It marks the main action and the healthy state. It is the only green in the brand.
- **Paper and ink** carry everything else, so screens stay readable and lilac stays special.

Risk we accept: purple is often linked with AI products. We counter it with a flat, muted lilac, no gradients, no
glow, and dark text on it.

## 3. Colour

### 3.1 Palette

| Token | Hex | Role |
|---|---|---|
| Paper | `#FAFAF8` | light background |
| Card | `#FFFFFF` | light cards and sheets |
| Mist | `#EFEAF8` | lilac-tinted containers, selected rows, chips |
| Lilac | `#C9B8E8` | brand field: icon, hero bands, highlights; always with ink text |
| Plum | `#5B3E96` | lilac as text or line on light (links, small brand marks) |
| Ink | `#1E1B2A` | main text, filled buttons on lilac |
| Ink 2 | `#4A4558` | secondary text |
| Ink 3 | `#6B6580` | captions, placeholders |
| Line | Ink at 12 % | hairlines and borders |
| Leaf | `#2F6B3A` | the accent: primary button, "OK" status, focus |
| Leaf deep | `#24502D` | leaf on lilac |
| Amber | `#8A5A00` | "renew soon" status (light) |
| Red | `#B3261E` | "expired" and errors (light) |

Night theme (system dark mode):

| Token | Hex | Role |
|---|---|---|
| Night | `#1D1A2B` | dark background (lilac-black, never pure black) |
| Night surface | `#29253A` | cards |
| Night surface 2 | `#332E47` | raised cards, fields |
| Night text | `#ECE8F4` | main text |
| Night text 2 | `#B7B0CA` | secondary text |
| Night text 3 | `#8F88A6` | captions |
| Lilac | `#C9B8E8` | same lilac; on night it is also the link colour |
| Night leaf | `#8FCB98` | accent and "OK" on night |
| Night amber | `#F2C46B` | "renew soon" |
| Night red | `#FF8A80` | "expired", errors |

### 3.2 Proportions

Paper 65 % · Lilac 20 % · Ink 12 % · Leaf 3 %. Lilac is a field, not a decoration on every element. Leaf appears
once or twice per screen: the main button and the status of healthy domains.

### 3.3 Contrast (WCAG 2.2, measured by script)

| Pair | Ratio | Use |
|---|---|---|
| Ink on Paper | 16.1 : 1 | body text |
| Ink 2 on Paper | 8.8 : 1 | secondary text |
| Ink 3 on Paper | 5.3 : 1 | captions |
| Ink on Lilac | 9.2 : 1 | text on the brand field |
| Ink 2 on Lilac | 5.0 : 1 | secondary text on lilac |
| Plum on Paper | 7.8 : 1 | links |
| Paper on Leaf | 6.1 : 1 | primary button label |
| Leaf on Paper | 6.1 : 1 | "OK" status text |
| Leaf deep on Lilac | 5.1 : 1 | accent on lilac |
| Amber on Paper | 5.7 : 1 | "soon" |
| Red on Paper | 6.3 : 1 | "expired" |
| Night text on Night | 14.1 : 1 | body text, dark |
| Night text 2 on Night | 8.2 : 1 | secondary, dark |
| Night text 3 on Night | 5.1 : 1 | captions, dark |
| Lilac on Night | 9.3 : 1 | links, brand marks, dark |
| Night on Night leaf | 9.0 : 1 | primary button, dark |
| Night amber / red on Night | 10.4 / 7.5 : 1 | statuses, dark |

Never: white or paper text on lilac (1.75 : 1). Never: lilac text on paper (too faint, use plum).

### 3.4 Status colours

Status is never shown by colour alone: every status chip has a word and a number ("93 days left", "Expired").

| State | Light | Night | When |
|---|---|---|---|
| OK | Leaf | Night leaf | more than 30 days left |
| Soon | Amber | Night amber | 30 days or fewer |
| Expired | Red | Night red | date passed |
| Unknown | Ink 3 | Night text 3 | registry gave no date |

## 4. Typography

- **Geist** for all interface and site text. Neutral, modern, wide Cyrillic support, open licence (OFL).
- **Geist Mono** for identifiers only: domain names, dates, DNS records, day counts in tables. A domain name is
  data, so it is always mono, never in quotes.
- Sentence case everywhere: titles, buttons, headings, field labels and the small section labels above
  headings (Geist 500, 14 px, Ink 3). No all-caps labels with wide tracking: they read as a terminal, not a garden.
- Numbers that change (day counts) use tabular figures.

| Style | Size / line | Weight |
|---|---|---|
| Display (day count) | 56 / 56 | 600, tabular |
| Headline | 28 / 34 | 600 |
| Title | 20 / 26 | 600 |
| Body | 16 / 24 | 400 |
| Body small | 14 / 20 | 400 |
| Label | 14 / 20 | 500 |
| Mono (domains) | 16 / 22 | 500 |

## 5. Logo and icon

The mark is a **countdown ring with a leaf signal** on a lilac field. The ring is three quarters closed: time
that has passed. In the open quarter sits one green dot: the signal that comes before the date, while there is
still time. It says "we count the days for you, and we tell you early". Version 3.1 (14 December 2026) replaced
the v3.0 radar ring with a sweep wedge, which read as a pie chart and lost its green dot below 32 px.

- Geometry on a 108 grid, centre (54, 54): ink arc of radius 26, stroke 8, round caps, from 12 o'clock clockwise
  to 9 o'clock; ink centre dot of radius 6.5; leaf dot of radius 7.5 on the ring's path at 45 degrees in the open
  quarter (35.6, 35.6). Nothing else: no wedge, no inner ring, no halo. Everything fits the 66 dp adaptive-icon
  safe zone.
- App icon: lilac square (`#C9B8E8`) behind the mark; the launcher shape is up to the device. Themed (monochrome)
  icon: the same three shapes in one colour. Files: `brand/app-icon-domain-radar.svg` and
  `app/src/main/res/drawable/ic_launcher_*.xml` in the app repository; `img/icon.svg` (rounded square, radius 24
  on the 108 grid) and `img/icon-192.png` on the site.
- The mark reads from 16 px (favicon) up; below 24 px keep it on its lilac square, never as a bare outline.
- Wordmark: "Domain Radar" in Geist 600, ink, with the mark on its left at cap height × 1.6. Minimum clear space:
  the radius of the ring on every side. Minimum size: 24 px for the mark, 96 px wide for the lockup.
- On night: the same lilac square; the lockup text turns Night text.
- Don't: recolour the mark, add gradients, glow or shadow, put it on a busy photo, stretch it, rotate it, close
  the ring or move the green dot out of the open quarter.

## 6. Shape, space, elevation

- Corner radius: 8 (chips, fields), 16 (cards), 28 (sheets, phone frames). Buttons are full pill.
- Spacing scale: 4, 8, 12, 16, 24, 32, 48, 64.
- Flat by default: cards are separated by a hairline or by Mist, not by shadows. No glass, no blur, no glow.
- Touch targets at least 48 dp (app), 44 px (site).

## 7. Imagery and illustration

- Real app screenshots only, in a simple phone frame, on Paper or on a Lilac band.
- Illustrations are line drawings in Ink with Lilac fills and one Leaf detail, same stroke width as the icon.
  Subjects: rings, a calendar page, a garden fence, a sprig of lilac. No people, no robots, no circuits.
- Don't: neon, gradients, starfields, glassmorphism, stock "cyber" imagery, 3D blobs.

## 8. Voice and tone

Calm, precise, a little dry. A technical friend, not a salesperson.

1. Say what happens, then what to do.
2. Numbers over adjectives: "93 days left", not "plenty of time".
3. No exclamation marks, no hype words (revolutionary, powerful, ultimate, smart AI), no emojis in UI or store text.
4. Errors are specific, blame nothing, offer a next step.
5. Only claim what the app does today; say where the data comes from and that it can be wrong.
6. English: US spelling, sentence case. Russian: literary Russian, «ёлочки», no anglicised slang.

| Do | Don't |
|---|---|
| example.com expires 03/14/2027 (93 days). | Your domain is about to expire!!! |
| Couldn't reach the registry. Check your connection and try again. | Oops! Something went wrong. |
| Free. No account, no ads, no tracking. | The ultimate domain solution. |
| Remind me 30 days before | Never miss a thing with smart AI alerts |

## 9. Applications

- **App:** light theme by default (Paper), night theme follows the system. The tracker opens with a Lilac header
  band holding the title and summary (domains, nearest expiry). Domain rows are white cards with a hairline,
  domain in mono, status chip on the right, a thin progress line in the status colour. Primary button: Leaf pill.
  Dynamic colour (Material You) stays off so the brand holds on every device.
- **Site:** Paper page, a Lilac hero band with the phone screenshot, sections on Paper with hairlines, Leaf for the
  single main button "Get it on Google Play", Plum links. Night via `prefers-color-scheme`.
- **Store:** icon on lilac; feature graphic = Lilac field, wordmark left, phone right; screenshots on Paper with a
  short sentence-case caption in Ink above the phone.

## 10. Accessibility

WCAG 2.2 AA at least for all text (see 3.3). Status never by colour alone. Motion only under
`prefers-reduced-motion: no-preference` (site) and respects the system animation scale (app). Every interactive
element has a visible focus ring in Leaf (light) or Night leaf (dark), 2 px, offset 2 px.

## 11. Ownership and changes

Owner: Roman Blinkov. Change this file first, then the app theme, the site `style.css` and the store graphics in
the same round. Version history: v1 neon (2026-11), v2 Cross-section graphite/phosphor (2026-12-11), v3 Lilac
(2026-12-13).

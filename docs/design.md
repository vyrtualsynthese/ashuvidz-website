# Design rules for ashuvidz.com

This page is the current design contract for the static site. The history and the original
choices live in `docs/superpowers/specs/2026-11-18-ashuvidz-homepage-design.md`; that dated
record stays as written, and corrections are added to it as amendments.

The site is hand-written HTML and one stylesheet, `assets/site.css`, with no build step. The
stylesheet began with the `site-design` baseline tokens, so the colour names and values below
come from that baseline and must not drift from it.

## Colour and contrast

| Token | Value | Role | Contrast |
|---|---|---|---|
| `--void` | `#0a0f1e` | page ground | — |
| `--night` | `#141b2e` | card and panel surface | — |
| `--paper` | `#f4efe6` | body text | 16.67:1 on void, 14.96:1 on night |
| `--muted` | `#a3abbc` | secondary text and notes | 8.28:1 on void, 7.43:1 on night |
| `--accent` | `#f2545b` | marks, primary buttons, small mono labels | 5.63:1 on void, 5.05:1 on night |
| `--coral` | `var(--accent)` | readable alias used in rules | same as accent |
| `--hairline-subtle` | `rgba(244, 239, 230, 0.1)` | card and footer borders | decorative |
| `--hairline` | `rgba(244, 239, 230, 0.16)` | section and command borders | decorative |
| `--hairline-strong` | `rgba(244, 239, 230, 0.3)` | button borders | decorative |

All text colours clear the WCAG AA normal-text bar of 4.5:1. `--accent` is allowed for small
mono labels (section titles, step numbers) because it clears 4.5:1 on both surfaces, not only
the large-text bar. Body text uses `--paper` or `--muted`. The brand table's `ink` (`#05070F`)
is not used on the site and has no CSS token: the hero veil is drawn with semi-transparent void
gradients instead.

Borders use the three hairline tokens, never a raw `rgba()` value. The hero veil and its
gradients are the one place allowed to write void with alpha, because they are image overlays.

## Typography

- Display titles: **Anton**, self-hosted as WOFF2. Mono labels: **IBM Plex Mono**, also
  self-hosted as WOFF2. Prose uses the system font stack and downloads nothing.
- Mono labels have a 14 px floor (`--size-label: 0.875rem`); nothing in the chrome drops below
  that size.
- Body text is `clamp(1rem, 0.75rem + 0.3125vw, 1.25rem)`, from 16 px to 20 px, with rem bounds
  so the reader's own browser font size still wins. Body line-height is 1.65.
- Prose paragraphs and list copy cap at **62ch**; the hero lede caps at **34ch**. Headings use
  `text-wrap: balance`, paragraphs `text-wrap: pretty`, and `font-size-adjust: from-font` keeps
  the fallback face from shrinking the layout while a web font loads.
- Long commands wrap with `overflow-wrap: anywhere` so they never widen a phone page.

## Layout and breakpoints

The content column is capped at `--max: 1120px`. The gutter is
`clamp(1.25rem, 4vw, 2.75rem)`, narrowing to 1 rem at 480 px and below and 0.75 rem at 380 px
and below.

The stylesheet uses these breakpoints; there are no others:

| Width | What changes |
|---|---|
| max 900 px | hero copy takes the full width; the veil turns vertical |
| max 600 px | header wraps above inner-page content; hero top spacing switches to `max(22svh, 11rem)` |
| max 480 px | gutter 1 rem; phone measure and tighter step cards, two-column facts grid, tighter service padding |
| max 380 px | gutter 0.75 rem; navigation wraps to a 2×2 grid |
| min 980 px | guide gets the sticky two-column table of contents |
| min 1100 px | numbered steps move to the rail layout with the step number in the left margin |

## Motion and interaction

- Smooth scrolling, the hero entrance animation and the button lift/press are decoration. They
  are declared only inside `@media (prefers-reduced-motion: no-preference)`.
- The button lift is additionally limited to `@media (hover: hover)`, so a touch screen never
  sticks in a hover state.
- Colour transitions stay on at every motion setting.
- Keyboard focus is always visible: a 3 px `--accent` outline through `:focus-visible`.
- Every page with a `<main>` starts with a skip link whose `href` targets that main's id
  (`#contenu` in French, `#content` in English).
- On `@media (pointer: coarse)`, navigation, footer, card title, table-of-contents, back-to-top
  and button links keep a 44 px minimum block size for a fingertip.

## Assets and external requests

The site makes **no request to another host** when a page loads: no font CDN, no icon font, no
analytics, no third-party image or script. Everything is under the repository root.

- Fonts are WOFF2 under `assets/fonts/` with their SIL Open Font License files beside them.
- The hero plate is a 1920×1080 WebP and the logo a 400×400 WebP. Opaque photos and gradients use
  WebP; the 1200×630 social preview is JPEG because some link previewers reject WebP; the
  favicon is ICO and the touch icon PNG where the platform expects those formats. No unused
  source files are committed.
- Every `<img>` carries `alt`, numeric `width` and numeric `height`, so a late image never
  shifts the layout. Decorative images use `alt=""`.
- External links open with `target="_blank" rel="noopener noreferrer"` and carry the hidden
  new-window cue in the page's language. Affiliate links also carry `sponsored`.
- `scripts/check_site.py` enforces the asset-host rule (`EXTERNAL-ASSET`), the image-attribute
  rule (`IMG-ATTRS`) and the `rel` and cue rules.

## French-only pages

`/minecraft/`, `/minecraft/premiers-pas/` and `/minecraft/guide/` are French-only by design:
`lang="fr"`, a canonical URL, no `hreflang` alternates and no English twin. The language switch
on them shows only the current language. An English page linking to one of them must add
`lang="fr"` and a visible `(FR)` cue in the link text; the checker enforces both.

The sitemap lists the **nine** public URLs; the repository holds **ten** HTML files because
`404.html` is a bilingual, `noindex` not-found page kept out of the sitemap.

The Minecraft guide is the single home for the server rules. The Minecraft hub carries a short
summary and the first-steps page carries the commands; both link to the guide's rule, world and
death anchors instead of restating them, so a rule changes in one place and one date.

## Chrome

- One header and one footer shape per language, checked by `CHROME`. The header has the brand,
  the navigation (one link with `aria-current="page"`) and the language switch.
- The footer carries the contact email and the copyright. On the three Minecraft pages it also
  carries the Minecraft navigation. The guide's footer repeats the « Mis à jour le … » stamp;
  that stamp is the only allowed per-page difference.
- The three Minecraft pages carry the same « Mis à jour le … » date. Change it on all three
  whenever a server rule or command changes; the checker refuses a mismatch
  (`MINECRAFT-STAMP`).

## Weight budget

The weight budget is **200 KiB** for a page's initial load, counted as the encoded file sizes in
the repository of the page's own HTML, the shared `assets/site.css`, both preloaded WOFF2 fonts
and every image the page loads. The heaviest page is the home page at about 191 KiB
(HTML 6 KiB, CSS 21 KiB, Anton 56 KiB, Plex Mono 38 KiB, hero plate 47 KiB, logo 22 KiB). A
change that pushes a page past 200 KiB needs a lighter asset, not a raised budget.

## Browser check

The source alone never closes a front-end change. After editing HTML or CSS, load every page in
a real browser at **1280 px**, **390 px** and **320 px** wide, take screenshots, read them, and
run the accessibility and console checks:

- no horizontal overflow at any of the three widths;
- no console error and no failed request;
- axe reports zero violations;
- keyboard focus, skip link, reduced-motion and touch-target states behave as above.

Lighthouse performance 95 and accessibility 100 remain manual targets, not merge gates; the
merge gates are `python3 scripts/check_site.py` and `python3 -m unittest discover -s tests`. The
full browser pass procedure is the `web-design-reviewer` skill.

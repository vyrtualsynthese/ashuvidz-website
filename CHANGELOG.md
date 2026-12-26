# Changelog

All notable changes to this repository are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Design and content review (2026-12-26): the Minecraft rules agree across the hub, first-steps
  page and guide on lobby and farm PvP and construction, one Microsoft account per player, the
  abandoned-plot claim exception, the access whitelist versus the chat link whitelist, the
  absence of economy/taxes/war mechanics, optional-only mods, `/town set mayor`, the Amis and
  VIP lobby routes, moderation and appeals, death rules and the town-growth thresholds up to 28
  inhabitants; the hub summary and first-steps paragraphs link to the guide as the single home
  for the full rules, and all three pages share a 26 December 2026 stamp.
- `assets/site.css` borders use `--hairline-subtle`, `--hairline` and `--hairline-strong` tokens,
  and `@media (pointer: coarse)` gives small chrome links and buttons a 44 px target.
- `scripts/check_site.py` adds `EXTERNAL-ASSET`, `IMG-ATTRS`, `SKIP-LINK`, `MOTION` and
  `MINECRAFT-STAMP`; each has a negative fixture and a test.
- The README documents the rules list, adding a checker rule, asset-format scope, external-link
  `noopener noreferrer`, and the browser check.
- The Premiers pas page uses the guide's sticky step directory on desktop, with each numbered
  step card laid out as a left rail (number and title) and a measured explanation column; the
  Minecraft address figure gets the wider column so the host name stays on one line.
- Audit pass (2026-12-23): the home page gains a three-card « Par où commencer » / “Where to start”
  strip below the hero that links Moi, Partenaires and Minecraft (the English card keeping the
  `(FR)` cue). Numbered Minecraft steps are bordered cards with their number in the left margin,
  the guide's directory is a sticky sidebar from 980 px wide, and list descriptions share the
  62-character measure.
- The phone gutter drops to 1 rem at 480 px and narrower, so 320 px and 390 px keep a readable
  measure. `assets/site.css` now uses the site-design baseline's values and names for the five
  colours (`--void`, `--paper`, `--accent`/`--coral`, `--muted`, `--hairline`); the primary button
  hover is `--paper`.
- `scripts/check_site.py` checks the shared chrome: header and footer must match across each
  language's pages (the « Mis à jour le … » footer stamp excepted), each page marks exactly its
  own nav link with `aria-current="page"`, and the language switch targets the twin.
- Mobile and accessibility refinements across the site: the header keeps its four links on one row
  at 320 px, mono labels have a 14 px floor, standalone links meet the 24 px touch target and
  inline prose links keep their padding without breaking paragraphs.
- The partner audience figures use a two-column grid on phones.
- External links that open a new tab announce « nouvelle fenêtre » / “new window” to assistive
  technology, and French-only Minecraft links on English pages carry `lang="fr"` and a `(FR)` cue.
- The English home hero offers the same Minecraft destinations as the French home, with a `(FR)`
  cue on the French-only pages.
- The Minecraft guide and first-steps pages add return-to-top links and move keyboard focus to the
  targeted headings; command examples are block-level rows in the mono face; all three Minecraft
  pages show a « Mis à jour le 17 décembre 2026 » date (also in the guide footer).
- `scripts/check_site.py` now compares internal destinations between language twins, requires a
  new-window cue on `target="_blank"` links, and checks `lang="fr"` plus the `(FR)` cue on
  French-only Minecraft links from English pages.

### Added

- `docs/design.md`, the current design contract (palette and contrast, type, breakpoints,
  motion, asset and external-request rules, weight budget, browser check), linked from the
  README; the dated 2026-11-18 spec gains a 2026-12-26 amendment correcting its palette and page
  count and recording the Minecraft pages' French-only status.
- The French-only Minecraft page at `/minecraft/`: server address, port and version,
  whitelist access through Discord, the rules in short, and the optional « Ashulab 26.3 Fabric »
  Prism modpack with its download and import links. It now also carries the « Nouveau joueur ? »
  block and links each summary section to the guide.
- The French-only Minecraft pages `/minecraft/premiers-pas/` (seven numbered steps for the first
  ten minutes) and `/minecraft/guide/` (worlds, rules, towns, death, mailbox, chat, every player
  command and the FAQ), added to `sitemap.xml`. The `/minecraft/` hub links both pages through
  cards and a guide directory, with direct links from the home page and the shared footer.
- `assets/minecraft/ashulab-26.3-fabric-1.0.0.mrpack`, the modpack served by the Minecraft page.
- `scripts/check_site.py` now ignores `prismlauncher:` links, like the other application schemes.

## [1.1.0] - 2026-11-18

### Added

- Three pages in two languages, six URLs: the home page at `/`, the about page at `/moi/`, the
  partners page at `/partenaires/`, and their English twins at `/en/`, `/en/about/` and
  `/en/partners/`. Each page carries a language switch, a canonical URL and reciprocal `hreflang`
  links.
- `assets/site.css`, one stylesheet for every page: the brand palette (void, night, paper, coral),
  Anton for headlines, IBM Plex Mono for labels and system fonts for prose. No build step.
- `scripts/check_site.py` and `tests/`, a standard-library checker that fails on a broken internal
  destination (anchors, images, scripts, stylesheets and icons), an empty `href`, missing head
  metadata, a page whose French or English twin is missing, points at itself or does not point
  back, a page absent from the sitemap, French typography slips in visible text and in titles and
  descriptions, and external links without the right `rel`.
- The partners page: the two paid formats, the audience figures measured on 2 November 2026, the
  client list (ArenaNet and NCSoft, Pearl Abyss, Square Enix), the game-key policy and rates on
  request. The page is built for the corporate reader, not for the audience.
- Repository scaffolding: this changelog, a README describing the local preview and the deployment
  path, and a `develop` integration branch. The homelab nginx pod still deploys `main`.
- `favicon.ico`, `assets/apple-touch-icon.png` and `assets/og-image.jpg` (1200×630). The page
  referenced `favicon.ico` but the file had never been committed, so every visit logged a 404, and
  the social preview pointed at a WebP that some platforms do not accept.
- `robots.txt`, `sitemap.xml` and `404.html`. The not-found page still needs an `error_page`
  directive in the homelab chart before nginx serves it.
- Canonical URL, `theme-color`, `og:site_name`, `og:locale` and Open Graph image dimensions.

### Changed

- The home page is a signpost again: one promise, three destinations (YouTube first, then Twitch
  and Discord). The recruitment, forum, wiki and Reddit blocks are gone.
- The visual identity follows `creator/brand/visual-identity.md`: void and night grounds, paper
  text, one coral accent, Anton headlines and IBM Plex Mono labels, with the plate graded toward
  coral on the home page only.
- The hero background is delivered at 1920×1080 instead of 2560×1440, and the logo at 400×400
  instead of 800×800. The page now transfers about 80 KB of images where it used to transfer
  580 KB.
- Section titles are `<h2>` headings inside `<main>`, the social rows are labelled `<nav>`
  landmarks, and a skip link reaches the content from the keyboard.
- Icon-only links carry accessible names; decorative icons are hidden from screen readers.
- Focus outlines are visible, and the entrance animations turn off under
  `prefers-reduced-motion`.
- The index is no longer one file with an inline `<style>` block: markup and styles are split, and
  the shared header and footer are repeated per page because there is no build step.
- The footer copyright year is 2026.

### Fixed

- Every link that opens in a new tab now sends `rel="noopener noreferrer"`; none did before.
- The Amazon partner link pointed at `amzn.tu`, a domain that does not resolve, so the affiliate
  link was dead. It is `amzn.to` again.

### Removed

- Poppins and Font Awesome. Anton and IBM Plex Mono replace them, and the icons were decoration
  that the copy did not need.
- The forum link, which answers 404, and the recruitment Discord card, which promised a slot the
  channel cannot fill.
- The Reddit rows, unmaintained for years.
- The "Wiki Communautaire" card. `wiki.ashuvidz.com` was retired on 2026-11-18 and answers 404.
- The "Organisation Star Citizen" recruitment card, which linked to `#` and never had a
  destination. Add it back with a real URL when there is one.
- The unused `Ashuvidz_BG.jpg` and `Ashuvidz_Logo_trans.png` sources, the two
  `*:Zone.Identifier` files, and the tracked `.idea/` project files. Git history keeps them.

## [1.0.0] - 2025-08-12

### Added

- The landing page: hero with the logo and channel buttons, the community, recruitment and partner
  cards, the social rows, and the contact footer.

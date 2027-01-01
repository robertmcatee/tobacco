# Tobacco — Design

Register: **Record**. Six pages under `docs/`, served at
robertmcatee.net/tobacco/: Tobacco (`index.html`), The Ledger
(`ledger/`), The Marks (`marks/`), The Ground (`texas-map/`), Tobacco
Serif (`serif/`), The Season (`season/`). (`line/` and the Ledger's
chapter files — `ledger/calendar.html` and its siblings — are redirect
stubs to anchors, not pages.) This file describes the code as read on
2027-01-01.

## Tokens (identical `:root` on all six pages)

- `--paper:#f7f1e1; --tile:#fdfaf1; --ink:#33241a; --muted:#7a6a55;
  --border:#c9ba98`

These are the Record values of the Style of Record (paper, tile, ink,
muted, border), under those local names. No other colour variables
exist in the shared block; the few extra colours in the code are
one-off literals inside The Ground's small-screen table rules
(`#fffdf6`, `#f3ecd9`, `#ddd0ae`) and its tooltip (`#33241a` ground,
`#f7f1e1` text — the ink/paper pair itself).

## Type

Body on every page: `'Tobacco Serif',Georgia,'Times New Roman',serif`,
line-height 1.55, `--ink` on `--paper`. The face itself is loaded by
the estate kit (below); no page declares a local `@font-face`.
Headings are the same face, letterspaced capitals set in the text:
h1 2rem, letter-spacing .14em, bold, centred (The Ledger and The
Ground set h1 at 1.9rem; The Ground's at .12em); h2 1.15rem / .12em,
centred; `.sub` 1rem `--muted`.

## Shared chrome (all six pages)

- Kit ribbon placeholder at the top of `<body>` and kit grouped-footer
  placeholder before `</div>` of the wrap:
  `<div data-estate-ribbon></div>` … `<div data-estate-footer></div>`.
- `.wrap{max-width:860px;margin:0 auto;padding:32px 20px 64px}`
  (The Ground excepted — below).
- Centred header: nav first on the five inner pages, nameplate first
  on the home page (below), then h1, `.sub`, and `.rule` — a 1.5px
  `--border` rule, 62% wide, centred.
- `.nav`: centred, .92rem, letter-spacing .08em, links `--muted`,
  no underline, .45em side margins, `white-space:nowrap`; the current
  page's link takes `.here` (`--ink`, bold). Order on every page:
  TOBACCO · THE LEDGER · THE MARKS · THE GROUND · TOBACCO SERIF ·
  THE SEASON. The Ledger and Tobacco Serif add a second `.nav` row of
  in-page chapter anchors.
- Sections: `--tile` ground, 1.5px `--border` border, padding
  26px 28px, margin 26px 0. Links are `--ink`. Tables: 1px `--border`
  cells; on small screens (640px; The Ground 700px) tables reflow into
  stacked blocks labelled from `data-label`.
- A local `footer` element style (centred, `--muted`, .9rem) is
  defined in the shared block, but the footer the pages render is the
  kit's grouped footer — no page carries its own footer markup.

## The nameplate header

The plate of record is `docs/mcatee-nameplate-painted.webp` in this
repo, referenced as `mcatee-nameplate-painted.webp?v=7`. Its place in
the chrome is narrower than the style block suggests: the shared CSS
defines `header img.masthead{width:460px;max-width:88vw}` on all six
pages, but only the **home page** puts the plate in its header
(`<img class="masthead">` above the nav). The Serif page shows the
same file once, in its body, as a full-width `.sheet` specimen. The
Ledger, Marks, Season, and Ground headers are nav + h1 + `.sub` +
rule, with no plate. `header img.mark{width:120px}` is likewise
defined in the shared block and used by no page's header as read.

## The Ground (texas-map/) — departures

Same tokens, type, nav, sections, and kit placeholders, with:
`.wrap{max-width:1020px}` (against 860px elsewhere); h1 1.9rem / .12em;
no `.doors`/`.ts`/`dl.stock` rules; a full-width inline SVG map in
`#mapwrap` with an absolutely positioned tooltip (`#tip`: `--ink`
ground `#33241a`, paper text `#f7f1e1`, .82rem, radius 3px) and a
centred flex `.legendbar`; its table is centred with right-aligned
numeric columns, and its small-screen breakpoint is 700px, not 640px.

## Dark mode

None. No `prefers-color-scheme` query, no `data-theme`, no toggle on
any of the six pages; the Record palette is the only scheme.

## Estate kit status

**On the kit, all six pages.** Each links
`https://robertmcatee.net/assets/estate/estate.css` and `estate.js`
(verified in the code and in live page HTML on 2027-01-01) and carries
the ribbon and grouped-footer placeholders above. Grep of all six
pages finds **no local copy of any shared block**: no local
`@font-face` for Tobacco Serif, no local ribbon markup or CSS, no
local `.mc`, no local footer map or colophon. The raised-c name form
comes from the kit's `.mc`; titles and metadata use the ᶜ character
directly. Each page's own `<style>` block is the Record dress itself
(the tokens and chrome above), repeated per page — it is page CSS,
not a copy of a kit block.

## Contradictions on record

- The nameplate is the site's masthead in the style block on all six
  pages but is rendered in the header on one (home) only — recorded
  under "The nameplate header" above, as the code stands.
- The Ledger's h1 is 1.9rem against the shared block's 2rem on the
  other pages (The Ground's 1.9rem is listed with its departures).

Design changes are made in this file first, then in code.

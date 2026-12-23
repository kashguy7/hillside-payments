# Hillside Pay design system

One look for hillsidepay.com and every case study. The business card (Faraz, December 2026) leads on colour, wordmark and feel. The shared stylesheet is `/styles.css`; every page links it and nothing else. This file says what to use when.

## Sources

- Colours and type were read out of the print file `HillsidePay-BusinessCard-Print.pdf` (fonts with `pdffonts`, colours from the PDF's own fill operators) and a screenshot of the card-style version.
- Card green in the PDF is `0 .4039 .2784 rg` = `#006747`. Card ink is `.0392 .1647 .1176 rg` = `#0A2A1E`. The chip, stripe and signature panel are sampled from the card screenshot.

## Colour

| Token | Hex | Use it for | Do not |
|---|---|---|---|
| `--green` | `#006747` | Header, hero and savings fields, buttons, links and big numbers on light | Body text on green tints |
| `--green-deep` | `#00513A` | Hover and pressed states, the footer | Large fields next to `--green` (too close) |
| `--ink` | `#0A2A1E` | All text on light backgrounds | Pure black (`#000`) anywhere |
| `--stripe` | `#08130F` | Thin bands only: the 14 px stripe on top of the footer | Section backgrounds |
| `--chip` | `#D6B25A` | Accent shapes: eyebrow rule, numbered pins, the savings gap, the chip | Text smaller than 24 px bold on green (3.4:1) or any text on white |
| `--chip-line` | `#8A6A1E` | Chip seams; gold text on light when it must be gold (4.6:1 on paper) | Large areas |
| `--white` | `#FFFFFF` | Signature panels, cards, the ticket | Page background (use paper) |
| `--paper` | `#F4F5F2` | Page background | |
| `--mist` | `#E6E9E5` | Tinted sections | |
| `--line` | `#D3D9D4` | Hairlines and card borders on light | |
| `--muted` | `#4A5C54` | Secondary text on light (6.5:1 on paper) | |
| `--mint` | `#CFE3D8` | Secondary text on green (5.2:1) | |

Contrast checked: white on green 6.9:1, ink on paper 14.1:1, green on paper 6.3:1, ink on chip 7.6:1.

## Type

- **Overpass**, the card's typeface, self-hosted as one variable file (`/fonts/overpass-variable-latin.woff2`, weights 400 to 800, Latin, 33 KB). Licence: SIL OFL, in `/fonts`.
- The card uses SemiBold for the wordmark, Bold for the name and Regular for the tagline. Pages follow: headlines 700 to 800, labels and buttons 700, body 400.
- Font fix: Overpass marks its middle dot (·) as a combining mark, so browsers squash it into the next space ("Payments ·Point"). Our subset re-classes it as a normal glyph. If you rebuild the font, redo that (see `design/tools/README.md`).

| Role | Size | Weight | Notes |
|---|---|---|---|
| Display (h1) | `clamp(2.3rem, 6vw, 4.1rem)` | 800 | One per page |
| Section head (h2) | `clamp(1.75rem, 4.2vw, 2.6rem)` | 700 | |
| Card head (h3) | 1.2rem | 700 | |
| Lead | `clamp(1.08rem, 2vw, 1.25rem)` | 400 | Max 40em wide |
| Body | 17 px desktop, 16 px phone | 400 | Line height 1.6 |
| Eyebrow / label | 0.76rem caps, tracking 0.16em | 700 | Like FOUNDER on the card, with a short chip-gold rule before it |
| Big numbers | 1.6 to 2.3rem | 700 | Tabular figures, tracking +0.01em, like the card number |

## Wordmark

- "Hillside" set inside a rounded rectangle like a street sign, with a small raised "Pay". Drawn from Overpass SemiBold outlines at the card's own glyph positions (`design/tools/make_wordmark.py`), so it never depends on the web font loading.
- Proportions (from the card): box 5.59 × 1.52 of the "Hillside" size; "Pay" at 0.56 of that size, raised 0.31; corner radius 0.137; outline 1.4% of the box width.
- Files in `/assets/brand/`:
  - `hillside-pay-wordmark-white.svg`: white outline and letters, for green (the main version).
  - `hillside-pay-wordmark-green.svg`: green outline and letters, for paper and white.
  - `hillside-pay-wordmark-solid-green.svg`: filled green sign with white letters, as on the card's back. For small sizes on light.
  - `og-hillside-pay.png` (social image), `/favicon.svg`, `/favicon.ico`, `/apple-touch-icon.png` (the sign box with an "H").
- On pages it is inline SVG (`<svg class="wm">`, copy it from any page) and takes its colour from `currentColor`. Add `wm--green` on light, `wm--solid` for the filled version.
- **Clear space:** at least the height of the "Pay" cap (about a fifth of the box height) on every side. Nothing inside the box but the two words.
- **Minimum size:** 24 px tall on screen. Below that, use the favicon mark.
- Never stretch it, recolour it outside green, white or ink, put it on a photo without a solid field, or set "Hillside Pay" in live text as a logo.
- The brand is **Hillside Pay**. The legal name **Hillside Payments LLC** appears in the footer and the contact block.

## Space, radii, layout

- Spacing steps of 4 px: `--s1` 4 to `--s9` 96. Sections use `--section` (64 to 104 px). Page width 1160 px, gutter 20 to 48 px.
- Radii: `--r-card` 20 px for photos and big panels (the card's own corner), `--r` 14 px for tiles and cards, `--r-sm` 8 px for buttons, signature panels and pills. No fully round pills; the card has none.
- Phone first: every layout is one column at 390 px and gets columns from 560, 640, 760, 900 or 960 px up.

## Components

- **Header:** green bar, white wordmark, nav in mint with a chip-gold underline on hover and on the current section. Sticky from 720 px up; on phones it scrolls away.
- **Footer:** deep green with the 14 px stripe on top, wordmark, tagline, email, "Call or text 929-265-8811", Hollis, Queens, New York, and the legal line.
- **Buttons:** `.btn` green, `.btn--light` white on green, `.btn--outline` for the second action. 48 px tall (40 px for `.btn--sm`). One primary button per block.
- **Cards:** `.card` white, 1 px line border, 14 px radius, a 44 px tinted icon square, an h3 and two lines.
- **Stat tiles:** `.stats` > `.stat` (white) or `.stat--key` (green, for the headline number). Number, then a one-line label, then an optional small qualifier. A money tile always carries its condition ("at $100,000 a month in card sales", "estimated").
- **Signature panel:** `.sig`, a white rounded block with dark type, as on the card's back. Use it for contact details (email, call or text) and for totals on green.
- **Card motifs, with restraint:**
  - Sign box: the wordmark only.
  - Signature panel: contact block and totals.
  - Stripe: the footer's top edge only.
  - Chip: at most one per page, decorative (the social image has one). Chip gold otherwise appears only as small accents.
  - Never make a whole section look like a credit card.
- **Photos:** `.ph`, 20 px radius, `object-fit: cover`, caption as a dark pill bottom-left (`figcaption`). WebP, a large and a `-sm` size, `srcset` and `sizes`, `loading="lazy"` below the hero, metadata stripped.
- **Photo rules:** real photos only, no stock and no AI images. No close, recognizable customer faces: crop, or blur softly. Staff seen from behind are fine. No readable receipts, invoices, customer names or account screens. If a photo is missing, use `.photo-slot` with an HTML comment saying what goes there.
- **Product photos:** a manufacturer's official product photo (never stock or reseller images) may stand in only when the store's own photo of that equipment is missing and Faraz has approved it for that slot. Caption it plainly with the product name ("Clover Station Duo, the touchscreen at the 178 counter"), say where it came from in the footer photo line, and replace it when real store photos exist.
- **Generated stand-ins:** the one exception to "real photos only". A generated image is allowed only when Faraz asks for one, and it is replaced when real photos exist.
- **Product screens:** a software vendor's own published sample screens (demo data only, never a real merchant's account) may illustrate a feature, framed with `.shot` inside `.shots`, captioned in five to eight words.

## The case-study page pattern

Copy `/case-studies/hollis-farmers-market/index.html` (photo-led grocery) or `/case-studies/178-lumber/index.html` (wide storefront, numbers-led) and keep this order:

1. Breadcrumb: Case studies / Store name.
2. Hero (`.cs-hero`): eyebrow "Case study: Store", an h1 with one or two `<em>` phrases in green, a lead of three sentences, three stat tiles with the money tile first as `.stat--key`, and a hero photo. Use `.cs-hero--wide` with `.hero-photo--wide` for a wide storefront shot.
3. Client strip (`.client`): store logo and three or four facts.
4. The store: what it sells (`.pills`) and a photo grid (`.store-grid`, or `.store-grid.three`).
5. What we did: the screen with numbered pins (`.screen-grid`) or a numbered work list (`.worklist`), then action photos or a `.strip` of aisle photos.
6. What the owners get: six to nine `.card`s.
7. Savings (`.section--green.save`), the same on every case study, in this order:
   - Three tiles (`.totals.year`): **saved a year** first (`.sig--key`, with the per-month figure as its `small`), then **percent lower** on card fees ("About 15%", with "Almost two months free a year" or the software line as its `small`), then **over three years** (with "$X × 3" as its `small`).
   - Before and Now bars (`.bars`, set `--now` to the ratio) labelled in **dollars a year**, with **no axis and no numbers on the bars**; next to them the "Your number depends on your statement" panel (`.yours`) with the statement button.
   - A table (`.tbl`) with columns "A year" and "A month": by monthly card sales for a store with several sales levels, or by cost line (card fees, software, together) when there is more than one saving.
   - One source line (`.save-src`). No caveat boxes.
   - **Numbers add up on the page.** Use the exact dollar figures from the working (no rounding), so parts sum to the total, a year is twelve months and three years is the year times three. "About" goes only on percentages and "about half". The hero tile and the home-page card show the same yearly figure in the same words ("saved a year …").
8. Timeline (`.tl`): undated steps ("Step 1", or "Week 1" when pacing matters) with `.when`; `.done` on the last one.
9. Call to action (`.cta-box`): "What would you save?", the statement button (mailto with a prefilled subject naming the case study), and the two contact panels.
10. Footer, with one line on where the photos came from.

## Numbers and money

- **No fee rates on any page.** No percentages of sales, no per-sale cents, no processor markups, no vendor prices. Show dollars saved a year, labelled with the condition they depend on ("at $100,000 a month in card sales"). Use exact figures so they add up on the page.
- Percent-lower lines ("About 15% lower card fees") are fine; rates are not.
- Never present an estimate as money already saved.

## Tone of voice

- Plain words, short sentences. Write for a store owner reading on a phone with Faraz standing next to them.
- Say what happened and what it means at the counter: "Cashiers tap pictures, not codes."
- Numbers over adjectives. No "seamless", "cutting-edge", "best-in-class", no exclamation marks.
- **No em dashes in copy.** Use a colon, a comma or a new sentence.
- Name no vendors: no POS, accounts-system, processor or hardware brands, and no card-brand logos. Say "the POS", "the checkout system", "card processing". The one exception is the 178 Lumber page, where Faraz approved naming Clover and Invoiss.
- **Evergreen copy.** The site should read as current and accurate a year from now: no calendar dates or years in visible copy (the footer copyright is the only exception), and no temporary states ("now open", "coming soon", "still being retired"). Write in a settled past or present tense.
- **No caveat boxes or footnotes.** If a number needs grounding, one short line is the limit. Labels such as "at $100,000 a month in card sales" are not caveats; keep them.
- **Cut words before adding them.** One idea per card, one short sentence where one will do. Let the big numbers and photos carry the page.
- Only claim what is true and checked. No quotes, testimonials, awards or merchant counts unless they are real and approved.
- Contact is always `hello@hillsidepay.com` and "Call or text 929-265-8811" (`tel:+19292658811`).

# hillsidepay.com

Company site for Hillside Pay (Hillside Payments LLC), with case studies. Plain HTML and CSS: no build step, no dependencies.

```
index.html                              the home page
case-studies/hollis-farmers-market/     case study, with its images in img/
case-studies/178-lumber/                case study, with its images in img/
styles.css                              the one shared stylesheet (design tokens at the top)
design/DESIGN.md                        the design system: colours, type, wordmark, components, page pattern, tone
design/tools/                           how the wordmark and font subset were made
assets/brand/                           wordmark SVGs and the social image
fonts/                                  Overpass variable font (self-hosted, SIL Open Font License)
favicon.svg, favicon.ico, apple-touch-icon.png
```

## Adding a case study

Read `design/DESIGN.md`, copy one of the folders in `case-studies/`, swap the text and images, and add a card for it in the "Case studies" section of `index.html`. Case studies show dollars saved, never fee rates.

## Editing

Edit `index.html` and push to `master`. Vercel redeploys automatically.

To preview locally, open `index.html` in a browser, or run any static server from this folder, e.g. `python3 -m http.server 8000` and visit http://localhost:8000.

## Before pointing the domain

1. Set up email on hillsidepay.com so `hello@hillsidepay.com` actually delivers (forwarding at the registrar is enough to start).
2. Decide whether to publish founder names. There is a commented-out founders block in the About section of `index.html`.

## Sponsor disclosure (required once the agent agreement is signed)

Card-brand rules require sales agents to name their sponsoring ISO and bank wherever processing is marketed. Until the agreement is signed, the site describes the company but does not solicit merchant accounts, so no disclosure is shown.

Once signed:

1. Get the exact disclosure wording from the ISO.
2. In `index.html`, find the `SPONSOR DISCLOSURE` comment in the footer, uncomment the `<p class="disclosure">` line, and fill in the ISO and bank names.
3. Only then add anything that solicits accounts (rates, "get started" buttons, application links).

## What stays off this site

- Pricing or rates
- "Sign up" / "Apply" / "Get started" buttons
- Processor, POS or software partner logos without written permission
- Claims that can't be verified (certifications, merchant counts, testimonials)

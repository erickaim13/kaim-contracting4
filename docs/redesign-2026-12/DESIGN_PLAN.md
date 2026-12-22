# Redesign plan

Nothing here starts until Eric picks a concept. Concepts: open `docs/redesign-2026-12/concepts/index.html`.

## Recommendation: Concept 3, Modern Industry Leader

1. **It answers "what do you do" by letting people do it.** Tap the roof, it comes clean, and it is on the list. The list becomes the estimate request.
2. **It sells more than one service.** The 10% off for three washing services shows while people are choosing.
3. **It does not depend on photos you do not have yet.** Concepts 1 and 2 rise or fall on large photography. The best job photos today are about 750px wide.
4. **It is recognisably yours.** A competitor nearby also lets people tap services, but as plain buttons. The house is drawn in the angled block style of the K in the logo.

What it gives up: it is the busiest and takes the most work. If "high end" matters more than "easy", Concept 2 is stronger. A good mix is Concept 3 with Concept 2's project pages.

This is a design judgment. The way to prove it is to compare estimate requests per visitor before and after launch.

## Type and color

| | 1. Premium Minimalist | 2. Luxury Contractor | 3. Modern Industry Leader |
|---|---|---|---|
| Headlines | Instrument Sans | Source Serif 4 | Archivo, slightly wide |
| Reading text | Instrument Sans | Source Sans 3 | Archivo |
| Navy | `#0d1e35` | `#0b1a2e`, `#071220` | `#0d1e35` |
| Gold | `#c9a84c`, underline only | `#cbab57`, buttons and rules | `#d0ad4c`, always means "get a price" |
| Neutrals | white, `#f3f5f7`, `#51607a` | `#e8e6e0` stone | white, `#eef1f4`, `#4d5b70` |
| Corners | round buttons, 14px photos | square | 5px |
| Main contrast | 16.7 to 1 | 17.5 to 1 | 7.8 to 1 on gold buttons |

Rules for whichever wins: at most 7 text sizes, one spacing scale, gold never used for small text on white, no text under 14px, one icon style.

## Menu and structure

```
Services (/pressure-washing)
  Washing            House, Roof, Deck & Fence, Oxidation
  Stone & concrete   Driveway & Walkway, Patio & Pool Deck, Paver Sealing
  Gutters            Cleaning (instant price), Brightening
  Calculators        Pressure Wash, Sand & Seal
Projects             new, includes before and after
Service areas        town pages added one at a time
About                includes the referral offer
Blog
Contact              new
[Free estimate]      /quote
```

Every current address stays. Phones get Call and Free estimate at the bottom of the screen.

## Getting more estimate requests

| Change | Needs from Eric |
|---|---|
| Say washing, sealing and the area in the first screen | |
| Labels above form boxes, plain words on errors | |
| Call and estimate buttons fixed on phones | Confirm, since Call was removed in September |
| Starting prices on the homepage and in the menu | |
| Town checker before the form | |
| Pick several services at once. Sends the existing "Multiple Services" value with the list in the notes, so no API change | |
| Reviews near every estimate button | Google reviews. Ask the last ten customers |
| Real job photos | 10 wide finished shots (2400px or more), crew working, truck, Eric on a job, a roof after, a gutter before and after |
| Contractor registration number in the footer | The number, if there is one |
| Promises that are always true | Confirm reply time, price on invoice, and guarantee wording |

## Build plan

No dates here on purpose. Each step ends with something to look at on a private link.

1. **Lock the design.** Pick or mix. Gather photos and answers from the table above. Record today's leads per week and conversion counts as the baseline.
2. **Shared parts.** One stylesheet with the colors, sizes and spacing as named values, one header, one footer. Plain HTML, no new software. Add `.vercelignore` if approved.
3. **Homepage, `/quote` and `/gutter-price`.** The money pages first. Only the look and markup change; requests stay identical.
4. **Service pages and hub.** One layout, ten pages, unique content each.
5. **The rest.** About, areas, FAQ, calculators, privacy, 404, then both blog templates with their placeholders intact.
6. **New pages.** `/projects`, `/contact`, first town pages, added to the sitemap.
7. **Check, then launch when Eric says so.**

### Checks before launch

- Every old address still answers the same way, with the same title, canonical tag and search data unless a change was agreed.
- Analytics, Ads and Pixel ids and event names compared page by page with today's.
- Forms run against a stand in on a local copy. The request body is compared field by field with the current one. No test lead goes to production, and preview links are blocked by the origin check anyway.
- All service names match `SERVICE_OPTS`.
- Ad links with `?service=`, `?src=` and `?pkg=` still work.
- Phone, tablet and desktop, keyboard only, and reduced motion.
- Targets on a phone: under 1 MB for the homepage, main image visible within 2.5 seconds, no layout jumps.

### Not touched

`api/`, Supabase, credentials, the CRM, texting, booking rules, pricing rules and cron jobs.

### If something goes wrong

Vercel keeps the previous version and can switch back at once. Watch leads, ad conversions, the text queue and Google coverage for two weeks after launch.

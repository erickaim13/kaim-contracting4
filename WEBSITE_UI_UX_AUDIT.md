# Kaim Contracting website audit

December 22, 2026. Audit only. No page, script, API or setting on the live site was changed.

Companion files: `docs/redesign-2026-12/DESIGN_PLAN.md` (type, color, site structure, recommendation, build plan) and `docs/redesign-2026-12/concepts/` (the three working concepts).

## The short version

The machinery behind the site is strong: leads, texts, booking, the instant gutter price and ad tracking are better than most contractors this size have. The front of the site does not match it.

Fix these first, in this order:

1. **The first screen does not say what you do.** The headline is "Make your house the envy of the neighborhood". Washing and sealing are not in it.
2. **There are no customer reviews anywhere.** All five local or regional competitor sites I could load show them.
3. **The homepage is very long.** About 15 phone screens, with 9 estimate buttons and the same points made several times.
4. **Too many decorative ideas at once.** Waves, gold lines, herringbone, contour map, ringed circles, dotted paths and all caps headings compete with the photos.
5. **The quote form is harder than it needs to be.** Hints disappear when you type, and mistakes show as a red outline with no words.
6. **`/gutter-price` looks like a different company.** Your ads land there.
7. **An internal notes file is publicly readable.** See "Privacy" below.

## How this was checked

- Read every HTML page, `css/site.css`, the three scripts, `vercel.json`, the sitemaps and the API files.
- Opened pages in a real browser at 1280 to 1440 wide and 393 wide, from a local copy.
- Made read only requests to the live site. No form was submitted and no lead was created.
- Not checked: Google Search Console, Analytics, real visitor speed data, or a physical phone. Conversion advice below is professional judgment, not your measured data.

## What exists today

33 HTML files: 31 pages and 2 blog templates. No framework and no build step, which is a good fit and should stay.

| Group | Pages | Note |
|---|---|---|
| Main | home, about, service areas, FAQ, calculators, quote | |
| Services | washing hub, 8 washing and gutter services, paver sealing | |
| Calculators | pressure washing, sand and seal | Both send people to `/quote` |
| Ads | `/gutter-price`, `/water-treatment` | Water treatment is off the menu on purpose |
| Unlisted | `/build`, `/help-wanted`, `/privacy` | |
| Blog | index and posts from Supabase, plus 2 static posts | |
| Retired | drainage, landscaping, pavers, mulch calculator, paver calculator | Already redirected, files still in the repo |

### Integrations confirmed in the code

| Integration | Where | Must keep |
|---|---|---|
| Lead form to CRM | `js/kc-form.js` to `/api/lead` to `api/_lib/intake.js` | Field names, honeypot `kc_hpot_xyz`, `sid`, exact service names |
| Instant gutter price | `js/gutter-price.js` to `/api/instant-quote` | `/gutter-price` address and `src` tags |
| Self booking | `/api/estimate-visit` | Step after the form |
| Facebook lead forms | `/api/meta-lead-webhook` | Not touched by a redesign |
| Newsletter and `/build` signup | `/api/subscribe` | Box on blog pages |
| Blog from Supabase | `/api/blog` with two template files | Template placeholders and the `/blog` rewrites |
| Text queue watchdog | `/api/queue-health`, daily cron | Not touched |
| Google Analytics, Google Ads, Meta Pixel | On all 31 pages | Same ids and same event names |
| Ad click capture | Script in every page head | Watches for `/api/lead` in the request address |
| Address suggestions | photon.komoot.io | Outside free service |
| Search data (JSON-LD) | 27 of 33 files | Services, FAQ, breadcrumbs, business |
| Sitemaps | main (22 addresses), images, blog | |

The service list in the form must match `SERVICE_OPTS` in `api/lead.js` exactly, or the form is rejected.

## Findings

### First impression and hierarchy

- The first screen misses the most important question, "what does this company do?", and uses a house photo that does not look like one of your jobs.
- 24 different font sizes on the homepage, the smallest 8px.
- 93 different colors in the code. Gold is used for lines, labels, buttons, rings and numbers, so it no longer signals "tap here".
- Eleven plus sections with alternating white and navy waves give everything equal weight.

### Phone experience

- Homepage is 12,641px tall on a phone, the washing hub about 13.5 screens, house washing about 11.
- 51 links and buttons on the homepage are smaller than the 44px comfortable tap size.
- No sideways scrolling found on the pages tested.
- Call buttons were removed on purpose in September. The new brief asks for call and estimate buttons, so all three concepts include both.

### Trust

- No reviews. This is the largest gap.
- "#1 Pressure Washing Company in the Merrimack Valley" cannot be backed up and could be challenged.
- "Within the hour", "same day" and "100% satisfaction guaranteed" should only stay if they are always true.
- Every picture shown as a completed job should be confirmed as your own, with before and after from the same spot.
- The owner photo is formal wear at an event. A work photo would do more.

### Getting an estimate

- 9 fields with hints inside the boxes. Usability research recommends visible labels, because hints vanish while people type ([Nielsen Norman Group](https://www.nngroup.com/articles/form-design-placeholders/), [Baymard](https://baymard.com/blog/mobile-forms-avoid-inline-labels)).
- The service picker is a custom control, not a real select, which is harder for keyboards and screen readers.
- Someone who wants three services has to pick "Multiple Services" and explain it in the notes.
- Nothing lets a visitor check their town before filling the form.
- Strong points to keep: one screen, address suggestions, photos, booking after sending, instant gutter price.

### Accessibility

- Gold `#c9a84c` text on white has a contrast of 2.3 to 1. The minimum for normal text is 4.5.
- The homepage hero is a background image, so it has no description.
- Form errors have no text for a screen reader to announce.

### Speed

- Homepage loads about 3.0 MB on desktop and 2.8 MB on a phone.
- The main photo is 280 KB and set in CSS, so the browser finds it late.
- Pages are 70 to 150 KB each with 38 to 78 KB of styling repeated in every file.
- Images, styles and scripts are sent with "check again every time" caching. Returning visitors re-ask for every file. Long caching with versioned names would fix this.
- The server itself is quick: 0.13 to 0.54 seconds to first response for pages, and 1.2 seconds for `/blog` in one test.

### Search

- Keep: page addresses, canonical tags, search data and sitemaps are in good shape.
- 12 of the live, indexable pages have descriptions over 160 characters, which Google usually cuts off.
- `/service-areas` still talks about paver, landscape, drainage and planting work you no longer lead with.
- No pages for individual towns.
- `/quote` has two main headings.
- The search data includes a street address that is hidden on Google and Yelp. Decide which is right and match them.
- Static seasonal wording ("late summer") sits in the page until a script swaps it, so search engines may read the old text.

### Consistency and code

- 107 `!important` rules in `site.css` and up to 60 more on a single page. Changing one thing often means fighting three others.
- Nav and footer are pasted into every page, so they drift unless replaced everywhere at once.
- `/gutter-price` has its own fonts, colors and buttons.

## Privacy

`CLAUDE.md`, the internal notes for AI sessions, opens at kaimcontracting.com/CLAUDE.md. The GitHub repository is also public. A search of the repo history for common key formats found no passwords or keys. The notes do describe pricing rules, table names and business plans.

Two fixes, both waiting on the owner's go ahead because they change settings:

1. Make the GitHub repository private.
2. Add a `.vercelignore` that keeps `CLAUDE.md`, this file and `docs/` off the website.

Do the second before anything from this branch reaches `main`.

## Pages to combine, add or retire

| Action | Page | Why |
|---|---|---|
| Add | `/projects` | One gallery that also holds the before and after sliders. Split in two at about 20 jobs. |
| Add | `/contact` | People and Google expect one. It returns "not found" today. |
| Add, slowly | `/service-areas/<town>` | Only where there is a real job and real local detail. Start with 4 or 5. |
| Restyle | `/gutter-price` | Same steps, same company. |
| Rewrite | `/service-areas` | Match today's services. |
| Keep the address | `/pressure-washing` | Becomes the Services overview without moving. |
| Delete later | 5 retired page files | Redirects stay. |
| Leave off the menu | `/water-treatment`, `/build`, `/help-wanted` | As now. |

## Research

**Limits, plainly.** The big reference sites (Apple, Tesla, Rivian, Stripe, Andersen, Renewal by Andersen, Awwwards, Webflow) are blocked from the machine this was done on. I worked from published write ups and general knowledge of them, not fresh visits. I did visit five exterior cleaning and gutter companies directly.

| Source | What was useful | Where it shows up |
|---|---|---|
| Apple, Tesla ([write up](https://kijo.london/blog/luxury-website-design-tesla/)) | One idea per screen, very few words | Concept 1 |
| Rivian ([design guide](https://blakecrosley.com/guides/design/rivian)) | Warm neutrals, photography with a point of view | Concept 2 |
| Luxury and architecture sites ([Awwwards](https://www.awwwards.com/websites/luxury/)) | Editorial layouts, project facts beside photos | Concept 2 |
| Stripe | Something to use, not only to read | Concept 3 |
| Renewal by Andersen ([scheduling](https://www.renewalbyandersen.com/schedule-a-consultation), [next steps](https://www.renewalbyandersen.com/project-educator/next-steps)) | Explains exactly what happens after you ask | Process sections in all three |

### Direct look at the competition

| Company | Observed |
|---|---|
| Benjamin's Powerwashing | Mascot logo, red buttons, circle photos, hero sells permanent lighting. Large client count and reviews. |
| Sean's Property Services | Navy and red, heavy display type, 10% off three services, 373 reviews. |
| Udderly Gutters | Cartoon branding, instant price, 1,400+ reviews. |
| Action Pressure Washing | Clear town in the headline, tap to choose services, 3 reviews. |
| ViewCrew | 1,000+ reviews. The page styling did not load for me, so I did not judge the design. |

**What that means:** the local field is loud. Calm, precise design is open ground. Choosing services by tapping and an instant price are not unique by themselves, so the way it is done has to be. Reviews are expected.

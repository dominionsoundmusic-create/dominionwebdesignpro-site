# Dominion Playbook run: dominionwebdesignpro.com

Run date: December 19, 2026 (night). Playbook: DOMINION-PLAYBOOK.md, version 1.
Kind of run: a second pass over a site that already had a full Playbook 2.0 rebuild (October 12,
2026) and later waves of city pages. The site's pages were already hand-written and passing their
checks, so this run checked every step against the new playbook and fixed what was missing. It
did not rewrite pages that already met the standard.

Starting point (before any change): 168 built pages, check.py 10 errors (all on the noindex
thank-you page /demo-thanks.html) and 3 warnings, 285 old URLs all resolving, highest same-type
overlap 6.3% (city pages), 1.9% (guides).

## Phase 1: Facts and plan

**Step 1. Fact brief.** INTAKE.md is still the source of truth (prices $497, $997, $1,997; AI
receptionist on (903) 636-7511; no reviews, clients or certifications approved; address only on
privacy, terms and in schema). Found one time-limited fact: the Christmas special ($998 Agency
price) ends December 31, 2026, and nothing on the site would hide it afterward. Fixed in step 17.

**Step 2. Build system.** build.py, check.py, similarity.py, check_old_urls.py and grep_check.py
all run. netlify.toml publishes dist/ and keeps netlify/functions. No change needed.

**Step 3. Keyword plan.** SERVICES.md and docs/keyword-plan.md (plus the wave 2 to 4 plans)
already assign every 10+ keyword or list it as unused with a reason. No new keyword data was
pulled tonight. Open: a fresh Ubersuggest pull in 2027 to catch new terms.

**Step 4. Positioning line.** Added one line to site.json, used in the Organization schema
(`slogan`) and llms.txt: "Hand-written websites for local businesses, every page written for the
business and its town by Maurice Johnson in East Texas, with a free demo of your own site before
you pay." Open: use the same line on Facebook, YouTube, Instagram, X, Google Business Profile and
directory listings (Maurice's accounts; not changed tonight).

## Phase 2: Brand, layout and shared parts

**Step 5. Brand system.** Blue header, gold accents, near-black bands, mostly white sections,
self-hosted Inter font. Passes.

**Step 6. Header, footer, routes.** Phone, EN/ES toggle, social links, breadcrumbs present on
every page. **Missing: the Listen to this page button** (Maurice's standing rule since November
21). Added on every built page: a floating blue button with a gold border, bottom left, that reads
the main content aloud with the browser's own speech engine. It loads nothing until pressed, so it
does not slow the site. Icon only on phones so it does not cover the buttons. Reads Spanish when
the ES toggle is on. Hidden on browsers with no speech support. Old URLs: 285 checked, 0 would 404.

## Phase 3: Pages

**Steps 7 to 13.** Home, services overview, 9 service pages, the service-areas page, 133 town
pages, about, FAQ, 7 guides, blog, contact and forms all checked by check.py: one H1, 3 to 6
visible FAQs matching FAQPage schema, hero plus two in-body images, forms rendered in static HTML.
Guides already open with a quick answer under each heading (answer-first). No page rewrites needed.
The Christmas special page now carries an "offer ended" note that appears by itself from January 1.

## Phase 4: Proof, media and search

**Step 14. Proof.** No reviews or clients shown (none approved). sameAs lists Facebook, YouTube,
X and Instagram. Open: real Google reviews remain the biggest missing proof.

**Step 15. Media.** Every image has alt, width and height; in-body images lazy. Remaining
Artistly needs are in docs/image-list.md.

**Step 16. Search and AI search layer.**
- Added **llms.txt** at the site root, built from site.json: positioning line, owner and
  location, honest phone note, the three prices, the free demo, services, guides and key pages.
- Organization schema now carries `slogan` (the positioning line) and `knowsAbout`.
- Pages can now record a `modified` date; when they do, it feeds the sitemap lastmod and the
  WebPage dateModified. Only the Christmas special page got a new date (its content changed).
  Unchanged pages keep their real date instead of a fake fresh one.
- robots.txt allows all crawlers and points to the sitemap.

## Phase 5: Checks and handoff

**Step 17. Remnant sweep.** Grep for banned phrases, dashes, "guarantee", "#1", "testimonial",
other sites' phone numbers: 0 hits. **Expired promo risk fixed:** the red Christmas bar and the
homepage Christmas box now carry an end time (midnight Central, January 1, 2027) and hide
themselves after it. Tested by faking the browser clock to January 2: bar and box hidden, "offer
ended" note shown on /christmas-special/.

**Step 18. Responsive and accessibility.** Browser check over 724 page loads at 1440, 1024, 768,
390, 1920 and 2560: no sideways scrolling. Listen button has a name, a pressed state and a visible
focus ring. Known items, not caused tonight: the home hero runs 742 to 830 px tall while the
Christmas box is in it (it drops back after December 31), and one blog hero is 733 px.

**Step 19. Functions.** Listen button and promo timing tested in Chrome with no script errors.
Tool pages (demo, site check, intake, contact, compare, tools) were not touched. The checker now
treats /demo-thanks.html as a tool page (it is noindex), which cleared its 10 false errors, and it
now fails any page missing the Listen button or a missing llms.txt.

**Step 20. Final.** build.py: 168 pages. check.py: 177 pages, 0 errors, 3 warnings (three short
town pages: Laredo, San Angelo, Temple). Old URLs: 285, 0 would 404. Overlap: towns max 6.3%,
guides max 1.9%. Fact-check: no new factual claims were written tonight; llms.txt only repeats
facts already on the site from site.json and INTAKE.md, checked against INTAKE.md line by line.
No independent sub-agent fact-check was run, because no page copy changed.

Next for Maurice: put the positioning line on your social profiles and Google Business Profile,
and keep asking clients for Google reviews.

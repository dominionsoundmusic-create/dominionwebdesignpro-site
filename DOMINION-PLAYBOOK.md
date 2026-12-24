# The Dominion Playbook

Version 1.2, December 24, 2026. Written for Maurice Johnson, Dominion Digital Group.

This is Dominion's own website build and rebuild playbook. It keeps the bones of Dominic and
Dalton's Website Builder Prompt Playbook 2.0 (a fact brief first, one page at a time, checks at
the end) and adds everything learned building and rebuilding Dominion sites from August to
December 2026: Maurice's design rules, the speed fix, the translate and Listen buttons, honest
local proof, and an AI search layer. It is written for a static Jinja build (build.py writing
dist/), which is how every Dominion site is built, not for GoHighLevel AI Studio.

Use it for every new site and every rebuild. Run the 20 steps in order, one at a time, and write
a short report for each step in docs/dominion-playbook-run.md: what the step checked, what it
found, what was fixed, and what is still open. A site is only a "Dominion Playbook build" if that
log exists.

---

## Operating rules (apply to every step)

1. **Facts only.** Never invent reviews, testimonials, clients, ratings, awards, licenses,
   certifications, years in business, job counts, statistics about the business, guarantees or
   ranking promises. If a fact is not in the intake or a source you opened, leave it out.
2. **Prices exactly as the intake says.** One place for prices (site.json or the intake). Promos
   carry an end date in the markup so they hide themselves when they expire.
3. **Honest about the phone and the location.** Say who or what answers the phone (an AI
   receptionist, if that is the setup). Never imply an office in a town the business is not in.
4. **One page, one keyword, one job.** Every page targets its own keyword from the research file.
   Same-type pages stay under 15% overlap (Jaccard, 5-word shingles).
5. **Answer first.** Under every heading, the first one or two sentences answer the heading's
   question on their own. A paragraph should still make sense if an AI tool quotes it alone.
6. **No pushing until Maurice says push.** Work on a branch or locally. One push at the end, not
   piece by piece: every push is a Netlify deploy and costs money.
7. **Copy rules.** No em or en dashes in visible copy (the Jesse Duplantis credit is the one
   exception). No eyebrow labels above headings. American spelling. Short paragraphs. Button text
   says what happens ("Get my free demo", not "Submit"). No matched pairs of slogan scraps
   (two short boasts back to back, on one line or split over two). Write a full, specific sentence.
   Banned: "your trusted partner",
   "one-stop solution", "look no further", "unmatched excellence", "we've got you covered",
   "cutting-edge", "elevate your", "in today's digital age".
8. **Reread the rules before every step.** Long builds drift. Open these operating rules, the
   design rules and the fact brief again at the start of each step, and note it in the run log.
9. **Independent fact-check before launch.** A separate checker that did not write the pages
   checks every claim and source. Never call a page fact-checked unless that ran.

10. **Proof, not promises, in every report.** Mark each check passed, failed or not checked, and say
   which page and how it was tested. "The build ran" proves nothing about how a page looks or
   whether a form delivers. Anything that could not be tested is written down as not checked.
11. **A headline says what and where.** The H1 on a home, service or town page names the real
   service and the real place. A town page uses that town, never the home-office town. Decide every
   H1 in the page plan, before writing.

## Maurice's design rules (check every one on every site)

- Header and menu bar in a real brand color, never dull gray.
- Hero stretches edge to edge: full-strength photo, dark left-to-right fade behind the headline,
  logo, headline and buttons on a left rail (`--rail: clamp(22px, 5.5vw, 140px)`) at 1440, 1920
  and 2560 wide. Main button visible above the fold.
- Body text, photos and cards run full width on the same left and right edge as the header.
- Mostly pure white sections with an occasional bold color band. Never tint every section.
- No white on white. Every card, box, form field and button has clear contrast.
- The boxes or tiles under the hero are colored in the site's palette, never white.
- Homepage: a row of 3 or 4 service cards with photos; a gallery button instead of a wall of
  photos.
- Every page: Spanish/English toggle in brand colors, and a **Listen to this page** button.
- Speed fix on every page: WebP srcset (480, 800, 1200, 1600, 1920), preloaded hero with
  fetchpriority high, self-hosted woff2 font, inline critical CSS, GA4 delayed until the visitor
  interacts, click-to-play video.
- Every page ships with its images: a hero plus at least two in-body images, each with alt,
  width, height and loading="lazy" (hero eager). Reuse the site's own photos first.

---

## Phase 1: Facts and plan

**Step 1. Build the fact brief.** Read the intake (INTAKE.md) and the live site. List every fact
the site may state, with its source, and every fact marked unknown. Note the phone setup, the
address rule, prices, promos and end dates, social links and the positioning line (step 4).

**Step 2. Check the build system.** Confirm build.py builds cleanly into dist/, that check.py,
the similarity script and the old-URL script run, and that netlify.toml publishes dist/ and keeps
any functions. Record the starting numbers: pages, errors, warnings, highest overlap.

**Step 3. Keyword plan.** Use the Ubersuggest export (one spreadsheet, a tab per seed plus ALL,
United States). Every keyword with 10 or more searches a month is either assigned to a page or
listed as unused with a reason. Any town with a 10+ keyword gets its own page. Write the plan
before writing pages (SERVICES.md and docs/keyword-plan.md).

**Step 4. Positioning line.** One sentence the business wants to be known for, the claim then the
proof. Use the same line in the site description, the Organization schema, llms.txt, and every
social profile and directory listing, so search engines and AI tools get one clear picture.

## Phase 2: Brand, layout and shared parts

**Step 5. Brand system.** Colors from the logo, one font self-hosted, contrast checked (4.5:1 for
text). Pricing cards easy to read.

**Step 6. Header, footer and routes.** Branded header with phone (tap to call), EN/ES toggle,
social links top and footer, Listen button, breadcrumbs on inner pages. **Name, address and phone
in the footer of every page**, together in one block and spelled exactly the same as the Google
Business Profile and the schema. If the business does not show its street address to the public,
use the name, town and phone instead, and follow the intake's address rule. Every old URL still
returns a page or a 301 to the closest page (check_old_urls.py proves it).

## Phase 3: Pages, one at a time

**Step 7. Homepage.** Who it is for, what it costs, the free demo, how it works, service cards,
honest proof only, FAQs.

**Step 8. Services overview.** Every service with a one-line answer and a link to its page.

**Step 9. Each service page.** Written for its keyword. The quick answer first, then what is
included, the price, who it fits, real examples of the work process (never invented clients),
3 to 6 FAQs in the words people search. **Vary the layout too, not just the words:** two service
pages side by side should not have the same sections in the same order. One page at a time, never
a batch, because batches come out shorter and more generic.

**Step 10. Service areas overview.** Every town page grouped by state, each with a one-line
summary.

**Step 11. Each town page.** Written for that town: its real business makeup, corridors and
neighborhoods, its chamber or small business help, why local search matters there. Cite
sources. Honest about where the work is done. FAQs are written fresh for each town, never the same
questions with the town name swapped.

**Step 12. About, FAQ and guides.** The owner's real story. Guides answer the strongest question
keywords with researched, cited facts and a visible "Updated" date.

**Step 13. Contact and forms.** Every form rendered in the static HTML with its exact name and
fields, so Netlify detects it. Keep it short: name, phone, email, what they need, and the address
only when the job needs it. Send one real test through and see the alert arrive. Thank-you pages
noindex.

## Phase 4: Proof, media and search

**Step 14. Reviews and proof.** Only approved reviews. With none, say nothing rather than
inventing. Link the Google Business Profile and social profiles in sameAs.

**Step 15. Media.** Every image has a real file, alt text, size and lazy loading. Missing images
go in docs/image-list.md with an Artistly prompt and show as a brand-color block, never a broken
image.

**Step 16. Search and AI search layer.**
- Unique title (under about 60 characters) and description (about 150) per page, one H1,
  canonical, Open Graph tags.
- One JSON-LD graph per page: Organization or ProfessionalService with the positioning line,
  WebPage, BreadcrumbList, Service where it fits, Article with author and dates on guides,
  FAQPage matching the visible FAQs.
- Real dates: every page carries a modified date; the sitemap lastmod, the Article dateModified
  and the visible "Updated" line all come from it. Never fake a fresh date on an unchanged page.
- **llms.txt** at the site root: the positioning line, what the business sells and for how much,
  the free demo, contact details, and links to the key pages and guides, so AI tools can read the
  site's main facts in one place.
- robots.txt allows search and AI crawlers and points to the sitemap.
- Check **every** page, not a sample, and read what the server sends before any script runs: the
  title, description, H1, canonical and main text must already be in it.
- A made-up address returns a true "not found" (404), not the home page.
- Menu links, sitemap and canonicals all agree on the same addresses.

## Phase 5: Checks and handoff

**Step 17. Placeholder and remnant sweep.** No placeholder text, no leftover template words, no
expired promos showing, no copy from another site.

**Step 18. Responsive and accessibility check.** No sideways scrolling at 1440, 1024, 768 and
390 wide. Phones get their own full pass, page by page, and a second pass if the first one finds
anything. One H1, headings in order, alt text, visible focus, keyboard menus, buttons with names.

**Step 19. Function check.** Forms, tools, phone links, translate toggle, Listen button and GA4
phone-tap tracking all work. Report a form twice: "it shows on the page" and "a test lead arrived"
are two separate checks. Tool pages load without console errors.

**Step 20. Final check and handoff.** build.py, check.py (0 errors), similarity, old URLs, dash
and banned-phrase grep all pass. Independent fact-check done. Run the step 16 search check again after the last
fix, not only once. Then read every page start to finish on a computer and a phone, as a customer
would. Sort what is left into three lists: done, needs an answer from the client, needs a person
to look. Write a 5-line report Maurice can
read on his phone: pages, checks, old URLs, overlap range, images still needed, and the one thing
he must do next. End with one word, READY or NOT READY, and what is blocking it. READY is a test
result, not permission: push only when Maurice says push.

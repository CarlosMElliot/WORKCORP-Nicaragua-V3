# WORKCORP Nicaragua — V4 | Industrial Luxury
An independent website redesign with cinematic, high-contrast industrial photography, oversized editorial type, a unique image for every service section, scroll-driven photo movement, restrained reveals and counters. V3 is preserved in the v3-archive branch.

## Run
Static HTML/CSS/JavaScript, no runtime dependencies. Run `python -m http.server 8000` or use GitHub Pages on main / root.
Five pages: Inicio, Nosotros, Soluciones, Blog, Contacto. Blog links open the existing corporate articles.

## Content and approval
- Brand logo and service imagery from https://workcorpnicaragua.com/ and its published services/About pages. New hero and fire suppression imagery are illustrative concepts, not depictions of verified WORKCORP sites or projects.
- Figures supplied for the redesign: 876+ projects, 15+ years, 35+ partners and 2,569+ clients. Attributed to WORKCORP; confirm before production. Brand names and credential titles appeared on the existing site; their relationships/certifications are not independently verified.
- The contact form prepares a mailto draft after validation. Nothing is submitted automatically, and no backend, tracking or personal-data storage is present. Verify business address, credentials, image rights, privacy needs and form endpoint before replacing the production site.
- Preview noindex is intentional. Remove only after approval; then add production canonical URLs, sitemap and final hosting security configuration.
- Respect reduced-motion preference, keyboard focus, lazy-loaded service images, static content without JS.

V4.1 restores the ten original FAQ topics and the About page's published 879+ connections figure, alongside the original 2,569+ customer figure. The “100% calidad” phrase is presented as a commitment, not an independently measured statistic. The four flagship services are linked directly from the homepage; the original official corporate PDF is linked from About, verified accessible at the time of the update.

V4.2: the FAQ uses a two-column editorial layout with ten keyboard-accessible native accordions. The journal now has three original local articles rather than links to the prior website; these are general introductory articles, not independently verified project case studies.

V4.3 replaces the eight textual brand labels with the exact brand image assets published on the original WORKCORP homepage. The user confirmed the partner relationships; FM-200 is presented as a technology, rather than a company. Logos are hosted locally, with color on hover and an accessible pause control; mobile and reduced-motion visitors get a manual horizontal scroll gallery.

V4.4: the journal adds three distinct generated conceptual photographs (not verified client projects), original workflow diagrams, topical icons, editorial cards and practical planning checklists. Diagrams are conceptual; they do not represent actual system configurations or verified performance data.

V4.5: replaced the external presentation link with the exact user-supplied 26-page premium presentation, hosted locally and available for download. The previous presentation is no longer linked.

V4.6: descriptive Spanish page metadata, service-focused headings and introduction, social preview metadata and Organization structured data. The preview remains intentionally noindex; review canonical domain, legacy URL mapping, sitemap and search console before publication. qa-responsive.html is an internal noindex test harness (exclude from production). Its tests check rendered iframe widths, document overflow, headings and mobile menu interactions; they do not substitute for real device/Safari or Core Web Vitals testing.

V4.7: a complete engineering portfolio with six local service landing pages, 18 expandable specification groups, direct quote links, seven credential entries and source-PDF evidence. All original supplied service topics are retained. The seven new conceptual visuals are AI-generated illustrations, not verified project photography. NFPA 101 is presented as code-related training, not an NFPA-issued certification. The PDF and website contact details differ; existing website contact details were retained pending clarification.

V4.9 — Conversion: free initial diagnostic (approved), both approved WhatsApp links, customer-outcome copy, industry applicability, integrated systems navigation, and project references from the supplied corporate presentation pp. 24–25. Project photography is extracted from that document; it represents the referenced locations, not verified installation close-ups. No metrics or testimonials are invented. Confirm publication rights, project scope, and final street address before production.

### Lead delivery activation (Vercel)
Set server-side environment variables `RESEND_API_KEY`, `LEAD_FROM_EMAIL` (verified sender/domain), and `LEAD_TO_EMAIL` (confirmed sales inbox), then redeploy. The function reports success only when the email provider accepts the message. Without these variables the browser explicitly offers an email draft and WhatsApp, never a fake submitted confirmation. No test emails were sent. Before production: enable durable rate-limiting or bot protection, test delivery with an authorized test address, and confirm privacy/retention requirements. The instance-local limiter is not a complete abuse-prevention mechanism.
The site emits non-PII events in `window.dataLayer`: diagnostic_cta_click, diagnostic_form_attempt, diagnostic_form_success, diagnostic_form_error, diagnostic_email_draft, whatsapp_click, phone_click, email_click, portfolio_open. No analytics platform receives them until a confirmed measurement property and compliant tracking configuration are integrated.

V5.0 — Strategy-led visual refinement. The exact preceding version is preserved on the GitHub branch `v4.9.1-archive` (commit `89754fb17c0348b46f0fb6131a611714a9d5d4e9`). The visual system uses local Latin-subset fonts (WC Engineering Sans, a renamed IBM Plex Sans Bold subset, and Inter regular/bold, with SIL OFL notices in assets/fonts). The homepage contains a keyboard-operable conceptual engineering explorer with six selectable system categories; it shows benefits and links, not live monitoring data. Customer project photography is unchanged and remains attributed to the corporate PDF. The project section uses a light editorial contrast; smaller heading scales and compact spacing prioritize content and enquiries. The full service catalogue, 18 accordions, case portfolio, FAQ, certifications, PDF, blog and both approved WhatsApp numbers are preserved. Analytics remains intentionally unconnected at the user's request. Direct lead delivery remains disabled until the authorized email provider configuration is set; the existing truthful mail-draft fallback and WhatsApp links are retained.

V5.1 — V5.0 archived in branch `v5.0-archive` (commit `8a31a88aceddae48318837a7a5c379862e3e0ce5`). Cinematic homepage refinement: stronger hero typography, more image visibility, compact outcome-led headline and a paired diagnostic/solutions action group. Internal page hierarchy, all service details, documented projects, responsive architecture explorer and lead flow remain unchanged.

V5.2 — Brand strategy refinement. V5.1 archived as `v5.1-archive` (commit `9c2079fc0dcea2e41d722a0d213afe63aefb1594`). Hero, typography, palette and six-system interactive explorer retained; the homepage now leads buyers through health, industry and business scenarios rather than repeating six service cards. The four flagship service links, six detailed landing pages, technical specifications, benefits, FAQ, certifications and journal remain available. Project cards link to individual portfolio entries, grouped by sector, with attributed PDF scope and related service/diagnostic links. No client outcome, savings, uptime or testimonials were invented. Sector links preselect an optional sector in the existing contact form; API validation and email draft fallback preserve that value. Analytics remains disconnected.

### Production handover (not yet deployed)
- After confirming the official domain, DNS migration, project/image rights, credentials, address, privacy and claims, generate a clean deployment folder: `python prepare-production.py /path/to/new-deploy-folder`. The output contains 15 indexable pages, canonical and OG URLs, sitemap.xml, robots.txt, known legacy redirects, baseline headers and the existing API; excludes the internal QA harness. Review the full legacy WordPress URL inventory and add any additional redirects, especially articles and inbound links. Test redirects and headers on the target host before DNS migration. The preview stays intentionally noindex.
- Activate and validate direct email delivery using the environment variables above, configure durable rate limiting, and send an authorized test after approval. Verify each WhatsApp route and the enquiry flow. No unsolicited messages sent.
- After production launch verify Google Search Console ownership, submit sitemap, check indexed pages and field Core Web Vitals. GA4 intentionally skipped; actual lead counts and marketing performance are not yet measured.

V5.3 — Mobile alignment polish. V5.2 preserved on `v5.2-archive`. Centered mobile editorial headings, introductory copy, proof figures, marketing cards, icons, and primary CTAs; preserved left alignment for technical lists, form labels, FAQs, evidence details and long-form articles. Removed visible illustrative-image captions from service pages and journal covers; accessible descriptive text and the distinction between illustrative and documented customer-project photography remain. Desktop cinematic composition preserved.

V5.4 — Mobile-first content density and conversion refinement. V5.3 archived on `v5.3-archive`. Replaced the conceptual multi-column dashboard with a single illustrative infrastructure visual and six direct service links (keyboard accessible, no JS dependency). Shortened hero copy, compacted proof statistics, sector rows, project gallery, benefits, logo grid and journal links. Featured service links remain in a native mobile disclosure, with all six service pages and 18 technical groups intact. The mobile catalogue and footer are compact; technical topics are accessible from each service detail page and footer navigation uses native details/summary. Desktop cinematic hero, branding, technical sections, documented project portfolio and contact flow retained. No new service claims or outcomes invented.

V5.5 — Physical iPhone screenshot feedback. V5.4 archived on `v5.4-archive`. Removed competing eyebrow text on mobile, replaced boxed specialty tiles with plain direct links, made industry routes single tap rows, presented one featured documented project and the complete portfolio link, simplified the mobile benefits and closing CTA, and folded secondary contact details into the footer disclosure. Both WhatsApp numbers and all service/project details remain available on the site; the desktop layout and brand hero are preserved. CSS and HTML use responsive presentation, no device-specific content scraping.

V5.5.1 — Fixed a responsive closing-CTA label specificity issue and reverted service detail CTA markup to its original single text label. The service pages no longer inherit competing text spans inside flex buttons.

### V6.0 — Signature visual language
Previous version preserved in GitHub `v5.5.1-archive`. Graphite and mineral paper replace the continuous blue-black surfaces; electric blue is reserved for primary interaction. A diagonal image cut borrows the visual geometry of the WORKCORP wordmark. Editorial split hero, unboxed solution navigation, authentic corporate portfolio cases moved immediately after solutions, and consistent typographic emphasis without blue sentence fragments. Existing illustrative media retained (not represented as actual client installations); project photography comes from the supplied corporate portfolio. Full services, credentials, and contact paths unchanged.

### V6.1 — Typography system
V6.0 archived in `v6.0-archive`. Shared fluid type tokens unify IBM Plex Sans Bold headings and Inter body type across the 15 public pages. Primary mobile copy is 16 CSS px, with smaller captions and navigation by design. Headline tracking and leading are gentler, titles use balanced wrapping where supported, and technical descriptions remain fully available. No content or contact-flow changes.

### V6.2 — card baselines and action-label polish
V6.1 archived on `v6.1-archive`. Closing diagnostic button now inherits the same action font rather than the enlarged decorative span styling. Project details separate Enfoque and Alcance del proyecto labels from 16px left-aligned body copy; existing documented project scope is unchanged. Row subgrids synchronize project headings, descriptions, links, CTA and sources on multi-column layouts, and align other service, credential, sector and journal cards. A flex fallback preserves full text on older browsers. Footer columns use common top alignment; preview wording removed from visible footer (preview metadata remains noindex).

### V6.3 — Credential issuer logos
V6.2 archived on `v6.2-archive`. Replaced generic certificate icons with issuer marks extracted from page 23 of the supplied corporate portfolio, reusing the Hikvision asset for its two distinct credentials. Open Ingeniería is the documented NFPA 101 course provider; the course is not represented as an NFPA-issued certification. Preserved the credential wording, evidence link, aligned responsive grid and original mark proportions. Credential currency remains subject to verification.

### V6.4 — centered mobile identity
V6.3 preserved in `v6.3-archive`. At phone widths the homepage hero has only the authentic centered WORKCORP logo, existing headline and subheadline on a dark photographic backdrop; the sticky header retains the diagnostic CTA and navigation. Centered promotional headings, copy, credential logos, standalone project and journal introductions, and key actions. Retained left alignment for technical descriptions/lists, contact forms, FAQ questions and compact navigation rows. Desktop presentation and content remain unchanged.

### V6.5 — seamless mobile homepage
V6.4 archived in `v6.4-archive`. On phone widths the homepage no longer has a separate header bar, duplicate brand logo, or diagnostic button. A single floating, keyboard-accessible hamburger overlays the hero with its existing menu, including a direct free diagnostic link. The menu stays accessible when scrolling. Desktop and internal page navigation remain unchanged.

### V6.6 — complete mobile center alignment
V6.5 archived as `v6.5-archive`. Unified mobile centering for all page copy, article prose, buttons, labels, FAQs, certification and service cards, case-study details, diagrams, checklist icons and contact content. Input values remain left-aligned for typing; expansion and navigation affordances remain at the edge where useful. The homepage menu now sits only over the hero rather than overlapping content as visitors scroll. Fixed the missing space in “Hablemos con claridad.” Extended the internal viewport QA to test computed text alignment and geometric centering of critical CTA buttons and illustrated credential/diagram icons, in addition to overflow and menu checks.

### V6.7 — immersive desktop hero
V6.6 archived in `v6.6-archive`. Desktop homepage now opens on a full-bleed data-center image with a dark contrast gradient, integrated transparent navigation, two-line outcome-led headline, concise service wording and one primary lead CTA. A single, brief decorative light pass respects reduced motion. The centered phone hero preserves its previous headline, supporting copy, logo, hamburger and alignment. All other pages retain the existing visual system.

### V6.8 — cinematic engineering identity
V6.7 preserved in `v6.7-archive`. Homepage hero alone now features a distinctly angled visual field, short business-continuity message and three selectable conceptual editorial photographs (connectivity, energy, security). The images are illustrative, AI-generated, and not evidence of WORKCORP staff or completed projects; documented projects remain separate. Image changes are user-triggered, not autoplayed; non-primary images load on demand. Reduced-motion settings disable transitions. Phone widths retain the centered logo, concise headline and supporting line, with hamburger-only navigation. Other page content and navigation are unchanged.

### V6.9 — authentic editorial refinement
V6.8 preserved in `v6.8-archive`. Homepage uses the existing data-center and cabling photos sourced from the legacy WORKCORP site rather than generated hero imagery. The origin of those photographs as WORKCORP employees or installation sites is not independently verified. The hero uses one statement, one CTA, an angular blue mark derived from the logo's geometry and a single photographic composition. Removed the scene selector; the centered mobile logo, hamburger and concise copy remain. Moved documented projects above services, with a larger lead story and two supporting stories at desktop widths. Replaced the generated overview with the legacy cabling image and simplified the benefits section to typographic content. All project scope, linked sources, navigation, service details and conversion paths remain intact.

### V6.10 — early credibility
V6.9.1 archived as `v6.9.1-archive`. Moved the existing brand and credential ecosystem directly below the homepage hero, ahead of published metrics and documented work. All logos, motion controls, accessibility and credential links are unchanged. The user selected a brand-first direction: a prominent original WORKCORP logo, original abstract engineering artwork inspired by machined blue and silver metal, concise positioning and a single desktop CTA. The artwork is a generated brand illustration, not a real installation. Mobile keeps the centered composition and hamburger-only navigation.

### V6.11 — integrated engineering animated icons
V6.10 archived in `v6.10-archive`. Replaced the homepage integrated-engineering photograph and service rows with six large orbital service icons and short clickable labels. Decorative rings and icon motion run once on entry, under five seconds including staggering, respect reduced motion and do not represent statistics or service reliability. Six columns on large desktop, three on tablet, two on phones. Service navigation and portfolio CTA remain functional; no other visible section is modified.

### V6.12 — ambient orbital motion and hero proof
V6.11 archived as `v6.11-archive`. Six engineering symbols now float continuously and their rings orbit independently while in view; they pause offscreen, in a background tab, on the user's pause control, or when reduced motion is requested. No fabricated performance data. Hero retains its brand artwork and headline, adds the published 15+ years of experience in Nicaragua and clarifies design, installation and support. All other content remains unchanged.

### V6.13 — About page editorial refresh
V6.12 archived in `v6.12-archive`. About page only: customer-oriented UX copy, published experience figures and explicitly attributed Hospital Militar portfolio example, mission/vision and values in a light editorial section, three practical client-focused objectives, corporate PDF cover and download, ten shorter FAQ entries ordered by purchase intent. The old 100% quality metric was replaced with a qualitative commitment to quality rather than a performance guarantee. Existing paths, anchor IDs, PDF, credentials, social links, and contact funnel retained. The hospital photograph is reused intentionally as documented proof, not decoration; no new client or employee imagery invented.

### V6.13.2 — About page typography and spacing
V6.13.1 archived in `v6.13.1-archive`. Introduced an About-specific type scale using existing brand fonts: prominent mission/vision names, larger values and method headings, consistent 17–18px desktop body text and 17px mobile body text (compact captions retained). Expanded gaps, section padding and CTA spacing; values use two columns on tablets and phones. No changes to content, navigation or the homepage.

### V6.14 — image-led services and documented projects
V6.13.2 archived in `v6.13.2-archive`. Removed the two homepage motion controls by showing all eight brand logos in a static grid and limiting orbit motion to a single 4.8-second maximum entrance, honoring reduced motion. Services now use six image-led links with concise topics and all existing specialty landing pages; credential descriptions, issuer marks and portfolio evidence retained. Projects use editorial rows with source photos, precise documented scope, associated solution, direct enquiry and PDF evidence; preserve existing links and project IDs. The service and project images use existing site assets, not new claimed installations. All changes scoped to the two overview pages and homepage motion controls.

### V6.14.1 — restore monochromatic flowing brand marks
V6.14 archived in `v6.14-archive`. Restored the original monochromatic seamless logo marquee on desktop, honoring reduced motion. The logo strip itself acts as a keyboard- and pointer-operable pause/resume control without persistent pause label or icon; movement pauses on hover/focus and when offscreen. Compact mobile grid remains monochrome. Service icons keep the brief animated entrance and now also float/orbit on hover. No other design or content changed.

### V6.14.2 — mobile navigation and centered CTAs
V6.14.1 retained as a rollback point. Removed the header diagnosis button at phone widths across all public pages; the diagnosis action remains inside the hamburger menu and within the page. Centered the actual CTA button boxes (including the editorial project portfolio) without changing their copy, tap targets or desktop layout.

### V6.14.3 — portfolio photographs, glass navigation, contact
Archived V6.14.2. Project overview uses the original JPEG photographs extracted directly from portfolio pages 24–25, without resampling or generative reconstruction; the hospital panoramas are stacked at native aspect ratio. The desktop homepage has a fixed translucent header on scroll, preserving its initial hero overlay. The contact page now uses a focused diagnostic offer, two explicitly labeled WhatsApp links, a high-contrast contact form and a separate contact/location band. Form field names, API and honest email fallback are preserved.

### V6.14.4 — refined mobile contact hierarchy
V6.14.3 archived. Normalized WhatsApp number type to the action scale (15px on phones, 16px on desktop) rather than the inherited arrow scale. On phones, each diagnostic step has a centered compact number above its text. Desktop step layout and all contact links and form behavior retained.

### V6.14.5 — consistent desktop contact hierarchy
Archived V6.14.4. Balanced the desktop contact display heading and lead, set phone labels to the normal action scale, unified the number markers with mobile, and arranged diagnostic steps in three equal columns when space permits. Mobile remains unchanged.

### V6.14.6 — stacked desktop diagnostic steps
Archived V6.14.5. On desktop, three horizontal number-and-description rows are stacked vertically with consistent left alignment and spacing. The mobile number-above-copy layout and all other refinements remain unchanged.

### V6.14.7 — centered mobile About project caption
Archived V6.14.6. The featured hospital project caption uses a full-width single grid column, keeping its title, description and project link on the same center axis as the photograph. Desktop and statistics remain unchanged.

### V6.14.8 — unified desktop navigation
Archived V6.14.7. The home page now inherits the exact shared desktop header design, with matching logo, link positions, CTA, height, translucency and progress indicator. Its existing fixed positioning and hero content remain; the mobile home keeps its hamburger-only header.

### V6.14.9 — original campaign navbar across desktop
Archived V6.14.8. Restored the former hero navbar (left-aligned links, outlined diagnosis action, no separate header logo) and applied it to all desktop pages. Home keeps its overlay and compact scroll state; interior pages use a stable translucent sticky header. Existing mobile layouts are unchanged.

### V6.15.0 — mobile diagnostic step hierarchy
Archived V6.14.9. Mobile contact step numbers now use equal 36px circles and 16px tabular numerals, matching the step text scale, with consistent centered spacing. Desktop layout remains unchanged.

### V6.15.1 — compact mobile diagnostic pictograms
Archived V6.15.0. The mobile diagnosis block now displays three equally spaced engineering-style icons with concise titles and descriptions. Desktop retains the original ordered steps, wording and layout.

### V6.15.2 — contact typography and shared process iconography
Archived V6.15.1. Desktop contact display heading is capped at 64px, the lead at 18px, and section headings are 22px. Balanced section spacing and extended the three diagnostic pictograms to desktop; compact icon rows on intermediate widths. Existing mobile layout, WhatsApp links and form are preserved.

### V6.15.3 — spacious desktop diagnostic rows
Archived V6.15.2. Desktop diagnostic steps are vertically stacked icon-led rows with 64px icons, 19px titles, 16px descriptions and subtle separators; tablets use a compact version. The three-column mobile design and all contact functions are unchanged.

### V6.16.0 — interior page motion
Archived V6.15.3. Added short, one-time viewport-triggered entrance motion to About, Solutions, Projects and Contact: subtle rises on text and content, photographic scale-settle and diagnostic icon accents. No layout shifts, looping motion, hidden content or animated form controls; respects reduced-motion and settles immediately on focus. Other pages are unchanged.

### V6.16.1 — original brand colors on hover
Archived V6.16.0. Homepage brand logos remain grayscale by default and individually reveal their source colors on hover. The marquee still pauses on hover and retains click and keyboard pause/resume. Mobile and reduced-motion layouts are preserved.

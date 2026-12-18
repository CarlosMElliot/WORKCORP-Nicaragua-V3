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

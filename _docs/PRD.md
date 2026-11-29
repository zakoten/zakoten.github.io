# Portfolio Redesign — PRD

Owner: Giancarlo De Matteis · Site: https://giancarlodematteis.com · Repo: github.com/zakoten/zakoten.github.io
Status: redesign from scratch. Read `HANDOFF.md` (in this same folder) for the current state, deploy flow and gotchas before building.

## 1. Goal
Rebuild Giancarlo's personal portfolio from scratch. The current version works and is live but does not feel distinctive enough and does not fully reflect who he is now. The new site must (a) follow modern portfolio and web best practices rigorously, and (b) reposition him as a designer who also ships real software, not only a visual/UX designer. Keep the hosting, domain and the real content; everything else is open.

## 2. Audience
Primary: hiring managers, design leads and recruiters for full-remote Product / Interaction / Gamification / UX roles (EU, or US-timezone-overlap). They skim fast on desktop and mobile, click one or two case studies, and decide in under a minute whether to keep reading. Secondary: peers and collaborators.

## 3. Who Giancarlo is (positioning)
Product Designer, Engagement & AI-assisted design. 3+ years. Core expertise: motivation — gamification and self-determination theory applied to retention loops. Interaction & Gamification Designer at ELIS Innovation Hub (owns OneSquare, a web+mobile platform). AI-native: uses Claude Code and AI-assisted coding to turn ideas into working prototypes and MVPs, choosing between Figma and code depending on what needs testing. Published researcher (3 papers, incl. GALA 2026). Based in Rome (CET), second BSc in Computer Engineering & AI in progress alongside work. Full profile in the repo-committed CV data and in `HANDOFF.md`.

## 4. The positioning shift (most important change)
The current site reads as a designer's portfolio. The new one must prove he can design AND build. Treat "designer who ships" as the spine of the site. Concretely:
- Give real, built software first-class space: live demos, the actual product, the tech stack, and links to the running app / repo where they exist. Examples to feature (verify each with Giancarlo before publishing a live link): StudyQuest (gamified study web app, React/Supabase/AI — currently being rebuilt, so treat its status honestly), Fresco (personal meal-plan + grocery web app), the anonymized "Operators Academy" rapid-prototype landing (built as a <6h challenge, already shipped at /rapid-prototype/), the game-jam games (itch.io), and other build work he confirms.
- For each build piece, make the engineering legible: what problem, what he built, the stack, what's live, what he'd do next. Not just a screenshot.
- Keep the design craft (case studies, systems thinking, research) strong — it is still the lead skill — but frame him as someone who closes the loop from design to working product.
- Do NOT overclaim. Status must be honest (shipped vs prototype vs being rebuilt). No invented metrics. See `HANDOFF.md` for his voice rules.

## 5. Must-keep
Infrastructure (do not break):
- Static site on GitHub Pages, served from the `main` branch root of `zakoten/zakoten.github.io`.
- Custom domain `giancarlodematteis.com` via the repo `CNAME` file; HTTPS enforced. Do not remove or rename `CNAME`.
- The CV must stay downloadable in Italian and English from the site.
- The `/rapid-prototype/` subpage (anonymized "Operators Academy" landing) must keep working at that path, or be intentionally migrated with its link updated everywhere.

Content (carry over, can be re-told):
- Selected work: OneSquare (ELIS) and the gamified learning / MOOCs work (Link Campus). These are the deepest case studies.
- Build / app work (see section 4) given new prominence.
- Writing & research: three publications, each with co-authors and a working link/DOI (exact data in `HANDOFF.md`). Keep co-authors and links.
- Pixel art (he is a pixel artist) — keep a curated gallery; the current animated sprite approach is optional to carry over.
- Contact, CV (IT + EN), and the "elsewhere" links (LinkedIn, ORCID, portfolio).

## 6. Design requirements (best practices, non-negotiable)
- Accessibility: semantic HTML, real landmarks, alt text, visible focus states, keyboard navigable, color contrast AA+, respects `prefers-reduced-motion`, a skip link.
- Performance: fast first paint, no layout shift (reserve media dimensions), lazy-load below-the-fold media, keep total page weight reasonable (the current single file is ~865 KB, largely from inline base64 — do better). Lighthouse-minded.
- Responsive: designed mobile-first, correct at phone width with a 16px side gutter and no horizontal scroll, up through large desktop.
- Hierarchy & story: one clear hero value proposition; case studies that lead with the outcome then show the work; scannable, with a strong typographic system.
- Dark and light modes both supported and both deliberately designed (current default is dark).
- Motion used sparingly and purposefully; never janky; always reduced-motion safe.
- SEO/meta: title, description, Open Graph / Twitter card image, favicon, sensible headings.

## 7. Technical requirements
- Plain static site (HTML/CSS/JS). A light build step or a framework (e.g. Astro, 11ty, Vite) is allowed IF the output still deploys as static files to GitHub Pages from the repo root and the domain/CNAME keep working. Discuss the trade-off with Giancarlo before adding a framework; a clean hand-written multi-file static site is a perfectly good default.
- Prefer a maintainable structure over one giant file: separate CSS/JS, real image/PDF asset files instead of inline base64. The CV should be real PDF files in the repo (e.g. `/cv/CV_Giancarlo_De_Matteis_IT.pdf` and `_EN.pdf`) linked for download, not base64 embedded.
- Fonts: load from allowed CDNs (Google Fonts, Fontshare) or self-host. Cabinet Grotesk has been the display face and he likes it; the type system is open to revisit.
- Keep the repo deployable with the existing flow (see `HANDOFF.md`): commit to `main`, push, GitHub Pages redeploys.

## 8. Non-goals / avoid
- Do not turn the GitHub profile `zakoten` into something it isn't: the site is under his real name, but `zakoten` is also his personal/gaming handle. Don't add content that gratuitously ties the gaming identity into the professional site.
- No fake testimonials, no invented metrics, no copy that reads as obviously AI-generated, no em dashes in prose (see voice rules in `HANDOFF.md`).
- Don't submit or wire up anything that sends data on his behalf.
- Don't drop the publications' co-authors or the working links.

## 9. Open questions to resolve with Giancarlo in the redesign session
- Visual direction: he could not name a precise dislike. Explore 2–3 distinct directions (e.g. clean editorial, bold/expressive, systems/engineering-flavored) and let him pick. The current "Tropical Punch" palette and dark-default are open to change.
- Which build/app projects get live links, and the honest status of each (StudyQuest rebuild state, Fresco, others).
- Single-page vs multi-page (dedicated case-study pages vs long scroll).
- Framework vs hand-rolled static (section 7).
- Whether to keep the pixel-art section and the animated sprites.

## 10. Success criteria
- A hiring manager understands in ~15 seconds that Giancarlo is a product designer who also ships working software.
- At least two deep case studies and at least two live/built products are reachable in one click, each with honest status and stack.
- Passes an accessibility and performance review (see section 6); correct on phone and desktop; dark and light both polished.
- CV (IT + EN) downloads work; publications show co-authors and links; `/rapid-prototype/` still works; custom domain + HTTPS intact.
- Copy sounds like Giancarlo, not like a template or an AI.

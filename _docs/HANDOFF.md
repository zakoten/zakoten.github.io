# Portfolio — Handoff / Current State

Read this with `PRD.md`. This file is the operational truth: where things live, how deploy works, what the current site contains, and the traps. Nothing here is a design constraint except the "Must-keep" items in `PRD.md` and the voice rules below.

## Where it lives
- Repo: `github.com/zakoten/zakoten.github.io` (GitHub user-site repo; the `zakoten` account is Giancarlo's personal/gaming handle).
- Live: `https://giancarlodematteis.com` (also `www`). Served by GitHub Pages from the `main` branch root.
- Custom domain: set by the repo `CNAME` file (contains `giancarlodematteis.com`). HTTPS is enforced in the Pages settings. Do not delete/rename `CNAME` or the domain breaks.
- DNS (Namecheap): apex A records → GitHub Pages IPs `185.199.108.153` / `.109` / `.110` / `.111`; `www` CNAME → `zakoten.github.io`. Already configured and propagated. No change needed unless migrating hosts.
- Local clone on Giancarlo's Windows PC: `C:\Users\gianc\Documents\zakoten.github.io`.

## How to deploy (important, non-obvious)
- GitHub Pages auto-builds on every push to `main`. A push triggers "pages build and deployment"; the site updates in under a minute. Hard-refresh (Ctrl+F5) to beat CDN cache.
- Pushing from an automated/headless shell FAILS: the environment that mounts the repo has no GitHub credentials (`could not read Username for 'https://github.com'`). The working method all session has been: commit locally (git CLI or GitHub Desktop), then click **Push origin** in **GitHub Desktop**, which has the saved login.
- The mounted-folder git has a lock-file trap: on that mount, git cannot delete its own `.lock`/temp files unless file-deletion was granted, so `commit`/`pull` leave `.git/HEAD.lock`, `config.lock`, `index.lock` behind and the NEXT git command fails with "File exists" / "cannot lock ref". Fix: remove those `.lock` files before/after committing (or do commits via GitHub Desktop, which handles it). If working through the Cowork device bridge, request delete permission for the folder first.
- Commit author used this session: name `zakoten`, email `giancarlodematteis98@gmail.com`.

## Current tech & structure (what you're replacing)
- A single `index.html` of ~865 KB (!), everything inline: CSS in a `<style>`, JS in `<script>`, images and the two CV PDFs embedded as base64, pixel-art sprite sheets/GIFs embedded too. This is the main thing to improve: split files, use real assets.
- One subpage: `rapid-prototype/index.html` — a self-contained anonymized landing ("Operators Academy"), built as a sub-6-hour prototype challenge. Linked from the main page as a live prototype. Keep the path working.
- Fonts: Google Fonts `IBM Plex Sans` (body) + `IBM Plex Mono` (labels), Fontshare `Cabinet Grotesk` (display/headings).
- Palette "Tropical Punch", two themes via `data-theme` + `prefers-color-scheme`:
  - Dark (default): bg `#1A1A1C`, ink `#F2F2F3`, muted `#A2A2A9`, accent `#ffca3a` (yellow).
  - Light: bg `#F6F6F7`, ink `#1A1A1C`, muted `#5C5C64`, line `#E2E2E6`, accent `#E23C43` (red).
  Palette is open to change in the redesign.
- CV download: buttons decode base64 (embedded in JS) into a Blob and download `CV_Giancarlo_De_Matteis_IT.pdf` / `_EN.pdf`. In the redesign, publish the CVs as real PDF files in the repo instead.

## Current sections (content to carry, re-tell as you like)
1. Hero — asymmetric, montage of three real-work screenshots.
2. Selected work — two deep case studies: OneSquare (ELIS) and Gamified learning / MOOCs (Link Campus), visual-on-top layout.
3. Rapid prototyping — three tracks: Websites (the Operators Academy prototype → `/rapid-prototype/`; StudyQuest marked "being rebuilt", link removed for now), Video games (Il Condominio → itch.io `crowleyy98/il-condominio`; Hold My Hand If I Get Scared → itch.io `mvrek/hold-my-hand-if-i-get-scared`), Pixel art (curated board of his own pixel art, some animated via CSS sprite-sheet / GIF).
4. Recognition — one line: work delivered with ELIS Innovation Hub, Link Campus University and Lazio Innova, with a collaborative piece exhibited at the Venice Biennale 2025.
5. Also / More — secondary items.
6. Designing with AI — his AI-native method.
7. Writing & research — three publications (data below) each with co-authors and a clickable link/DOI, plus his MA thesis.
8. About.
9. Off the clock — currently HIDDEN via CSS (`#passions{display:none}`), not deleted.
10. Contact + footer in three groups: Contact (email, "Based in Rome, Italy · CET"), CV (IT + EN downloads), Elsewhere (LinkedIn, ORCID).

## Publications (exact — keep co-authors and links)
- "Beyond One-Size-Fits-All: A Systematic Literature Review of Adaptive Gamification Strategies and Frameworks in the Age of AI" — B. Botte, G. Marinensi, **G. De Matteis**, S. Bakkes, H. Aarts, R. Veltkamp — Games and Learning Alliance (GALA) 2026. Link: https://www.researchgate.net/publication/417480859
- "From Theory to Practice: A Systematic Literature Review of Gamified Flipped Learning in Higher Education" — G. Marinensi, M. Di Lallo, **G. De Matteis**, R. Pizolli, M. Romero Carbonell — Italian Journal of Educational Technology, 32(3), 2024. DOI: https://doi.org/10.17471/2499-4324/1355
- "L'innovazione dei Servizi Pubblici attraverso l'Intelligenza Artificiale" — A. Opromolla, L. Parisi, **G. De Matteis**, R. Pizolli, L. Trodini — Mediascapes Journal, 23(1), 2024. Link: https://rosa.uniroma1.it/rosa03/mediascapes/article/view/18564
- MA thesis: "Adaptive Gamification: A systematic literature review" — Interaction Design, Link Campus University (sole author, no DOI).

## Build / app work to feature (verify status with Giancarlo before any live link)
- StudyQuest — gamified study web app (React, Supabase, AI features: XP, badges, missions, social, multilingual). Was deployed on Vercel; now being rebuilt from scratch. State it honestly as in-rebuild.
- Fresco — personal meal-plan + grocery-list web app; built in Cursor; was running at `fresco.apps.grok.bot`. Confirm current status.
- Operators Academy — the `/rapid-prototype/` landing, already live, built as a <6h challenge, fully anonymized (no client identity).
- Game-jam games — Il Condominio, Hold My Hand If I Get Scared (itch.io links above).
- These are the evidence for the "designer who ships" positioning in `PRD.md`.

## Assets
- CV content and a known-good 2-page CV design (light theme: Cabinet Grotesk, red accent, two-column, photo in the IT version only) were produced this session; the real PDFs exist in the local `Documents/Claude outputs` folder and were base64-embedded in `index.html`. Rebuild the CVs as real files in the repo.
- Giancarlo's headshot exists on his PC (`Desktop/personal/Giancarlo De Matteis.jpg`); the IT CV uses a centered head-and-shoulders crop. The EN CV has no photo (international convention).
- Pixel art source images were provided during the build (hat man, alien/glasses idle, cowgirl/TA, twin princess, snowflake, sunflower, UFO, etc.).

## Voice & preferences (apply to all copy)
- Writes his own content; uses Claude for refinement and execution, not open-ended generation. When editing his words, change only what's asked and keep his wording.
- Direct and structured, warm but not stiff.
- Dislikes em dashes (—) in prose written for him. Wants copy that does not read as obviously AI-written (without hiding that AI was used).
- Honest framing always: real status, no invented metrics, no fake praise.
- He speaks Italian; converse in Italian. Site copy has been English-leaning with Italian project names; confirm the site's language(s) with him.

## Known issues / why we're redesigning
- Giancarlo can't name one precise dislike, but: the site should follow best practices more rigorously, and it should demonstrate his app-development ability, not only design. (This is the core of `PRD.md`.)
- Technically: the ~865 KB single file with inline base64 is heavy and hard to maintain. Split it, use real assets, mind performance and accessibility.

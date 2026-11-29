# Prompt to paste into a fresh Claude Code chat

Copy everything between the lines.

---

I want to redesign my personal portfolio from scratch. You are starting fresh, but there is a lot of prior context I want you to load before doing anything.

My portfolio lives in the GitHub repo `github.com/zakoten/zakoten.github.io`, live at `https://giancarlodematteis.com`. On this machine it's cloned at `C:\Users\gianc\Documents\zakoten.github.io` (if it isn't there or you can't reach it, tell me and I'll point you to it or clone it).

First, before writing any code or proposing anything:
1. Read the whole current repo so you understand what exists today: `index.html`, `rapid-prototype/index.html`, `CNAME`, and the two docs in `docs/` — `docs/PRD.md` and `docs/HANDOFF.md`. Those two docs were written specifically to brief you: the PRD is what to build and why, the HANDOFF is the current state, the exact content/data, the deploy flow and the traps. Read them fully.
2. Then give me back, in a few sentences, your understanding of: who I am and how we're repositioning me, what must be kept, and what's open. Don't start building until I confirm you've got it.

The goal, in short (the PRD has the detail):
- Rebuild from scratch, following modern portfolio and web best practices rigorously (accessibility, performance, responsive, clear hierarchy, strong case-study storytelling, dark + light both polished, good meta/SEO).
- Reposition me as a designer who also ships real software, not only a visual/UX designer. Give my built apps and prototypes real, first-class space (live demos, stacks, links), with honest status. The design craft stays the lead skill, but the site must prove I close the loop from design to working product.
- Keep the hosting and the real content: static site on GitHub Pages, custom domain via the `CNAME` file with HTTPS, the CV downloadable in Italian and English, the `/rapid-prototype/` page working, and the publications with their co-authors and links.

How I want you to work with me:
- Talk to me in Italian.
- I couldn't name one precise thing I dislike about the current site, so treat the visual direction as open. Explore 2 to 3 distinct directions and let me choose before you commit to one. Don't just rebuild what's there.
- Before adding a framework or a build step, check with me; a clean hand-written multi-file static site is a fine default, but the output must still deploy as static files to GitHub Pages from the repo root with the domain intact.
- Improve the technical health: the current site is one ~865 KB `index.html` with inline base64 for images and the CV PDFs. Split files, use real asset files, publish the CVs as real PDFs in the repo, mind page weight and layout shift.
- Honesty rules for all copy: real status only (some projects are prototypes or being rebuilt — the HANDOFF says which), no invented metrics, no fake testimonials, no copy that reads as obviously AI-written, and no em dashes in prose. When a project's status or a live link is uncertain, ask me before publishing it.
- Work iteratively and show me progress. Don't do one giant silent rewrite.

Deploy (from the HANDOFF, so you don't get stuck):
- Pushing from a headless shell fails (no saved GitHub credentials). Commit locally, then I (or you driving GitHub Desktop) click "Push origin" in GitHub Desktop, which has my login. GitHub Pages redeploys in under a minute.
- The mounted repo leaves git `.lock` files behind that break the next git command; clear `.git/*.lock` after commits, or commit via GitHub Desktop.
- Never delete or rename `CNAME`.

Start now by reading the repo and `docs/PRD.md` + `docs/HANDOFF.md`, then tell me your understanding and ask me the open questions before building.

---

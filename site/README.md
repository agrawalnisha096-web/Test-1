# mostagroup.com site prototype

- `src/build.py`: all page copy and templates. Run `python3 site/src/build.py` to rebuild `dist/`.
- `src/assets/site.css`, `src/assets/site.js`: the one stylesheet and script every page uses.
- `dist/`: the built pages (26). Preview: `cd site/dist && python3 -m http.server 8000`, then open http://localhost:8000.
- Settings at the top of `build.py`: phone, email, reply time, and `PREVIEW` (noindex on every page while true).
- Yellow tags show facts still needed from Dominic. Pages with a yellow banner are drafts.
- The form validates and records attribution but does not send yet; in WordPress the form plugin sends it.
- Plan: `plan/00-site-plan.md`, `plan/01-build-order.md`. Copy source: `copy/`.

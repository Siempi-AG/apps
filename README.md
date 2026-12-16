# apps

Privacy policy and support pages for Siempi AG's apps, moved out of Notion in Dec 2026 (siempi-ops#177).

Live at https://siempi-ag.github.io/apps/ (GitHub Pages, served from `main:/docs`).

- Edit `src/<app>.md` (or `style.css`), run `python3 build.py`, commit `docs/` with the source, push. Pages redeploys in about a minute.
- Each app has one URL, e.g. https://siempi-ag.github.io/apps/vaultly/. On pages with both parts, `#support` and `#privacy-policy` jump to the section.
- Local preview: `python3 -m http.server 4340 --directory docs`.

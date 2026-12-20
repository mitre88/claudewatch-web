# Guides, tips and news

- Guides: `content/en/<name>.md` and `content/es/<name>.md`, same `key` in both.
- News: `content/<lang>/news/YYYY-MM-DD-name.md`, one file per item, in both languages. Every item needs a `source`.
- Build: `python3 tools/build.py` (no dependencies). It writes the pages, `/es/`, `/fr/`, the sitemap, RSS and `llms.txt`.
- Check: `python3 tools/check.py`.
- Share images: `python3 tools/og.py` after adding or renaming a page (needs Pillow on macOS).

Edit `index.html` and `landing-i18n.js` for the landing. `/es/index.html`, `/fr/index.html` and everything under `guides/`, `news/` and `es/` are generated, so don't edit them by hand.

When Claude Code changes, update `CHECKED` in `build.py` and the `updated` date of the guides you reviewed.

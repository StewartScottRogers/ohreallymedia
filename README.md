# Oh Really Media site

Plain static site. No .NET, no build output, no DLLs. The only tool is Python 3 (standard library) to regenerate pages.

- **Preview:** `python -m http.server 8000 -d site`, then open http://localhost:8000
- **Rebrand:** edit `site/theme.css` only (colours, fonts, radius, width).
- **Add a book:** add an entry to `site/catalog.json`, put its cover in `site/assets/`, run `python build.py`.
- **Publish:** the contents of `site/` are the site. Host them on GitHub Pages.

Design note: the layout uses generic web patterns only. No third-party logos, names, colours or artwork.

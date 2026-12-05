# solarlabel.top

Static site, built by `tools/build.py` (Python 3, no dependencies). GitHub Pages serves the generated HTML from the repo root.

## Daily update
1. Copy `content/learn/_template.md` to `content/learn/<url-slug>.md`, write, set `draft: false` (or remove the line).
2. To refresh an existing guide, edit it and change `updated:`.
3. Run `python3 tools/build.py` — rebuilds all pages, sitemap.xml, learn/feed.xml, llms.txt.
4. Preview: `python3 -m http.server 8765` → http://localhost:8765

## Settings
`tools/siteconf.py`: contact details, kits, FAQ, factory figures, GA4 / Google Ads / Search Console IDs.
Do not edit generated .html by hand; edit the generator and rebuild.

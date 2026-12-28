# mmuthanna.me

Home page, CV and portfolio in 16 languages. Static, served by GitHub Pages.

- `src/content/*.json`: CV texts. `src/ui.py`: words of the home and portfolio pages, and the campaign figures.
- `python3 src/build.py` writes all pages, `sitemap.xml` and `404.html`. Do not edit the html files by hand.
- `node src/og.js` redraws the share images.
- The landing page is always the front page. The site is about content creation and marketing.
- `/cv/#content`, `/cv/#marketing`, `/portfolio/#content`, `/portfolio/#marketing` open one line of work only.

- The CV shows every text of `src/content/*.json`, open and in full. Never shorten it or leave anything out.
- UGC is not his field: never write it on the site.

Skills and tools in the CV open and close by group (his request, 28 December 2026), with the count beside each title; the PDF always prints them all. Work history stays open.

Tools in the CV: `TOOLS` in `src/build.py`, drawn with logos from `src/art/tools.json` (Simple Icons, CC0; LobeHub icons, MIT). The list comes from his own CVs and notes in Drive. Never shorten it (his request, 28 December 2026).

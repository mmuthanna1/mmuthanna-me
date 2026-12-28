# mmuthanna.me

Home page, CV and portfolio in 16 languages. Static, served by GitHub Pages.

- `src/content/*.json`: CV texts. `src/ui.py`: words of the home and portfolio pages, and the campaign figures.
- `python3 src/build.py` writes all pages, `sitemap.xml` and `404.html`. Do not edit the html files by hand.
- `node src/og.js` redraws the share images.
- `/cv/#marketing`, `/cv/#systems`, `/portfolio/#marketing`, `/portfolio/#systems` open one line of work only.

# Kaamplete website

Plain HTML, served by GitHub Pages from the root of `main`. The pages are generated from `source/`.

- Articles: `source/posts/*.md`. Services: `source/services.py` , `source/pages.py` and `source/industries.py`. Other pages and menus: `source/build.py`.
- Look: `source/base.css` and `source/extra.css`. Behaviour: `source/site.js` and `source/demo.js`.
- Illustrations: `source/covers.py`. `share.jpg` in each article folder and `og.png` are the link preview pictures. New articles use `source/art.py`: an `art:` line in the post names a layout and its objects. Posts take a `date:` line. A new article needs its own `share.jpg` (1200x630, cropped from `cover.svg`).

Rebuild after a change: `pip install markdown && python3 source/build.py`

Contact form: put a Web3Forms access key in `FORM_KEY` in `source/build.py` and rebuild. While it is empty, the form opens the visitor's email app.

The site is served at https://kaamplete.in/ (`CNAME` file; DNS at Hostinger). Moving to another domain: change `CNAME` and `BASE` and `ROOT` at the top of `source/build.py`, rebuild, and set the domain in the repository's Pages settings.

Google Analytics: the measurement ID is `GA` in `source/build.py`. It loads only after a visitor presses Allow. The privacy page describes it, so change both together.

The Inter font is served from this site under the SIL Open Font License (`source/inter-LICENSE.txt`).

# Kaamplete website

Plain HTML, served by GitHub Pages from the root of `main`. The pages are generated from `source/`.

- Articles: `source/posts/*.md`. Services: `source/services.py` , `source/pages.py` and `source/industries.py`. Other pages and menus: `source/build.py`.
- Look: `source/base.css` and `source/extra.css`. Behaviour: `source/site.js` and `source/demo.js`.
- Illustrations: `source/covers.py`. `share.jpg` in each article folder and `og.png` are the link preview pictures. New articles use `source/art.py`: an `art:` line in the post names a layout and its objects. Posts take a `date:` line. A new article needs its own `share.jpg` (1200x630, cropped from `cover.svg`).

Writing an article: copy the header of a recent file in `source/posts/`. `short:` is the answer shown under the picture. `updated:` (a date) shows "Updated" and tells search engines; use it only after a real change to the content. `cat:` must be one of the topics in `source/topics.py`, which hold the topic pages. Figures are `::: flow`, `bars`, `compare`, `matrix`, `fork`, and `::: sum` for a small calculator: `name | label | default` for inputs, `= name | label | formula | ₹{0}` for results (the number in braces is decimals; a fifth part is the text shown when the result is zero or less). Then run `build.py`, `share.py` and `check.py`.

Rebuild after a change: `pip install markdown && python3 source/build.py`

Contact form: put a Web3Forms access key in `FORM_KEY` in `source/build.py` and rebuild. While it is empty, the form opens the visitor's email app.

The site is served at https://kaamplete.in/ (`CNAME` file; DNS at Hostinger). Moving to another domain: change `CNAME` and `BASE` and `ROOT` at the top of `source/build.py`, rebuild, and set the domain in the repository's Pages settings.

Google Analytics: the measurement ID is `GA` in `source/build.py`. It loads only after a visitor presses Allow. The privacy page describes it, so change both together.

The Inter font is served from this site under the SIL Open Font License (`source/inter-LICENSE.txt`).

# opticsf2f.github.io

The public site for the book Optics f2f (Adams and Hughes, OUP 2020): a Jupyter Book (v1) of interactive
figures, one page per chapter. Python code lives in the separate Code Book
(https://opticsf2f.github.io/Opticsf2f_CodeBook, repo opticsf2f/Opticsf2f_CodeBook); chapters link to it.

## Rules
- No figures from the book itself (OUP copyright). Make new figures and interactives.
- Monochromatic light is drawn yellow on black and quoted as 580 nm; annotation in white.
- Default figure colours: fields red (+) / blue (−) on black; labels white; extra curves cyan and yellow (no green, for colour-blind readers); darker teal #00869E / gold #9A7A00 for text on white panels.
- Interactive figures are self-contained HTML in `interactive/`, copied to the site root, embedded with iframes.
  Lecture interactives from ../FourierOptics/figures can be reused only if they contain no book figures.
- Work on a branch; the user reviews in the browser pane before anything is merged to main (merging publishes).

## Build and preview
- `.venv/bin/jupyter-book build --all .` then open `_build/html/index.html`.
- `.github/workflows/deploy-book.yml` builds and deploys on push to main (Pages source must be "GitHub Actions").

## Plans
- Old Marimo apps (lens_refraction, ar_layer, double_slit, letters, ...) move to the Code Book; each is replaced
  here by an HTML interactive in its chapter.
- Contents-page thumbnails: `_static/thumbs/chNN.png` (480×300), made by `.venv/bin/python tools/make_thumbs.py`; replace a chapter's with a render of its own interactive once it has one.

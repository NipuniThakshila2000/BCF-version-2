# BCF-version-2

BCF LANKA responsive site concept.

A responsive static site built from the content and imagery in `Bio Carben Final Site yellow` and the reference site supplied for the process section. The site uses one teal, white and yellow design system for every page: consistent type, spacing, controls, image treatments and cards. The active stylesheet is `unified.css`, which includes the reference circular process viewer's styles.

## Pages

Home, About, Technology, Products, Projects, Partnerships, Contact, and Privacy. Each route has its own `index.html` so direct visits work on static hosts such as Netlify.

## Preview

Open `index.html` directly, or run `python -m http.server 8000` and open `http://localhost:8000`. Navigation works in both previews. The contact form prepares an email draft in the visitor’s email application; it does not submit to a server.

## Rebuild

Run `python build.py` to regenerate pages and copy selected source images. The build then applies the detailed content in `reference_content.py`, based on the public BCF LANKA reference site. The source asset path is set at the top of `build.py`; edit it if the Downloads folder moves. Generated pages and copied assets are already included, so a rebuild is not required to preview or deploy.

## Content note

Company and project claims follow the supplied site copy and the public reference site. The 30-tonne-per-day capacity is identified as a proposal design basis, and the September 2025 environmental recommendation is described as conditional. Current operating status, product specifications, and application suitability require confirmation with BCF LANKA. Images are illustrative.

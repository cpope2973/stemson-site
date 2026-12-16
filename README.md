# Stemson website (v2)

The new multi-page Stemson site. It replaces the single-page site and brings in GCC & Middle East content.

**Pages:** Home, Approach, Services, GCC & Middle East, Proof, About, Insights, Partners, Giving back, Contact.

## How it's built
- Page content and the shared header and footer live in `src/build.py`.
- Run `python3 src/build.py` to regenerate every `.html` page in the root.
- Styles are in `src/base.css` and `src/new.css`, compiled to `assets/site.css`. Scripts are in `assets/site.js`.
- Edit the `src/` files, rebuild, then commit the generated pages too, so GitHub Pages can serve them.

## Before launch
- Remove the `noindex, nofollow` robots line from every page.
- Fill in `[Registered company details]` in the footer.
- Update `SITE` in `src/build.py` once the domain is live.

Brand: ink navy #14213D, brass #B08D57, off-white #F2EFE9. Newsreader headings, Inter body.

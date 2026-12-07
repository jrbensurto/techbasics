# TechBasics SEO update

Primary public site: https://techbasics.pages.dev/

## Deploy
Extract the update ZIP and upload its contents to the root of the existing GitHub repository, preserving `guides/` and `source/`. Commit to `main`. Keep the existing workflow and Cloudflare build settings.

The existing Cloudflare command remains valid:

```sh
mkdir -p _site && cp index.html favicon.svg _site/ && cp -r guides _site/ && python3 source/configure_seo.py 'https://techbasics.pages.dev/' --root _site
```

Both hosting builds now identify Cloudflare as the canonical site. Cloudflare uses extensionless guide links and sitemap URLs; GitHub retains file-based navigation. The build script generates robots.txt, sitemap.xml, a 404 page and metadata. The social preview image is copied with the guides folder.

## Local validation
- Simulated the existing Cloudflare and GitHub build commands successfully.
- Checked 21 indexable HTML pages on each build: unique titles and descriptions, one canonical per page, parseable JSON-LD and matching unique sitemap entries.
- Checked local file targets for HTML links, including Cloudflare clean URLs.
- JavaScript syntax check passed.
- Browser testing was blocked by environment policy; no measured Core Web Vitals improvement is claimed. Live deployment and search indexing have not been verified.

## After deployment
Check https://techbasics.pages.dev/, /guides/, /guides/roadmap, /robots.txt and /sitemap.xml. Test navigation, photos and interactive features. Verify the site in Google Search Console, submit the sitemap, and request homepage indexing. Keep the ownership meta tag in source/template.html and index.html when added. Use PageSpeed Insights to assess live performance. Share the site with actual educators and students and seek relevant, genuine links, not purchased links or automated link schemes. Monitor impressions and queries in Search Console. Ranking is not guaranteed.

## Maintenance
When rebuilding from editable source, run `python source/build.py` and `python source/build_guides.py` (the guide builder requires BeautifulSoup). The production build runs configure_seo.py and does not need BeautifulSoup. Update factual price and benchmark snapshots independently of SEO.

Sources: https://developers.google.com/search/docs/fundamentals/seo-starter-guide ; https://developers.google.com/search/docs/appearance/site-names ; https://developers.google.com/search/docs/appearance/favicon-in-search ; https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls ; https://developers.cloudflare.com/pages/configuration/serving-pages/

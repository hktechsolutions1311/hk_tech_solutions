# SEO launch checklist

## Implemented
- [x] Separate static pages and descriptive folder URLs for 12 services.
- [x] Unique titles, meta descriptions, a single H1, semantic landmarks and internal links.
- [x] Open Graph and Twitter/X title/description; absolute canonical, image and URL fields after site URL setup.
- [x] Organization, WebSite (when URL configured), Service and BreadcrumbList JSON-LD as appropriate. No invented ratings, reviews or FAQ rich-result promises.
- [x] Local lightweight SVG images with alt attributes (decorative logo uses empty alt alongside brand text), explicit dimensions. Hero is eagerly loaded; no below-fold raster images requiring lazy loading.
- [x] Responsive layout, reduced motion, focus styles, native FAQ disclosure and skip navigation.
- [x] XML sitemap generation, robots.txt and noindex custom 404.

## Before launch
- [ ] Configure real HTTPS site URL, rebuild and inspect all canonicals and sitemap entries. In a GitHub project site, `/robots.txt` is scoped to the host root, not the repository path; a project-level robots file is not authoritative. Use Search Console and sitemap submission directly, or a root/custom domain if robots control is needed.
- [ ] Validate JSON-LD using https://validator.schema.org/ and eligible Google markup using https://search.google.com/test/rich-results. Check that every business assertion matches reality.
- [ ] Create Search Console URL-prefix property for exact deployed URL (including repo subpath), or a Domain property for a domain you control. Use HTML verification token in config (URL-prefix), or DNS as instructed. Verify ownership, submit actual sitemap URL, inspect homepage and key service pages, request indexing if needed. No indexing or ranking guarantee.
- [ ] Confirm robots accessibility, status codes (including actual HTTP 404), HTTPS, canonical and redirected variants. No staging URLs in sitemap.
- [ ] Replace or remove placeholder testimonials and complete privacy notice before indexing.
- [ ] Verify social preview card with absolute URL. Ensure title, descriptions and images match page intent.
- [ ] Test Lighthouse mobile/desktop Performance, Accessibility, Best Practices and SEO on deployed HTTPS. Track Core Web Vitals (LCP, CLS, INP) using available real-user data, not invented scores.
- [ ] Add genuine case studies, useful content and business details when verified. Do not use keyword stuffing, paid manipulative backlinks or fabricated review schema.
- [ ] Optional GA4: configure ID, verify analytics loads only on consent, test opt-out and privacy preferences. Avoid sending personal data in URLs/events. Review local consent obligations.

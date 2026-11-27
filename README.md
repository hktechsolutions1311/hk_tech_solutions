# HK Tech Solutions

A static, responsive, SEO-focused agency website. The generated `docs/` folder contains 19 content pages plus a custom 404. No Node.js, npm, PHP or database is needed. Bootstrap 5.3.6 CSS is vendored; custom CSS, native JavaScript, original inline stroke icons and SVG illustrations are local. Google Fonts (Manrope and DM Sans) are optional remote resources, with system font fallbacks.

## Brand palette

Ink black (`#111110`), warm ivory (`#F7F3E8`) and electric teal (`#00D9C0`). Ink and ivory are the primary surfaces and text colors; neutral tonal variations are blends of those two. Teal is reserved for small indicators, chart details and focus/hover accents. All original blue/cyan brand styling has been replaced.

## Quick start (Windows, macOS or Linux)

1. Extract the ZIP. Open a terminal in the folder containing this README.
2. Install Python 3.10+ if it is not already installed (Windows: https://www.python.org/downloads/; choose Add Python to PATH).
3. Run `python -m http.server 8000 --directory docs` (Windows may use `py -m http.server 8000 --directory docs`).
4. Open http://localhost:8000/ in your browser. Stop the server with Ctrl+C.

The HTML is already built; no dependencies need installing. Use a local HTTP server instead of double-clicking individual HTML files, because directory-style links rely on `index.html` resolution. For direct browser access from disk, opening the homepage is possible, but some navigation may not resolve correctly.

## Structure and editing

- `docs/`: publishable HTML, assets, sitemap, robots and 404. Do not hand-edit generated HTML if you plan to rebuild.
- `scripts/build.py`: shared page templates, logo/navigation/footer, forms, metadata, schema, page generation.
- `scripts/content.py`: all 12 service descriptions, 10 industries, FAQs and five-step process.
- `docs/assets/css/site.css`: color tokens, layout, typography, responsive styles and motion.
- `docs/assets/js/site.js`: menu, scroll interactions, form AJAX, optional analytics consent.
- `docs/assets/images/`: original mark, dashboard illustration and social card.
- `config.json`: business and publishing settings. This is public configuration, never store secrets or private API keys here.
- `scripts/check.py`: standard-library static checker.
- `guides/`: deployment, SEO, testing and content replacement guidance.

After changing settings or content:

```sh
python scripts/build.py
python scripts/check.py
```

## Configure before publishing

| Field | Enter |
| --- | --- |
| `site_url` | Full HTTPS publishing URL, including repository path for GitHub Pages, trailing slash optional. |
| `email` | Real public business email. |
| `whatsapp_number` | International phone digits without +, spaces or punctuation. |
| `phone_display` | Public telephone for organization schema, if applicable. |
| `formspree_endpoint` | Actual HTTPS Formspree endpoint, obtained from your Formspree project. |
| `social_links` | Actual HTTPS profile URLs; leave unconfigured values blank. |
| `google_analytics_id` | Optional GA4 ID (`G-...`); blank means analytics is off. |
| `google_fonts` | `true` loads Google Fonts remotely; `false` uses system fonts only. |
| `search_console_verification` | Optional HTML-tag verification token (not the full tag). |
| `custom_domain` | Optional hostname only (e.g. `www.example.com`); match `site_url`. |

Blank contact settings intentionally display marked placeholders. The preview form is disabled and never claims a submission succeeded. Canonical URLs, Open Graph absolute image URLs and populated sitemap entries are generated only when `site_url` is supplied. Remove sample testimonials or replace with consented, verified feedback. Review the privacy notice with the business owner, including retention and applicable privacy law. Confirm the free audit scope and all offered services.

### Activate the real contact form

1. Create an account at https://formspree.io/ and create a form with your real receiving email. Confirm any verification requirements and review current plan quotas and privacy terms.
2. Copy the endpoint in the format `https://formspree.io/f/your-real-form-id` into `config.json` (the example is not usable).
3. Rebuild and redeploy. The form becomes enabled with required field checks and a honeypot. It POSTs data to Formspree, using AJAX when JavaScript is available; native HTML POST remains as a fallback.
4. Send a real test enquiry on your deployed site. Confirm the request and email arrive, test error handling, and configure spam protection/domain restrictions in Formspree as available. AJAX success is based on an HTTP success response, not a fabricated status; delivery to the inbox must still be verified.

Do not solicit sensitive information, payment details or credentials. No newsletter is included because no mailing-list service was provided.

## Hosting

See [deployment guide](guides/DEPLOYMENT.md). This project is technically compatible with GitHub Pages including repository subpaths. **Important:** GitHub Pages has restrictions on commercial hosting and promotional use. Because this agency site is explicitly designed for customer acquisition, verify eligibility with GitHub before using it as a production business website. Use a static host whose terms allow commercial websites if necessary. The same `docs/` output works without a framework or paid server.

## Quality and launch

See [SEO checklist](guides/SEO-CHECKLIST.md), [testing checklist](guides/TESTING.md), and [placeholder guide](guides/CONTENT.md). No Lighthouse scores, actual client results, live deployment or email delivery are claimed. Local testing limitations are recorded in `guides/TEST-RESULTS.md`.

Third-party software: Bootstrap 5.3.6 CSS is included with its MIT license notice. Original logo and dashboard are draft brand assets, not registered marks. Google Fonts are linked remotely, not bundled. See `THIRD-PARTY-NOTICES.md`.

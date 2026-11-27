# Local QA results — 27 November 2026

| Check | Result |
|---|---|
| Static checker, unconfigured preview | 20 HTML files; 644 internal links/assets checked; zero errors. |
| Static checker, temporary configured build | 20 HTML files; 663 internal links/assets checked; zero errors. |
| Local HTTP under `/hk-tech-solutions/` | All 19 content URLs and nine asset/utility URLs returned HTTP 200 via Python HTTP client. |
| Chromium layout | All 19 content pages rendered at 1440, 768, 390 and 320 pixels; no horizontal overflow. |
| Mobile interaction | Menu open/close and Escape, FAQ disclosure, back-to-top passed. |
| Preview contact form | Disabled input verified. |
| Configured form | Mocked network failure and success responses; error preserves data, success resets form. No real message was sent. |
| Configured SEO | 19 absolute sitemap URLs, canonical URL and repository-aware 404 home link verified. |
| Configured contact | WhatsApp button rendered with temporary test configuration, then removed. |
| Optional analytics | No Google Analytics script before consent or on decline; opt-in and live analytics collection require deployed testing. |
| JS | Node syntax check passed; no browser JS errors in the final offline interaction run. |

The browser environment disallowed direct local URL navigation, so Chromium rendered the actual HTML with local CSS, SVG and JS loaded directly into an offline document. Separate HTTP client checks verified the nested URL and asset serving. The desktop/mobile screenshots use fallback system fonts because remote fonts were unavailable. The mock form test checked browser logic, not actual Formspree delivery. Temporary contact and domain configuration used in tests was restored to blank settings before packaging. Actual GitHub Pages deployment, third-party request behavior, live 404 status, cross-browser testing, full accessibility audit, Search Console, live analytics and Lighthouse scores remain owner-side checks. No scores or production deployment are claimed.

## Ink / ivory / teal palette revision

Regenerated all pages; static checks repeated (644 preview and 663 temporarily configured references, zero errors). Chromium offline rendering repeated at 1440, 768, 390 and 320 px for all 19 content pages, without overflow. Menu, FAQ, back-to-top, unconfigured form and mocked configured form tests passed; no JS errors. Configuration restored to the original blank settings. Desktop and mobile hero screenshots visually inspected. Production and live delivery limitations above remain unchanged.

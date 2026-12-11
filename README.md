# HK Tech Solutions

A responsive SEO and digital marketing website with two main pages, Home and Contact, plus a privacy notice and custom 404. The homepage covers services and the company’s approach. Former About, Services, Industries, and Our Process URLs lead to the corresponding homepage section. Custom CSS and vanilla JavaScript handle layout and interactions. The site uses locally hosted Google Fonts, line icons, and optimized WebP artwork. Node builds the HTML from shared templates so navigation, metadata, and contact details stay in sync.

## Project structure

```text
content/              Page templates, service and industry copy, icons
assets/               CSS, JavaScript, local fonts, artwork, and licenses
scripts/              Static and Sites builds, local preview, and checks
worker/               Sites enquiry handler and page routing
drizzle/              Sites database migration
.github/workflows/    GitHub Pages deployment workflow
site.config.json      Contact, domain, and optional analytics settings
dist/pages/           Generated static website for GitHub Pages
dist/server/          Generated Worker for ChatGPT Sites
```

## Install and preview locally

Install Node.js 24 LTS and Git. The project has no npm dependencies to install.

```bash
npm run dev
```

Open http://localhost:4173/. The preview runs the Sites enquiry handler against a local, in-memory SQLite database. Use invented test details such as `qa@example.com`. Local submissions disappear when you restart the server. Set a different port with `npm run dev -- --port 4174`.

```bash
npm run build
npm run check
```

The first command writes deployable static HTML to `dist/pages/`. To preview that version, serve it with `python -m http.server 8080 --directory dist/pages` and open http://localhost:8080/. Serve the static build over HTTP to test navigation. Directly opening a generated file can give different results for directory URLs and the 404.

## Deploy on GitHub Pages

1. Extract all files, including the hidden `.github/` folder, into your repository checkout. Use a public repository on GitHub Free. For an existing website, commit a backup of its current source before replacing the entry point and selecting the new publishing workflow.
2. For a new repository, create it on GitHub. From the extracted project root, initialize Git and connect the repository.
   
   ```bash
   git init -b main
   git add .
   git commit -m "Build HK Tech Solutions website"
   git remote add origin https://github.com/YOUR-ACCOUNT/YOUR-REPOSITORY.git
   git push -u origin main
   ```

3. Open **Settings → Pages**. Under **Build and deployment**, select **GitHub Actions** as the source. The workflow uses the Pages URL to generate canonical tags, social image URLs, the sitemap, and links from deep 404 pages.
4. Open **Actions → Deploy HK Tech Solutions to Pages → Run workflow**, select `main`, and run it. Future pushes to `main` trigger a new deployment. Open the URL shown under **Settings → Pages** once the run succeeds.
5. Open a nested route such as `/YOUR-REPOSITORY/contact/` directly and refresh it. Open a missing nested URL and check that its custom 404 links return to the correct homepage. If an update is missing, check the latest successful workflow commit and the URL in the Pages settings.

An alternative manual build is `SITE_URL=https://YOUR-ACCOUNT.github.io/YOUR-REPOSITORY/ npm run build`. If using branch-based publishing, copy **the contents** of `dist/pages/` to the selected publishing root, including `.nojekyll`. Choose only one publishing method. GitHub may ignore a deploy-branch workflow triggered with its own automatic token, so use the included Pages Actions workflow for regular updates.

See [GitHub Pages publishing sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Enable enquiries and contact links

| Item | Where to update |
| --- | --- |
| GitHub Pages form | Create a Formspree form under the business account and verify its notification email. Set repository Actions variable `CONTACT_FORM_URL` or `formEndpoint` in `site.config.json` to the provider’s public submission URL. Test a submission on the deployed version and confirm receipt in the inbox or dashboard. |
| Sites form | Submissions are written to the private Sites database. Ask ChatGPT Sites in a conversation with this Site to read the `enquiries` table from its `DB` binding. Rows include the email, service, time, and enquiry reference. Sites does not send email alerts in this implementation. |
| Email, WhatsApp, LinkedIn, Instagram | Fill `email`, `whatsapp`, `linkedin`, and `instagram`. Use the business WhatsApp number with country code, digits only, and full HTTPS social profile URLs. Contact links appear when their settings are filled in. |
| Service content | Edit `content/catalog.mjs`. Keep existing route and section links stable if published. |
| Search Console | Set `searchConsoleVerification` to the verification meta tag’s content value or use DNS verification for your domain. |
| Analytics | Set `googleAnalyticsId` to a GA4 measurement ID to enable the optional consent prompt. Verify that analytics runs only after consent. Leave blank to disable analytics. |

The GitHub Pages contact form displays its setup status until a real provider endpoint is configured. When configured, it posts to the provider and only confirms success after the provider accepts the submission. The standard HTML POST also works with JavaScript disabled. The source bundle contains no provider secrets or contact data. Verify Formspree’s service limits and keep receipt settings current. There is no newsletter signup. Review the privacy page against your actual handling, retention, and deletion practices before public launch.

See [Formspree’s HTML form setup](https://help.formspree.io/hc/en-us/articles/1500003302182-Setting-up-a-Formspree-form).

## Use a custom domain and enable HTTPS

1. Verify the domain in your GitHub account’s Pages settings. In the repository’s **Settings → Pages → Custom domain**, enter your intended public host.
2. At your DNS provider, point a custom subdomain such as `www` to `YOUR-ACCOUNT.github.io` with a CNAME record. For an apex domain, follow the values in GitHub’s official guide for A/AAAA, ALIAS, or ANAME. Use the host only in DNS targets and remove conflicting records for the selected host.
3. Wait for GitHub’s DNS check and certificate issuance. Enable **Enforce HTTPS** and confirm the HTTP address redirects to HTTPS.
4. Run the workflow again. Leave `publicUrl` blank to use the GitHub Pages URL automatically. If you set it explicitly, use your verified HTTPS base URL. Check that canonicals and sitemap use the new hostname, without the repository subpath on a dedicated custom domain.
5. Verify your Search Console property and submit `sitemap.xml` using its full deployed URL. On a shared `github.io` hostname, crawlers read `robots.txt` only from the hostname root. A project-level `/repository/robots.txt` is available but does not control that shared hostname. A custom domain or user site gives this site a root-level robots file.

See [GitHub’s domain guide](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) and [HTTPS guide](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https).

## SEO and release checklist

- [ ] Confirm the public base URL, direct routes, and a genuine HTTPS 404 status on a missing URL.
- [ ] Set the Formspree endpoint and verify a real enquiry reaches the intended inbox.
- [ ] Verify any configured contact and social links.
- [ ] Check the generated HTML for unique titles, descriptions, canonical URLs, Open Graph, and X card metadata.
- [ ] Validate Schema.org organization, page, and service data. Keep structured data aligned with visible content.
- [ ] Load `sitemap.xml` and ensure it contains the intended public URLs. Inspect `robots.txt` at the hostname root where you control it. Submit the sitemap and inspect representative URLs in Search Console.
- [ ] Verify local fonts, responsive image variants, meaningful alternative text, and the lazy-loaded SEO approach image.
- [ ] Test at approximately 360, 390, 768, 1024, and 1440 CSS pixels in recent Chrome, Safari, and Firefox. Check that the sticky navigation, links, and forms are easy to use at narrow widths and when zoomed.
- [ ] Use a keyboard to test skip-to-content, menu open and Escape, FAQ toggles, form fields, error and success focus, and back to top. Check labels and heading order with a screen reader and verify visible focus.
- [ ] Try required, blank, and invalid fields. Test the audit and service CTA preselection, provider errors, and the no-JavaScript submission path.
- [ ] Run Lighthouse on the deployed homepage and contact page. Check Performance, Accessibility, Best Practices, and SEO and record the actual scores. Check real-user Core Web Vitals once data is available.
- [ ] If analytics is enabled, verify accept and decline, reload persistence, and revoking consent before launch.

## Sites build

The Sites version runs the same HTML and assets from a lightweight Worker and stores submissions in D1. `npm run build:sites` bundles the assets and handler into `dist/server/index.js`. The private preview is set to noindex. Sites owns its publishing identity and the production database. The portable GitHub ZIP excludes the Site-specific hosting manifest, which belongs to the Sites project. Keep applied SQL migrations as-is and add new migration files if the schema changes.

Artwork is original generated illustration for this site. Fraunces and DM Sans are available under the SIL Open Font License. The icon set is based on Lucide. License files are included in `assets/`.

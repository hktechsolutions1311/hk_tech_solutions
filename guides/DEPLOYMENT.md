# Deploy and connect a domain

## Important hosting policy
GitHub Pages is technically suitable for these static files, but GitHub limits hosting for online businesses, transaction-oriented sites and promotional use. This site has a commercial lead-generation purpose. Ask GitHub Support to confirm eligibility before using Pages in production; otherwise choose a host that permits business sites. No shopping cart, payments, passwords or sensitive transactions are implemented. See [Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits), [GitHub additional terms](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features) and [acceptable use](https://docs.github.com/en/site-policy/acceptable-use-policies).

## GitHub repository and Pages (if eligible)
1. Create an empty public GitHub repository, e.g. `hk-tech-solutions`. On a free plan, a public repository is the usual option. Do not store secrets or customer submissions in it.
2. Set `site_url` in config.json to your actual `https://YOUR-USERNAME.github.io/hk-tech-solutions/` (replace YOUR-USERNAME). For a user site named `YOUR-USERNAME.github.io`, use `https://YOUR-USERNAME.github.io/` instead.
3. Configure contact channels, Formspree and privacy as in README. Run `python scripts/build.py` and `python scripts/check.py`.
4. From the project root, initialize and push (replace YOUR-USERNAME and repository name):

```sh
git init
git add .
git commit -m "Initial HK Tech Solutions website"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/hk-tech-solutions.git
git push -u origin main
```

Alternatively use GitHub Desktop or upload the extracted project files (including `docs/.nojekyll`) to a public repository. Keep `docs/index.html` directly in the docs folder.

5. Repository → Settings → Pages → Build and deployment → Source: Deploy from a branch → `main` → `/docs` → Save. Check the Pages deployment status and visit the published URL. No separate build action is required; generated HTML is committed. See [official instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
6. Directly open `/services/local-seo/` under the published base URL; test all navigation, assets, the 404 for a non-existent nested path, form delivery and mobile layouts.
7. For updates, edit config/source, rebuild/check, commit and push. Pages publishes the updated docs folder.

Relative navigation and assets work at both the repository subpath and a root domain. Do not change them to root-absolute paths. The configured 404 uses the base path from `site_url`. For an unconfigured preview the fallback guesses the repo path on github.io; configure the actual URL for production.

## Custom domain
A domain registration may cost money even if hosting is free. Use a domain you own. Verify the domain in GitHub account/organization Settings → Pages (recommended; follow the TXT record instructions). In the repo's Pages settings enter your custom domain. For a `www` subdomain, use a CNAME record pointing to `YOUR-USERNAME.github.io` (no repository path); for an apex domain, follow GitHub's current A/AAAA or ALIAS/ANAME instructions in the [custom domain guide](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site). Avoid wildcard records. Remove conflicting records only if they are for this domain and you know their purpose. Confirm DNS and the custom domain in Pages.

Set `custom_domain` in config.json to the exact hostname, e.g. `www.example.com`, and `site_url` to `https://www.example.com/`. Rebuild; this writes `docs/CNAME` and updates all absolute SEO metadata, sitemap and the 404 homepage link. Commit and push. In Settings → Pages, enable **Enforce HTTPS** when the certificate is provisioned. Check both HTTPS and redirects. See [HTTPS guide](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https).

For a commercial production alternative, upload the `docs/` directory to a static hosting provider that permits agency/marketing sites. Configure the actual base URL and domain; configure custom 404 via that host's instructions. Pricing and usage policies vary; check before selecting a plan. The site is portable.

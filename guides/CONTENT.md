# Replacing placeholder content

1. Edit `config.json` for contact details, social URLs, site URL, optional analytics and Search Console verification. Never commit credentials. Rebuild.
2. Update `scripts/content.py` for services, industry copy, FAQ and process. Review scope and deliverables against actual offerings. Edit `home()` and `about()` in `scripts/build.py` for mission, introduction and sample testimonials. Remove the sample section if no verified feedback exists; do not publish fictional endorsements. Add client name, company, quote and permission only when verified.
3. `privacy()` in `scripts/build.py` contains an owner-review notice and retention/contact placeholders. Replace with a reviewed notice reflecting actual processors, hosting, business identity, retention and applicable requirements.
4. Replace draft logo `docs/assets/images/mark.svg` and social card with approved brand artwork. Keep filenames or update references; preserve correct alt text and dimensions. The dashboard is explicitly illustrative; replace with consented, anonymized evidence only if accurate and permitted.
5. CSS variables in `docs/assets/css/site.css` control the design. Change them consistently; retest contrast and responsive layouts.
6. Run the build and checker, then preview. Review all placeholder labels, no unverified claims, then redeploy.

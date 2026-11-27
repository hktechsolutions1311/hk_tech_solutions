# Testing checklist

Run `python scripts/build.py` and `python scripts/check.py` before every release. The checker verifies all generated local links, assets and fragments, titles/descriptions, H1 counts, duplicate IDs, image attributes, JSON-LD parsing and XML well-formedness. It is not a substitute for browser and accessibility tests.

## Browser checks
- [ ] Desktop, tablet, 390px and 320px widths: no horizontal overflow, content overlap or clipped text.
- [ ] Chrome, Edge, Firefox and Safari (including real iOS and Android): navigate every page, open nested links directly, verify hover/touch, FAQ, sticky header, menu and back-to-top.
- [ ] Keyboard: skip link, focus indicators, mobile menu open/close/Escape, all form controls and FAQ; check logical tab order and screen reader labels. Test 200% zoom, reduced motion and high contrast.
- [ ] Confirm all assets return 200, no runtime JavaScript errors and no mixed content. Check fallback without JavaScript and with Google Fonts blocked.
- [ ] On a deployed repository subpath, check services, industry anchor links and a nonexistent nested URL returning the real 404.

## Contact and optional tracking
- [ ] Missing endpoint: disabled form with truthful setup notice. Configured endpoint: all seven requested fields, required fields and privacy acknowledgement, invalid email/URL, audit/service preselection.
- [ ] Real submission: verify Formspree dashboard and receiving email; check spam, error and retry behavior, no false success, no secrets in source. Use a test address and non-sensitive data.
- [ ] Check actual WhatsApp, email and social destinations. Verify no missing links are clickable.
- [ ] GA blank: no GA request. GA configured: no GA request before opt-in; accept/decline, persistence and withdrawal. Confirm browser cookie behavior, privacy compliance and that no personal data enters analytics.
- [ ] Review content and privacy with owner; confirm audit offer and actual services.

## Performance
Use Chrome DevTools Lighthouse or PageSpeed Insights after deployment. Evaluate all four Lighthouse categories; target strong scores, but do not represent any score as achieved unless measured. Test a throttled mobile network; review image transfer, font requests and unused CSS. Record date, URL, tool version and device settings.

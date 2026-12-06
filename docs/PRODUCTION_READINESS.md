# Production readiness review

As of 2026-12-06. Live version: https://claude.ai/artifact/XWr4LZgyYZxX6qpjLnmfYN

## Verdict

Engineering review passes: 0 axe violations, clean in Chromium, WebKit and Firefox,
CLS 0, no broken links. Launch is blocked only by school content (80 placeholders per
look) and owner decisions. `prod.py --strict` refuses to build while any placeholder
remains.

## Where to look

- Staging (both looks, noindex): https://hdw-review.pages.dev
- Production previews: https://hdw-review.pages.dev/prod-a/ and /prod-b/
- Review hub and details form: https://hdw-promo.pages.dev (form at /details/)
- Build: `python3 website/build/prod.py a|b --strict`

## Verified

| Area | Result |
| --- | --- |
| axe-core, every page, both looks, 1280 and 390, prod builds, hub | 0 violations |
| Chromium, WebKit, Firefox functional tests | Pass |
| CLS | 0 everywhere; Story on phone 0.061 |
| LCP, slow 4G | Good on every page |
| Images | Largest ~270 KB; 8 MB total |
| Internal links, anchors, image paths | 0 broken; 0 dead `#` links |
| Akada | Enroll links correct; 13 classes match |
| Children's privacy scan (alt, captions, file names) | Clean |
| SEO / Open Graph / JSON-LD / sitemap / robots | Present on every prod page |
| Security headers, Square 301s | Set in prod `_headers` / `_redirects` |
| i18n catalog | 776 strings, 0 problems |

## Placeholders and dead-link replacements

`link_fixes.py` pointed every former `href="#"` at Akada, `tel:`, `mailto:` or an
internal page. Links that still depend on school answers (donation platform, recital
program, attire PDF, teaching-inquiries email, social links) are tracked as
placeholders and counted by the `--strict` gate.

## Launch blockers

Rhoden:
- Make the GitHub repo private (children's photos are in it)
- Choose Look A or B
- Pick the logo (favicon/OG still use the old one)
- Approve Cloudflare Web Analytics
- Approve the DNS move from Square
- OK deleting old deployments with the retired promo
- Decide where ticket-alert emails and parent quotes are stored

Ms. Faye / Krystal (via the details form):
- 80 placeholders (fees, policies, drop-off and safety, 2027 recital, giving amounts,
  board, EIN, links, Ms. Tweetie bio, assistants, contact email)
- Parent quotes with written consent
- Donation platform and link (Give form is a mock)
- Recital program, attire PDF, teaching-inquiries email
- Spanish-help answer; keep or drop the daycare page; photo release policy

## Recommended, not blocking

Google Business Profile, Facebook reviews, YouTube playlist, social bio links at
launch, uptime monitoring, WebP images, prerendering, Spanish version with native
review.

## Runbook

1. Apply answers.
2. `prod.py <look> --strict` until it passes.
3. Create the production Pages project; deploy `dist-prod/<look>`.
4. Run `prr/prodtest.py` against the pages.dev URL.
5. Add www.theharlemdancerswarehouse.org; move DNS from Square (Square stays live).
6. Check redirects, 404, sitemap; submit to Search Console.
7. Update Instagram and Facebook links.

Rollback: point DNS back to Square (kept untouched for two weeks after launch).

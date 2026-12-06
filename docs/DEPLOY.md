# Deploy runbook

Both sites are static Cloudflare Pages projects ("direct upload", with no Git integration yet).

| Project | Folder to upload | URL |
|---|---|---|
| `hdw-review` | `website/dist`, made by `python3 website/build/build.py` | https://hdw-review.pages.dev |
| `hdw-promo` | `marketing/review-hub` | https://hdw-promo.pages.dev |

Cloudflare account: "Projects", ID `40eeb2777e9fe116411c01612d94ab1c`. Ask Rhoden for access.

## Preferred: Wrangler CLI
```
npm i -g wrangler
export CLOUDFLARE_ACCOUNT_ID=40eeb2777e9fe116411c01612d94ab1c
export CLOUDFLARE_API_TOKEN=...   # a token with the "Cloudflare Pages: Edit" permission
python3 website/build/build.py
wrangler pages deploy website/dist --project-name hdw-review --branch main
wrangler pages deploy marketing/review-hub --project-name hdw-promo --branch main
```

## Fallback: dashboard upload
Workers & Pages → project → Create deployment → upload a zip of the folder.

The dashboard rejects single files over 25 MB.

Browser-automation agents can only attach files of about 3.8 MB. The workaround they used:

1. Split the zip.
2. Capture each part in the page through a capture-phase listener.
3. Reassemble the parts into one Blob.
4. Verify its SHA-256 against the local zip.
5. Assign it to the file input with a DataTransfer object.

## Logo switcher (built into hdw-review)
- One staging site. `python3 website/build/build.py` builds the switcher into `website/dist` (the separate `--logos` build and the `logos.hdw-review` preview were retired on Dec 5).
- Options: the school's current two-dancer logo plus the top 5. Assets: `brand/current-logo/` and `brand/production/dist/`.
- **Hidden by default.** The Logo menu appears only after a `?logo=` link is opened in that browser, e.g. https://hdw-review.pages.dev/a-home?logo=spotlight (`current`, `spotlight`, `gatea`, `stencil`, `barre`, `gatesup`, `original`). The choice sticks across pages; `?logo=off` hides it again.
- Ms. Faye's plain link shows no menu and no candidate logos, so she sees a logo only after Rhoden picks.

## Rules
- Unknown paths fall back to `index.html`, so a removed file stops resolving without a 404.
- Old deployments stay reachable at their hash URLs. Delete deployments that hold retired content only with Rhoden's OK.
- After deploying, fetch a few changed URLs with `?v=<timestamp>` to confirm the new build is live.

## Launch (not yet done)
These steps will be planned in Plane under the Launch module:

1. Point `theharlemdancerswarehouse.org` at the chosen build. That means DNS moves off Square, or a custom domain is added on Cloudflare Pages.
2. Add 301 redirects from the old Square URLs, for example /classes and /gallery.
3. Update the Instagram bio link, which still points to `*.square.site`.
4. Add analytics, using Cloudflare Web Analytics (free).

## Embed mode and the phone comparison page (Dec 5)
- `?embed=1` on any hdw-review page hides the review bar and feedback button for that tab (kept in sessionStorage, so links clicked inside the frame stay clean).
- hdw-promo `/compare/` shows the current site (theharlemdancerswarehouse.org, live) and Look A / Look B (`a-home.html?embed=1`, `b-home.html?embed=1`) in 390 x 844 phone frames, scaled to fit. The current site sends no frame-blocking headers; if that ever changes, its frame goes blank and the "Open full size" link still works.
- Thumbnails `look-a.jpg`, `look-b.jpg`, `current-site.jpg` are 1400 x 788 crops of the 1440 px desktop view.

## Motion layer (Dec 5)
- `website/build/motion.py` is injected into every page: CSS + three scripts (sprint 1 shared, sprint 2 per look, sprint 3 phones/features). `dcrt.js` fires `dc:before` / `dc:after` around each re-render; lists carry `data-key`, count labels `data-m="count"`, the recital year block `data-m="swap"`, story timelines `data-m="timeline"`.
- Videos: `website/build/videos.py` is the one list of YouTube videos (gallery and site-wide player). Any `data-yt` link, or any youtube.com/watch link, plays on the page. `website/build/video_links.py` wires the Home and Recital entry points (safe to run again).
- Gallery: `website/build/gallery_v2.py` rewrites A-Gallery and B-Gallery (safe to run again). Section bar `data-m="spy"`, video row `data-m="vrow"`, photo grid `data-m="masonry"`, videos open on the page from `data-yt`.
- Recital countdown: set `RECITAL_START` in motion.py (e.g. `'2027-06-19T17:00'`, New York time) once the date is confirmed; it then shows on Home and Recital.
- "Happening now" uses `SCHEDULE` in motion.py; keep it in step with the class data in the boards. Test any time with `?now=2026-12-12T13:10`.
- `?age=7–9` (or the last age picked, remembered on the device) opens Home/Classes filtered to that age.
- Hero fonts are preloaded (`FONT_PRELOAD`), and `#dc-root:empty` reserves height in the head: layout shift < 0.05 on all 32 page/size combinations (was up to 0.78).
- QA: `/home/claude/qa/motion_qa.py` pattern: every page, both looks, 1280 and 390: no errors, nothing left hidden after scrolling, class finder animates, phone bar, FAQ, reduced motion.

## Production build (prod.py)
- `python3 website/build/prod.py a` (or `b`) writes `website/dist-prod/a/`: one look, clean URLs (`/classes`), real titles and descriptions, canonical + Open Graph + schema.org DanceSchool, share image `og.jpg`, favicon (current logo until the new one is approved), standalone `404.html`, `robots.txt`, `sitemap.xml`, `_headers` (security + caching), `_redirects` (301s from the old Square URLs).
- `--strict` is the launch gate: it fails while any `[bracketed placeholder]` is on a page.
- Previews of both looks are built into the review site at https://hdw-review.pages.dev/prod-a/ and /prod-b/ (sharing its /img/; the review site sends `X-Robots-Tag: noindex`).
- Dead-link fixes live in `website/build/link_fixes.py` (safe to run again). Akada class signup: https://app.akadadance.com/customer/classes?schoolId=AK605073J
- The Cloudflare uploader rejects `_headers`/`_redirects` inside sub-folders; build.py removes them from the previews.

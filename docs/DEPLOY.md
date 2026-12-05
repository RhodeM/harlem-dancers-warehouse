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

## Logo staging (top-5 logo switcher)
- Build it with `python3 website/build/build.py --logos`. The output goes to `website/dist-logos/`.
- Deploy it as a **preview branch** of `hdw-review`, never to main:
  `wrangler pages deploy website/dist-logos --project-name hdw-review --branch logos`
  That gives https://logos.hdw-review.pages.dev.
- Pick a logo in the review bar. `?logo=spotlight|gatea|stencil|barre|gatesup|original` links to a specific view, and the choice sticks across pages.
- Logo assets are read from `brand/production/dist/`.
- Ms. Faye's link (main) stays unchanged until Rhoden picks a logo.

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

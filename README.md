# The Harlem Dancer's Warehouse: website, brand and marketing kit

**Start here.** This file is the handoff. Anyone (person or AI agent) should be able to pick up the work from this repo plus the Plane project `HDW` without access to any one chat account.

## The client
- **The Harlem Dancer's Warehouse, Inc.** is a 501(c)(3) dance school for kids ages 2½ to 18. It's at 6 Edgecombe Ave, 4th floor (Mott Hall High School), New York, NY 10030.
  - Classes are on Saturdays, 9:30 a.m. to 2 p.m., fall and spring seasons.
  - Public phone: (929) 358-5330. Public email: theharlemdancerswarehouse@gmail.com.
- **Founder and artistic director:** Ms. Faye Yvette McQueen. She makes the final calls on content and design.
- **Project owner:** Rhoden Monrose. He is gifting this work pro bono. Don't publish his personal contact details anywhere public without his OK.

## What exists today
| Thing | Where | Notes |
|---|---|---|
| Current production site | https://www.theharlemdancerswarehouse.org | Square Online. Registration happens in **Akada** (the school's enrollment system). |
| Website concepts (two looks, A and B) | https://hdw-review.pages.dev | Built from `website/boards` by `website/build/build.py`. |
| Faye's review hub | https://hdw-promo.pages.dev | One page with every item that needs her feedback. Source: `marketing/review-hub`. |
| Share pages, one item each | `/promo/`, `/meet-ms-faye/`, `/images/`, `/story-posts/`, `/website/` on hdw-promo | Made by `marketing/review-hub-make_pages.py`. |
| Instagram | https://www.instagram.com/theharlemdancerswarehouse/ | Professional (business) account. Bio link still points to the old `*.square.site` address. |
| Facebook | https://www.facebook.com/thedancerswarehouseinc/ | |
| YouTube | https://www.youtube.com/@theharlemdancerswarehouse | Class clips are mixed in with Faye's personal acting and stunt reels; see `docs/OPEN_ITEMS.md`. |
| Recital tickets | StageStubs organizer "The Harlem Dancer's Warehouse Inc" | |
| No TikTok or X account found | | Checked Dec 4, 2026. |

Hosting is Cloudflare Pages, on the "Projects" Cloudflare account (ID `40eeb2777e9fe116411c01612d94ab1c`), in projects `hdw-review` and `hdw-promo`. Ask Rhoden for access. See `docs/DEPLOY.md`.

## Repo map
```
website/
  boards/          Source of truth for both looks: one design-canvas board (.dc.html) per page, plus img/
                   A-* = Look A "The Warehouse", B-* = Look B "Every Saturday"
                   C-*, D-* = early directions that were not chosen (kept for reference)
  build/           build.py -> website/dist (the static review site); make_gallery.py regenerates both Gallery boards
  source-scrape/   Snapshot of the current Square site (HTML and every image) taken Nov 2026
marketing/
  remotion/        Remotion 4 project: promo videos, posters, end cards, social posts (src/*.tsx)
  masters/         Final deliverables. AI-kids promo (30s, 9x16 and 16x9), "Meet Ms. Faye" (45s), posters, carousel, giving post
  audio/           Voiceover and music stems plus the mix script for "Meet Ms. Faye"
  review-hub/      The deployed hdw-promo site, with its feedback system (feedback.js), share pages and web-size media
brand/             Logo masters (SVG + PNG) for both looks, plus the generator scripts and fonts. See docs/BRAND.md
assets/            Faye's archival photos, QR codes (qr.png -> /classes, the primary; qr_home.png -> homepage), poll thumbnails
docs/              Decisions, deploy runbook, open items, admin-backend scope, social-feed plan
```

## How to work on it
- **Website:** edit a board in `website/boards`, then run `python3 website/build/build.py` and open `website/dist/index.html`. Boards are plain HTML with `{{bindings}}` and `<sc-for>` / `<sc-if>` blocks driven by the small `DCLogic` class at the bottom of each file. `dcrt.js` is the runtime that makes them work as a static site.
- **Gallery:** the photo list lives in `website/boards/img/gallery/gallery.json`. Run `python3 website/build/make_gallery.py` after you change it or the Recital board's header and footer.
- **Video:** in `marketing/remotion`, run `npm i`, then:
  ```
  npx remotion render src/index.ts <Composition> out.mp4 --codec=h264 --crf=18
  ```
  The compositions are listed in `src/Root.tsx`. Set `CHROME_PATH` if you want a local browser.
- **Deploy:** see `docs/DEPLOY.md`.

## Status (keep this current)
- **Design direction:** not chosen yet. Keep both looks updated until Faye decides.
  - Rhoden leans toward A.
  - B probably has more appeal for parents.
  - A WhatsApp poll is testing each look's strengths and watch-outs.
- **Logos:** done Dec 4, 2026, and waiting on Faye's approval. The “This way up” mark has a dialect for each look; see `docs/BRAND.md` and https://hdw-promo.pages.dev/logo/. Both concept sites already use it.
- **Next big builds:** an admin backend (`docs/ADMIN_BACKEND_SCOPE.md`) and an optional live Instagram feed (`docs/SOCIAL_FEED.md`).
- **Detailed task tracking** lives in Plane, project `HDW` (workspace `cariclub`, project id `e95bf410-cd39-4f0f-96b9-d5c75bf8aecf`). Seven modules group the work, the "waiting: Faye" and "waiting: Rhoden" labels mark blockers, and pages 00 to 05 mirror these docs. Rules, constraints and rationale live in `docs/DECISIONS.md`. Read that before changing anything that involves photos of children.

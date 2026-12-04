# Live Instagram feed on the Gallery: free plan

**Verdict:** this is doable for $0 with Cloudflare alone. Instagram is worth doing; Facebook is not.

## Why Instagram only
- **Instagram**
  - The account (@theharlemdancerswarehouse) is already a Professional account (category "Dance School"). That's what Meta's current API requires.
  - Meta shut down the old Instagram Basic Display API on Dec 4, 2024. The replacement is the "Instagram API with Instagram Login", which reads a Professional account's profile and media (scope `instagram_business_basic`).
  - Its access tokens last 60 days and can be refreshed before they expire.
- **Facebook**
  - The Page has about 80 followers and mostly reposts the same content.
  - Reading Page posts needs a separate Page token and permission review for little gain.
  - Plan: link to Facebook, don't embed it.

## Architecture
```
Meta app (free, owned by HDW) ── one-time login by Faye ──> long-lived token (60 days)
            │
Cloudflare Worker  `hdw-social`
  - Cron trigger, hourly: GET graph.instagram.com/me/media?fields=id,caption,media_type,media_url,thumbnail_url,permalink,timestamp
    → keep the last 12 posts → copy the images into R2 (Instagram's image URLs expire) → write JSON to KV
  - Cron trigger, weekly: refresh the token (GET graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token)
  - GET /api/instagram → cached JSON for the Gallery's "Latest from Instagram" grid
Secrets: IG_TOKEN is stored in KV (it rotates); the app secret is a Worker secret.
```
- **Cost:** $0. Usage stays well inside the free tiers for Workers, KV and R2.
- **Effort:** about one day of build plus a 15-minute setup session with Faye.

## What Faye has to do once
- Log in to Instagram herself and approve the app. Nobody else enters her password.
- Remove the personal acting and stunt reels from the school's YouTube channel, or make a "Classes & Recitals" playlist. This isn't required for the feed itself; it's flagged in `OPEN_ITEMS.md`.

## Safeguards
- **Moderation:** the feed shows only what is already public on the school's Instagram.
  - The admin backend (see `ADMIN_BACKEND_SCOPE.md`) will add a "hide this post" switch.
  - Hidden posts are stored as a list of post IDs in KV.
- **Fallback:** if the token lapses, the Gallery shows the static "Follow along" strip instead of a broken grid. The Worker emails an alert through Cloudflare Email Routing.
- **Compliance:** follow Meta's Platform Terms. Keep the permalink on each post and the Instagram attribution.

## Zero-code alternative
Paste official Instagram embed codes for 3 to 6 hand-picked posts. This needs no API, but someone has to update it by hand.

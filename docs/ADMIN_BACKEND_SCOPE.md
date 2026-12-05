# Admin backend: scope (draft v1, Dec 4, 2026)

## Goal
Ms. Faye (and anyone she trusts) can update the website from a phone in minutes, with no code, no developer and no monthly bill. Every change is reversible.

## What it is NOT
- **Not a replacement for Akada.** Registration, tuition, billing and family accounts stay in Akada. The site links to Akada's class-signup URLs, which are stored per class in the admin.
- **Not a ticketing system.** Recital tickets stay on StageStubs. The admin stores the event link.
- **Not a donation processor.** Giving goes through a hosted processor. Which one is still to be decided: Square, PayPal Giving Fund, Givebutter or Stripe Payment Links are the options. The admin stores the links and the campaign copy.

## What changes most often (ranked, to confirm with Faye)
1. **Enrollment status and season dates.** For example, the "Fall 2026 enrollment closes in January 2027" banner that is currently on Facebook.
2. **Class schedule.** Class, style, ages, time, teacher, Akada link, and whether it's open, waitlisted or full.
3. **Announcements:** closures, master classes, recital news.
4. **Gallery photos and videos** after picture day and the recital.
5. **Teachers:** new faculty, bios, headshots.
6. **Recital:** title, date, ticket link, program.
7. **FAQ, prices and financial aid wording.**
8. **Site settings:** phone, email, social links, Instagram feed on or off, hidden posts.

## Recommended stack: Cloudflare only, $0
| Layer | Choice | Why |
|---|---|---|
| Login | **Cloudflare Access** on `/admin/*`, using one-time PINs sent by email | No passwords to manage. Free for up to 50 users. Faye signs in with her email. |
| App | Cloudflare **Pages Functions** (Workers) serving a small admin UI | Same project as the site; one deploy. |
| Data | **D1** (SQLite) | Relational data (classes ↔ teachers); free tier is plenty. |
| Images | **R2** plus resizing in the browser before upload (web size and thumbnail) | Avoids paying for Cloudflare Images. |
| Public site | Pages that read JSON endpoints (`/api/classes`, …) at build time, with a publish button that triggers a rebuild through a Deploy Hook. Or the pages render live from D1. | Keeps the public site static and fast. |
| Audit | `changes` table: who changed what and when, plus the previous value | Undo for any change. |
| Alerts | Cloudflare Email Routing → Faye and an admin | Form submissions and feed failures. |

Alternative considered: a Git-based CMS such as Decap or Sveltia, which commits to GitHub.
- **For:** cheaper to build.
- **Against:** every editor needs a GitHub account, and edits show up as commits. That's too much friction for non-technical staff, so we rejected it as the primary option. It's still a fine stopgap.

## Content model (first pass)
- `season` (id, name, starts, ends, enrollment_status [open, waitlist, closed], banner_text)
- `class` (id, season_id, title, style, age_min, age_max, weekday, start, end, room, teacher_id, akada_url, status, sort)
- `teacher` (id, name, role, styles, bio, photo_key, sort, visible)
- `announcement` (id, title, body, starts_at, ends_at, placement [banner, home, news])
- `album` (id, title, kind [picture-day, stage, class], date) and `photo` (id, album_id, r2_key, w, h, alt, consent_ok, hidden)
- `video` (id, youtube_id, title, meta, sort, featured)
- `recital` (id, year, title, date, venue, ticket_url, program_url, note)
- `faq` (id, q, a, sort)
- `settings` (key, value): phone, email, social URLs, ig_feed_enabled, hidden_ig_posts
- `inquiry` (id, kind [trial, question, volunteer], name, email, phone, child_age, message, created_at, status). Trial-class requests from the site land here and are emailed.

## Roles
- **Owner (Faye):** everything.
- **Editor (staff):** content, but not settings or user management.
- **Admin (Rhoden or a developer):** settings and users.

Cloudflare Access controls who can sign in; a `users` table maps each email to a role.

## Privacy and safety
- **Photos:** every upload asks the uploader to tick "Parent/guardian permission on file". Unticked photos stay hidden.
- **Takedowns:** a "Take down" button hides a photo everywhere within a minute. It's paired with the takedown note on the public Gallery.
- **Inquiries** contain parents' contact details:
  - Only Owners and Admins can see them.
  - They're deleted automatically after 12 months.
  - No inquiry data goes into analytics.

## Phases
| Phase | Scope | Rough effort |
|---|---|---|
| 0 | Prerequisites: pick the design direction, move the code into the GitHub repo, set up Wrangler and the Cloudflare project, decide on the domain | 0.5 day |
| 1 (MVP) | Access login, seasons with the enrollment banner, classes plus the class finder, announcements, FAQ, settings, audit and undo, publish | 3–4 days |
| 2 | Teachers, gallery upload with consent checkbox and takedown, videos | 2–3 days |
| 3 | Recital module, inquiry inbox and email, Instagram feed Worker with hide switch | 2–3 days |
| 4 | Polish: phone-first admin UX review with Faye, accessibility pass, a one-page "how to" guide for staff | 1 day |

## Open questions for Faye (only the ones that change the build)
1. Who besides you will update the site?
2. Which three things do you change most often?
3. Do you want trial-class requests to come to you by email, by text, or both?
4. Is there an Akada link for each class, or one general signup link?

## Addition (Dec 5): homepage marquee
- A single "marquee message" field: 1–2 lines, uppercase, max 18 characters per line.
- Shown as a letterboard sign at the top of the homepage and reused in the Instagram story template.
- Editing shows a preview first.
- Publishing applies the copy red-team checklist from `docs/BRAND.md`.
- Phase 1.

# Decisions, rules and rationale

Read this before changing anything. Newest decisions are at the bottom of each section.

## Non-negotiables
1. **Children's photos**
   - Use only photos that Faye shared directly or that are already public on the school's own website or social accounts.
   - Never put a child's name, age or family relation in file names, alt text or captions.
2. **Rhoden's nephew**
   - Permission to use the nephew's photos (three photos from the public gallery) was given by his mother, confirmed by Rhoden. These are `website/boards/img/dancer-bow-tie.jpg` and `dancer-lollipops.jpg`, and gallery photos g40, g47 and g48.
   - Alt text stays generic: "a young dancer in a bow tie…".
3. **Real-photo promo retired.** A promo video and a "Meet Ms. Faye" variant that used real class photos were withdrawn at Rhoden's request.
   - Only the AI-illustrated kids promo is live.
   - Only the "Meet Ms. Faye" version that uses photos of Faye herself is live.
   - Older Cloudflare deployments still hold the retired versions at hash URLs. Deleting them needs Rhoden's OK; it's still pending.
4. **Faye's privacy**
   - Never ask questions that reveal her age, for example "when and where" a photo was taken.
   - Ask only questions whose answers change a decision.
5. **Rhoden's contact details** never appear on public pages. The feedback "send" buttons deliberately have no recipient: they open WhatsApp or email and let the sender choose.
6. **Quality bar:** nothing should look cheap. One well-placed photo beats three sloppy ones.

## Website
- **Look A, "The Warehouse"**
  - Documentary and gritty; poster typography.
  - Fonts: Big Shoulders Display, Inter Tight, JetBrains Mono.
  - Colors: #141414 ink, #F5F3EE paper, #E6E2DA stone, #DA2A2F red, #F6C445 gold.
- **Look B, "Every Saturday"**
  - Joyful, warm, rounded.
  - Fonts: Bricolage Grotesque, Figtree.
  - Colors: #1B1530 ink, #FBF9F6 paper, #5A3FB8 purple. Pastel chips: #FFD24A, #8DB8FF, #A8DE9A, #F7B3CF, #FFB59A, #C9B8F2.
- **Pages, both looks:** Home, Classes, Teachers, For parents, Recital, Gallery, Give (focused, no main nav), Our story, a phone board and an identity page.
- **Placeholders:** anything in `[brackets]` still needs confirming with Faye.
- **Registration** stays in Akada. The site links to it and does not replace it.
- **Hero photos**
  - Look B: the nephew's lollipop photo as the large tile in a three-photo mosaic. It works because it's one of three and the candy colors match Look B.
  - Look A: Ms. Faye with her class under the "Born to Dance" wall.
  - We tried the nephew alone in Look A's hero and rejected it after review:
    - It contradicted "Seven styles. One floor."
    - It clashed with Look A's documentary style.
    - It removed Faye from the hero.
    - It confused the A/B poll by showing the same child leading both looks.
- **Nephew in Look A:** a framed photo that breaks the top edge of the red "Keep the floor open" giving band on Home. A cutout version was tried and rejected because the edges were jagged.
- **Gallery page** (added Dec 4, 2026)
  - Six class videos from YouTube.
  - 58 photos from the public gallery, filterable by Picture day, On stage, and Class and backstage. Four duplicates were removed.
  - A note telling parents how to get a copy of a photo or have one taken down.
  - A "Follow along" strip linking Instagram, Facebook and YouTube.
- **Links into the Gallery:**
  - "Watch a class" on Home → Gallery#videos.
  - Recital "Watch highlights" → Gallery#videos.
  - Recital "See every photo" → Gallery#photos.
- **Footers link YouTube, Instagram and Facebook.** No TikTok or X account exists.

## Marketing kit
- **AI-kids promo, 30s, vertical and wide.** It ends on an end card with these, in order:
  1. Headline.
  2. Gold enroll line.
  3. Class list.
  4. "Ages 2½ to teens, every Saturday in Harlem".
  5. REGISTER TODAY, phone, address and URL.
  6. A QR code to /classes.
- **"Meet Ms. Faye," 45s, vertical and wide**
  - Voice: ElevenLabs "Cecily – Clear and Warm" (voice ID `Uc7anshoV8mdBhDnEZEX`, model eleven_v4).
  - Music: ElevenLabs music.
  - Mix: VO sits about 15.6 dB above the music, loudness normalized to -14 LUFS.
  - The past is shown in black and white; the present resolves into color.
- **Posters, two styles**
  - Style 1, "Clean": tap shoes, contact details, QR code.
  - Style 2, "All the details", with a clear hierarchy:
    1. Brand.
    2. Headline.
    3. Gold enroll line.
    4. Class info.
    5. Red REGISTER TODAY, contact details and QR code.
- **Social posts:** a four-slide carousel, plus a giving post ("GIVE BY DEC 31", QR code to the homepage).
- **QR codes:** /classes is the primary target; the homepage is secondary. Error correction level M, verified by decoding.

## Feedback system (hdw-promo)
- **Static site, no backend.**
  - Answers autosave in the browser (localStorage).
  - Questions are tap-to-answer chips, with "Something else…" for a custom answer.
  - Answers are sent through WhatsApp (`wa.me/?text=`), email (`mailto:`) or copy to clipboard.
- **Sending:** each section has its own send button, plus a "send everything" panel.
- **Share pages:** each piece of content has one so Faye can collect other people's opinions. They don't link back to the hub.
- 2026-12-05 · **Look B palette v2: ink + stage light.** Purple + gold (Omega/Lakers) and pink beside green (AKA) are retired. Yellow is stage light only. Violet is kept only as the House class colour. Tap is Aqua. Basis: discovery plus two blind red-team rounds (8.03 vs 6.68 for the current palette). Record: brand/palette-2026-12-05/DECISION.md.
- 2026-12-05 · **Barre is wood in every look.** Look A's red barre rail broke the standing rule and is fixed. Look A red stays bright, never crimson.
- 2026-12-05 · **Logo switcher lives only on a separate staging build** (`build.py --logos` → website/dist-logos, deployed as a preview branch). The main review site Ms. Faye uses stays logo-free until Rhoden picks.
- 2026-12-05 · **THE is centred over the H** in all logo lockups (Rhoden).
- 2026-12-05 · **Promo hub content pages get a top nav** (Rhoden): '← All content' back to the hub section, plus links to the other content pages. Replaces the earlier rule that share pages don't link back to the hub.
- 2026-12-05 · **Feedback messages carry the sender's name** (Rhoden): several people send feedback, so every send box asks 'Your name' (remembered across pages) and messages read 'HDW feedback / From: <name>'. The hub no longer labels everything as from Ms. Faye.
- 2026-12-05 · **One staging site** (Rhoden): the logo switcher moves into hdw-review behind a ?logo= link (hidden on Ms. Faye's plain link), adds the school's current logo for comparison, and the logos.hdw-review preview is retired.
- 2026-12-05 · **Top 5:** Spotlight Stage, Gate A, Stencil, Wordmark + symbol (Barre H / Gates Up merged), the Wood A.
- 2026-12-05: School details come in through hdw-promo /details/ (and Send buttons on every feedback box) → Apps Script web app → Sheet + Drive folder in Rhoden's Drive. Chosen over email (long answers get cut off, attachments are awkward) and over Cloudflare storage (needs a settings change and an access key). Claude reads it through the Google connectors. See marketing/intake/MAP.md.
- 2026-12-05: Krystal's feedback: Mr. Conrad's 1:00 classes are now listed as "Hip-Hop & House"; the Teachers page gains an "Assistant teachers" row of smaller photos, filled from the intake form.
- 2026-12-05: Motion layer built from the proposal doc for both looks (Rhoden asked for all of it, so Sprint 2 was built for both looks instead of waiting for the pick). Placeholders instead of guesses where the school hasn't answered: recital countdown waits for the date; Give 'what it pays for' lines are bracketed.
- 2026-12-06: Gallery redesign (both looks, built by website/build/gallery_v2.py): sticky section bar (Videos / Picture day / On stage / In class) that shows where you are; videos play on the page (youtube-nocookie) instead of leaving for YouTube; each section previews 8 photos with "Show all"; recital names and dates on On stage; lightbox stays inside a section and captions "On stage · 2 of 8"; a parent note on asking for a photo to come down. Phone page goes from ~25,600 px to ~6,300 px.
- 2026-12-06: Photo red-team, both looks. Broadway section now shows real headshots of Lawrence Leritz and Taeler Cyrus (from the school's own master-class listings) instead of class photos captioned with their names. Recital mosaic: the blurry backstage photo (kids facing a door) is replaced by a recital-bouquet moment, the tap trio is cropped tighter, and on phones the mosaic becomes one wide photo plus a 2x2 grid instead of thin slivers. Story heroes no longer repeat the archive photo shown lower on the same page (A: Ms. Faye teaching today; B: Ms. Faye under the Born to Dance wall). B Teachers' class tiles use a class photo instead of a teacher headshot. Gallery: dropped a letterboxed near-duplicate and a 360 px blurry photo, moved the team photo and the sticker-covered photo out of the previews, and added four class photos from the live site. The nephew's photos are unchanged.
- 2026-12-06: Spanish side project (i18n/): all visitor-facing copy from both looks is extracted into i18n/catalog.json with Spanish translations, a glossary and a checker. US/Latin American Spanish, *usted* when addressing parents, names and show titles kept in English. Not wired into the site yet; needs a native-speaker review and the placeholders re-translated once confirmed. See i18n/README.md.
- 2026-12-06: Videos play on the page everywhere, not just the gallery. One site-wide player (motion.py JS5) opens any data-yt or YouTube watch link over a dark underlay, with prev/next, an up-next strip, arrow keys, the phone back button closing it, and focus kept inside. The play-button tiles on Home and Recital were dead (not links); they now play the June 2026 dress rehearsal, relabelled honestly (the site never had a recital reel or 60-second recap). 'Watch a class' and 'Watch highlights' open the player in place. Video list: website/build/videos.py; board patch: website/build/video_links.py.
- 2026-12-06: Add-to-calendar is now a menu: Apple Calendar (iCal), Google Calendar, Outlook.com, Outlook (work or school) and a plain .ics download. Same event everywhere (next Saturday 9:30 a.m.–2 p.m. at Mott Hall); the .ics uses UTC times so every app reads it the same, and Outlook links carry New York's offset for that date.
- 2026-12-06: Production readiness pass. Every dead link fixed (Enroll → the school's Akada class list, which matches the site's 13 classes); ticket alert is an email link (no list exists yet); production build added (prod.py) with a strict placeholder gate; Safari reveal safety net; axe-clean on every page of both sites; tested in Chromium, WebKit and Firefox. See docs/PRODUCTION_READINESS.md and the review doc.
- 2026-12-06: Production readiness review recorded in docs/PRODUCTION_READINESS.md (live doc linked inside). Launch stays gated by `prod.py --strict`; Square site stays untouched two weeks after cutover for one-step DNS rollback.

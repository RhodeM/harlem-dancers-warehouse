# Sprint plan (updated Dec 4, 2026)

## Hotfix (done Dec 4)
Rhoden rejected logo v1, "This way up". He found it fine but uninspired: not tied to the soul of the organization.
- He also flagged the rejected "Hand in hand" sketch: it could read as phallic. That's unacceptable for a children's nonprofit.
- I took the logo section off Faye's review hub and took down the /logo/ page and the sketch sheet.
- Both concept sites are back to their previous headers.
- The v1 files are archived in `brand/archive-v1-rejected/` for the record. Don't reuse them.

## Sprint 6: Logo v2 (its own sprint, next)
**Brief:** the mark has to carry the soul of the place, not a pun on the name.

**Truths to mine:**
- Someone believed in a shy kid at the Y. At 12 she was teaching the kids on her block.
- She trained at Ailey and Graham.
- She built her first studio by hand in an Atlanta warehouse and grew it to about 800 students.
- Now she does the same for Harlem: dance as protection and a path.
- "Born to dance" is on the studio wall.

**Process:**
1. Write a one-page soul brief.
2. Develop at least 3 territories, each tied to one truth.
3. Red-team every territory.
4. Rhoden approves.
5. Only then does Faye see anything.

**New safeguarding red-team (mandatory for any mark, illustration or pictogram):**
- Test every shape upright, rotated 90° and 180°, mirrored, as a solid silhouette, and blurred to 16 px.
- Reject anything that could read as a body part or as something sexual.
- Reject any depiction of physical contact between an adult and a child.
- Reject anything that reads as restroom or medical signage.
- Get a second read from someone who hasn't seen the concept.

## Sprint 7: Website additions (both looks)
1. **"What's on" page.** A digest, not a calendar grid.
   - **Up next:** featured events with dates, such as the recital, enrollment deadlines and master classes.
   - **The year at HDW:** the annual rhythm, covering enrollment windows, first day, picture day, breaks and the recital.
   - **Saturday at a glance:** the class timetable by age, generated from the same class data as the class finder.
   - **Calendar buttons:** "Add to calendar" (.ics) on every event, and a **subscribe link** so families' phones update on their own.
   - **Push-back:**
     - No month-grid calendar. Sparse grids look empty and work badly on phones.
     - No "daily schedule." Classes run only on Saturdays, so a Saturday timetable is the honest version.
2. **Films on the site.**
   - "Meet Ms. Faye" goes in Home's founder section (click to play) and in the Our Story hero.
   - The AI-illustrated promo goes in Gallery under a new "Our films" heading and in the share kit.
   - **Push-back:** don't put the illustrated ad in the Home hero. Real photos and real clips earn more trust on the site itself.
3. **Tell a family (share and refer).**
   - One component on Home, Classes, What's on and Gallery, and after a trial-class request.
   - On phones it opens the device's own share sheet, which covers Instagram and TikTok DMs. There are also explicit buttons for WhatsApp, text, email, Facebook and copy link, plus a QR code for in person.
   - A pre-written message comes with it.
   - **Push-back:** no form that collects a friend's name, email or phone. It raises privacy and consent problems, risks spam-law trouble, and puts data about other people's kids in our system. Families share from their own phones instead, and we measure it with referral links (`?ref=`) and a "How did you hear about us?" question.
4. **Spread the word kit** (a page, linked from Give and the footer).
   - Includes the promo films, posters (both styles), story posts, the giving post, and a **printable flyer** (letter-size PDF with QR tear-off tabs) for laundromats, barbershops, churches and community boards.
   - Every item has share and download buttons.

## Admin backend: additions to the scope
- **Phase 1:** `event` table (title, date or recurring annual rule, featured flag, link, audience) and the .ics feed. Both feed What's on and the homepage banner.
- **Phase 2:** media library for the share kit (videos, flyers, posts, with download and share), plus film placements.
- **Phase 3:** referral codes plus "how did you hear" reporting; trial-request attribution.

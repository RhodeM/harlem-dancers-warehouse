# Website details intake: where answers go

**Form:** https://hdw-promo.pages.dev/details/ (source `marketing/review-hub/details/`, questions in `schema.js`).
**Storage (Rhoden's Drive, rhoden@cariclub.com):**
- Folder "HDW website details (from the school)": `16NPPwR47bfjz2n6mXNzO2P-Vw5AQSSYy`
- Sheet "HDW website details · answers": `1UUTYV5ifJAQkHII8q-RNiLBz4nyIc6MlUF1VxncvN7E`. Tab **Answers** has one row per answer (Received, Submission, From, Section, Field, Question, Answer). Tab **Submissions** has one row per send, with the raw JSON.
- Uploads: folder `1wdOXhADPMoXnSOtZoo1lZB3AE_3LMR2T`, one subfolder per send ("date · sender · id"). Each file's description is the form field it came from.
- Receiver: Apps Script project "HDW website details intake" (web app URL in `marketing/review-hub/intake.js`) (source `marketing/intake/Code.gs`), deployed as a web app that runs as Rhoden and that anyone can post to. It is write-only.

**Reading answers:** use the Google Sheets connector (`get_values` on `Answers!A:G`) and Drive (`search_files` with `'1wdOXhADPMoXnSOtZoo1lZB3AE_3LMR2T' in ancestors`, then `download_file_content`). Several sends are normal. For each field, the latest row wins.

**Hub feedback:** every feedback box on hdw-promo (hub + share pages) also has a Send button that writes to the same **Answers** tab. Section is "HDW feedback · …" and Field is `<form>.<question>`.

## Field → website placeholder
| Field | Placeholder(s) it replaces | Pages |
|---|---|---|
| schedule_ok, tba_teacher, conrad_house | class data (`all`/`classes` arrays), "[Teacher TBA]" | Home, Classes, Teachers, phone mockups |
| beginners, adults, trial, class_size | "[Confirm: beginners…]", "[Adult and senior classes…]", "[Trial-class policy…]", "[Typical class size…]" | Parents, Home, Teachers |
| tyrone, teach_email, tweetie_bio, tweetie_photo | "[Which Saturday classes he drums for…]", "[Email for teaching inquiries…]", "[Bio to collect from Tweetie Boogie…]" | Teachers |
| asst_role, asst.N, asst.N photos, asst_ok | `#assistants` row: "[What assistants do in class…]", "[First name]", "[Classes they help in]". **Publish a photo only if asst_ok = Yes.** | Teachers |
| show_prices, tuition, reg_fee, costume_fee, sibling | "[$ / month]", "[$ once a year]", "[$ / dancer]", "[Tuition per month…]", "[Sibling and financial-aid policy]" | Home, Parents |
| aid, pay_online, makeup | "[Scholarship…policy]", "[Online tuition payment…]", "[Make-up and withdrawal policy…]" | Home, Parents |
| door, dropoff, watch, comms, subs, safety | door/sign-in, drop-off/waiting/pickup, observation, communication/closures, substitute, background-check placeholders | Parents, Teachers |
| elevator, spanish, photo_release, shy_note | elevator note, Spanish help, "[Photo policy…]", "[A short note from Ms. Faye…]" | Parents |
| r_date … recital_files | every "[… to confirm]" on the Recital page, "[2027 RECITAL TITLE]", "[Saturday, June __, 2027]", 2025/2026 show sentences | Recital, Home |
| give_platform, give_link, gift_25/50/100/250, sponsors, volunteer | "[Zeffy or Givebutter]", "[What it funds…]", "[Sponsor levels…]", "[Recital-day and Saturday help…]" | Give |
| board, ein, reports, report_files, story_fix | "[Names to add]", "[Links to add]", "[To add]" (EIN), timeline fixes | Our story |
| quotes.N, quotes_ok | "[Parent quote…]", "[FIRST NAME]", "[AGE]". **Use only if quotes_ok = Yes.** | Home |
| contact_ok, email_pick, dec_line | footer contact block (phone/address; which email parents use; our footer currently shows the Gmail address); "Enrollment open through December" on video/flyers | All, marketing |
| files, photos_ok, links, notes | source material. **Use child photos only if photos_ok = Yes** (and the AGENTS.md privacy rule) | n/a |

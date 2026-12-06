/* Every placeholder on the new website, as questions. `on` names the page(s) each section fills in.
   Field ids are stable: answers in the Sheet use them, and marketing/intake/MAP.md maps them to the site. */
window.HDW_DETAILS = [
  { id: 'you', mins: 1, title: 'About you', intro: 'So we know who sent this and who to ask if something isn’t clear.', fields: [
    { id: 'from', type: 'text', label: 'Your name', required: true, auto: 'name' },
    { id: 'role', type: 'text', label: 'Your role at the school', ph: 'For example: project lead' },
    { id: 'contact', type: 'text', label: 'Best email or phone for quick follow-up questions', auto: 'email' }
  ]},

  { id: 'classes', mins: 4, title: 'Classes and teachers', on: [['Classes', 'classes'], ['Teachers', 'teachers']], intro: 'What parents see when they look for a class.', fields: [
    { id: 'schedule_ok', essential: true, type: 'choice', label: 'Is the Saturday schedule on the website right?', hint: 'Open the Classes page to check times, ages and teachers.', opts: ['Yes, all correct', { label: 'Some changes', ask: 'What should change? Class, time, ages or teacher.' }] },
    { id: 'tba_teacher', essential: true, type: 'text', label: 'Who teaches Tap & Ballet for ages 10–12 at 1:00?' },
    { id: 'conrad_house', suggestPick: 'Part of his hip-hop classes', know: 'Your current site lists “House and Hip-Hop” as one style.', type: 'choice', label: 'Mr. Conrad’s house dance: is it part of his hip-hop classes, or a class of its own?', hint: 'The website now lists his 1:00 classes as “Hip-Hop & House.”', opts: ['Part of his hip-hop classes', { label: 'A class of its own', ask: 'Time and ages' }, { label: 'Something else', ask: 'Tell us more' }] },
    { id: 'beginners', type: 'choice', label: 'Are beginners welcome in every class?', opts: ['Yes, every class', { label: 'Some classes only', ask: 'Which classes need experience?' }] },
    { id: 'adults', type: 'choice', label: 'Are there classes for adults or seniors?', opts: ['No, ages 2 to 18 only', { label: 'Yes', ask: 'Which classes, when and for whom' }] },
    { id: 'trial', essential: true, type: 'choice', label: 'Can a child try a class before signing up?', opts: ['Yes, free', { label: 'Yes, for a fee', ask: 'How much?' }, 'No'] },
    { id: 'class_size', type: 'text', label: 'Typical class size, and how many adults are in the room', ph: 'For example: about 12 dancers, 1 teacher and 1 assistant' },
    { id: 'tyrone', type: 'text', label: 'Which Saturday classes does Tyrone Owusu Slater drum for?' },
    { id: 'teach_email', kind: 'email', suggest: ['info@theharlemdancerswarehouse.org'], type: 'text', label: 'Email address for people who want to teach at the school' },
    { id: 'tweetie_bio', type: 'long', label: 'Tweetie Boogie’s bio', hint: 'Training, credits and how they came to the school. A few sentences is plenty.' },
    { id: 'tweetie_photo', type: 'files', accept: 'image/*', label: 'A photo of Tweetie Boogie', hint: 'A clear, well-lit photo where they’re the only person in the picture.' }
  ]},

  { id: 'assistants', mins: 3, title: 'Assistant teachers', on: [['Teachers', 'teachers']], intro: 'New this week, from your feedback: a row of smaller photos under the teachers, with first names only.', fields: [
    { id: 'asst_role', type: 'long', label: 'What do assistants do in class?', ph: 'For example: help the youngest dancers line up, lead warm-ups, demonstrate steps' },
    { id: 'asst', type: 'people', label: 'Your assistants', hint: 'First name, the classes they help in, and a photo. Add as many as you have.', max: 10 },
    { id: 'asst_ok', type: 'check', label: 'Every assistant has agreed to have their photo and first name on the website. For anyone under 18, a parent or guardian has agreed too.', hint: 'We’ll only post assistants you’ve checked this for.' }
  ]},

  { id: 'tuition', mins: 3, title: 'Tuition and paying', on: [['Home', 'home'], ['For parents', 'parents']], intro: 'Parents look for this first. If you’d rather not list prices, tell us and the site will say “call us.”', fields: [
    { id: 'show_prices', essential: true, type: 'choice', label: 'Should the website show prices?', opts: ['Yes, show them', 'No, ask parents to call'] },
    { id: 'tuition', essential: true, kind: 'money', type: 'text', label: 'Tuition', ph: 'For example: $__ a month, or $__ a semester' },
    { id: 'reg_fee', kind: 'money', type: 'text', label: 'Registration fee', ph: 'For example: $__ once a year' },
    { id: 'costume_fee', kind: 'money', know: 'Your current site mentions a costume fee and a recital fee for each child.', type: 'text', label: 'Recital costume fee', ph: 'For example: $__ per dancer' },
    { id: 'sibling', type: 'text', label: 'Sibling discount', ph: 'For example: 10% off for a second child' },
    { id: 'aid', type: 'multi', label: 'Is there help for families who can’t pay full tuition?', opts: ['Scholarships', 'Sliding scale', 'Payment plans', 'None right now'], ask: 'How do families ask for it?' },
    { id: 'pay_online', suggestPick: 'Yes, through Akada', know: 'Your current site sends families to Akada to register.', type: 'choice', label: 'Can families pay tuition online?', opts: ['Yes, through Akada', { label: 'Yes, another way', ask: 'How?' }, 'No'] },
    { id: 'makeup', type: 'long', label: 'Make-up classes and withdrawals', hint: 'What happens if a child misses a class, and how families leave or get a refund.' }
  ]},

  { id: 'saturdays', mins: 5, title: 'Saturdays: drop-off, safety and staying in touch', on: [['For parents', 'parents'], ['Teachers', 'teachers']], intro: 'The practical things a new family needs before their first Saturday.', fields: [
    { id: 'door', essential: true, type: 'long', label: 'Which door families use on Saturdays, and where to sign in' },
    { id: 'dropoff', essential: true, type: 'long', label: 'Drop-off and pickup', hint: 'When children can be dropped off, where parents can wait, and who can pick up.' },
    { id: 'watch', type: 'long', label: 'Can parents watch class? Are there viewing days?' },
    { id: 'comms', essential: true, suggest: ['Email', 'Text messages', 'Akada messages', 'Instagram'], append: true, type: 'long', label: 'How the school reaches parents', hint: 'Email, text or Akada, and how closures and bad-weather days are announced.' },
    { id: 'subs', type: 'long', label: 'When a teacher is out, who covers the class and how are parents told?' },
    { id: 'safety', essential: true, why: 'Parents of young children look for this before anything else.', type: 'long', label: 'Background checks and child-safety training for teachers and assistants' },
    { id: 'elevator', type: 'choice', label: 'Is there an elevator to the 4th floor on Saturdays?', hint: 'Families with strollers or wheelchairs will ask.', opts: ['Yes', 'No', 'Not sure'], ask: 'Anything families should know?' },
    { id: 'spanish', type: 'multi', label: 'Help in Spanish', opts: ['Someone at the school speaks Spanish', 'Forms in Spanish', 'Not right now'] },
    { id: 'photo_release', essential: true, type: 'choice', label: 'Do families sign a photo permission form when they register?', hint: 'This decides whether we can show class photos on the website and in posts.', opts: ['Yes, every family', 'Some families', 'No', 'Not sure'] },
    { id: 'shy_note', type: 'long', label: 'A short note from Ms. Faye on how teachers help new and shy dancers', hint: 'Two or three sentences, in her words if possible.' }
  ]},

  { id: 'recital', mins: 6, title: 'The 2027 recital', on: [['Recital', 'recital']], intro: 'Fill in what’s decided and skip the rest. You can send more later.', fields: [
    { id: 'r_date', essential: true, suggest: ['Saturday, June 19, 2027', 'Saturday, June 26, 2027'], know: 'Recent recitals: June 22, 2024 · June 28, 2025 · June 20, 2026, all on a Saturday in late June.', type: 'text', label: 'Date', ph: 'Saturday, June __, 2027' },
    { id: 'r_time', type: 'text', label: 'Show time' },
    { id: 'r_place', essential: true, suggest: ['Mott Hall High School, 6 Edgecombe Ave'], know: 'The 2024, 2025 and 2026 recitals were at Mott Hall High School.', type: 'text', label: 'Theater or venue, with address' },
    { id: 'r_title', type: 'text', label: 'Title or theme' },
    { id: 'tickets', type: 'long', label: 'Tickets', hint: 'Price, the date they go on sale, and whether dancers’ families can buy first.' },
    { id: 'dress', type: 'long', label: 'Dress rehearsal', hint: 'Date, time and where to drop off.' },
    { id: 'extra_reh', type: 'long', label: 'Any extra rehearsal dates' },
    { id: 'call_time', type: 'long', label: 'Show day for dancers', hint: 'Call time, where dancers wait backstage, and pickup after the show.' },
    { id: 'costume', type: 'long', label: 'Costumes', hint: 'Fee, what it covers, and fitting dates.' },
    { id: 'hair', type: 'long', label: 'Hair and makeup guidance' },
    { id: 'snacks', type: 'text', label: 'Water and snacks backstage' },
    { id: 'leave_home', type: 'text', label: 'Anything dancers should leave at home' },
    { id: 'filming', type: 'long', label: 'Filming during the show, and whether an official video is shared' },
    { id: 'access', type: 'long', label: 'Wheelchair access and accessible seating' },
    { id: 'performers', know: 'Your current site mentions a recital fee for each child.', type: 'long', label: 'Who performs', hint: 'Every class, or only some? Any fee to take part?' },
    { id: 'program_ads', type: 'long', label: 'Ads in the printed program', hint: 'Price and how a business can buy one.' },
    { id: 'recital_cost', type: 'long', label: 'What a recital costs the school, and what a gift covers' },
    { id: 'show_2026', know: 'Your gallery calls it “Ain’t No Stoppin’ Us Now,” June 20, 2026.', type: 'long', label: 'The 2026 show in a sentence or two', hint: 'The theme, a standout moment, how many dancers performed.' },
    { id: 'show_2025', know: 'Your gallery calls it “Dance Guide,” June 28, 2025.', type: 'long', label: 'The 2025 show in a sentence or two' },
    { id: 'recital_files', type: 'files', label: 'Programs, flyers or photos from past recitals', hint: 'We’ll pull dates and details from these.' }
  ]},

  { id: 'give', mins: 3, title: 'Giving', on: [['Give', 'give']], intro: 'The Give page shows what each gift pays for. Real examples work best.', fields: [
    { id: 'give_platform', suggestPick: 'Zeffy', know: 'Your current site already has a Zeffy donation form.', type: 'choice', label: 'Where do people donate online?', opts: ['Zeffy', 'Givebutter', { label: 'Somewhere else', ask: 'Where?' }, 'Nowhere yet'] },
    { id: 'give_link', essential: true, kind: 'url', suggest: ['https://www.zeffy.com/en-US/donation-form/inspiring-harlems-youth-through-dance-discipline-and-opportunity'], know: 'This is the Zeffy form on your current site.', type: 'text', label: 'Donation link', ph: 'https://' },
    { id: 'gift_25', type: 'text', label: 'What does a $25 gift pay for?', ph: 'For example: a pair of tap shoes for a student who needs them' },
    { id: 'gift_50', type: 'text', label: 'What does a $50 gift pay for?', ph: 'For example: a month of classes for one dancer' },
    { id: 'gift_100', type: 'text', label: 'What does a $100 gift pay for?' },
    { id: 'gift_250', type: 'text', label: 'What does a $250 gift pay for?', ph: 'For example: a recital costume' },
    { id: 'sponsors', type: 'long', label: 'Sponsor levels and how sponsors are thanked' },
    { id: 'volunteer', type: 'long', label: 'Ways to help on recital day and on Saturdays' }
  ]},

  { id: 'records', mins: 2, title: 'Our story and the school’s records', on: [['Our story', 'story']], intro: 'Funders look for these before they give.', fields: [
    { id: 'board', type: 'long', label: 'Board of directors', hint: 'Names and roles, for example: Jane Smith, Treasurer.' },
    { id: 'ein', why: 'Funders and donors look for it to confirm the school is a registered nonprofit.', hint: 'It’s on the IRS letter that confirmed the school’s 501(c)(3) status, and in your Zeffy account settings.', type: 'text', label: 'Tax ID (EIN)', ph: '__-_______' },
    { id: 'reports', type: 'long', label: 'Links to the IRS Form 990 or annual report', hint: 'Or upload them below.' },
    { id: 'report_files', type: 'files', accept: '.pdf,image/*', label: 'Form 990 or annual report files' },
    { id: 'story_fix', type: 'long', label: 'Anything in Ms. Faye’s story that should change?', hint: 'Dates, names, schools, anything.' }
  ]},

  { id: 'quotes', mins: 3, title: 'Parent quotes', on: [['Home', 'home']], intro: 'Short quotes from parents, collected at Saturday pickup. First names only.', fields: [
    { id: 'quotes', type: 'quotes', label: 'Quotes', hint: 'For example: what changed for their child, recital day, or the teachers.', max: 4 },
    { id: 'quotes_ok', type: 'check', label: 'Each parent agreed to be quoted on the website with their first name.' }
  ]},

  { id: 'check', mins: 1, title: 'Quick checks', intro: 'These already appear on the website, videos and posts.', fields: [
    { id: 'contact_ok', essential: true, type: 'choice', label: 'Is this right? (929) 358-5330 · 6 Edgecombe Ave, 4th floor, New York, NY 10030', opts: ['All correct', { label: 'Something’s wrong', ask: 'What should it say?' }] },
    { id: 'email_pick', essential: true, type: 'choice', label: 'Which email address should parents write to?', know: 'Your current site uses info@theharlemdancerswarehouse.org on most pages and the Gmail address once.', opts: ['info@theharlemdancerswarehouse.org', 'theharlemdancerswarehouse@gmail.com', { label: 'Another address', ask: 'Which one?' }] },
    { id: 'dec_line', type: 'choice', label: '“Enrollment open through December” is on the promo video and flyers. In January it will be out of date.', opts: ['Keep it for now', { label: 'Use a different date', ask: 'What date?' }, 'Take it off'] }
  ]},

  { id: 'files', mins: 2, title: 'Files and anything else', intro: 'Send anything that answers questions above: schedules, handbooks, registration forms, flyers, photos. We’ll pull the details out so you don’t have to type them.', fields: [
    { id: 'files', type: 'files', label: 'Upload files', hint: 'Photos, PDFs, Word files or spreadsheets, up to 25 MB each. For videos, paste a link below instead.' },
    { id: 'photos_ok', type: 'check', label: 'If any photos show children, their families signed the photo permission form.' },
    { id: 'links', type: 'long', label: 'Links', hint: 'Google Drive or Dropbox folders, videos, anything online.' },
    { id: 'notes', type: 'long', label: 'Anything else' }
  ]}
];

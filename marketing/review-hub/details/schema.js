/* Every placeholder on the new website, as questions. `on` names the page(s) each section fills in.
   Field ids are stable: answers in the Sheet use them, and marketing/intake/MAP.md maps them to the site. */
window.HDW_DETAILS = [
  { id: 'you', title: 'About you', intro: 'So we know who sent this and who to ask if something isn’t clear.', fields: [
    { id: 'from', type: 'text', label: 'Your name', required: true, auto: 'name' },
    { id: 'role', type: 'text', label: 'Your role at the school', ph: 'For example: project lead' },
    { id: 'contact', type: 'text', label: 'Best email or phone for quick follow-up questions', auto: 'email' }
  ]},

  { id: 'classes', title: 'Classes and teachers', on: [['Classes', 'classes'], ['Teachers', 'teachers']], intro: 'What parents see when they look for a class.', fields: [
    { id: 'schedule_ok', type: 'choice', label: 'Is the Saturday schedule on the website right?', hint: 'Open the Classes page to check times, ages and teachers.', opts: ['Yes, all correct', { label: 'Some changes', ask: 'What should change? Class, time, ages or teacher.' }] },
    { id: 'tba_teacher', type: 'text', label: 'Who teaches Tap & Ballet for ages 10–12 at 1:00?' },
    { id: 'conrad_house', type: 'choice', label: 'Mr. Conrad’s house dance: is it part of his hip-hop classes, or a class of its own?', hint: 'The website now lists his 1:00 classes as “Hip-Hop & House.”', opts: ['Part of his hip-hop classes', { label: 'A class of its own', ask: 'Time and ages' }, { label: 'Something else', ask: 'Tell us more' }] },
    { id: 'beginners', type: 'choice', label: 'Are beginners welcome in every class?', opts: ['Yes, every class', { label: 'Some classes only', ask: 'Which classes need experience?' }] },
    { id: 'adults', type: 'choice', label: 'Are there classes for adults or seniors?', opts: ['No, ages 2 to 18 only', { label: 'Yes', ask: 'Which classes, when and for whom' }] },
    { id: 'trial', type: 'choice', label: 'Can a child try a class before signing up?', opts: ['Yes, free', { label: 'Yes, for a fee', ask: 'How much?' }, 'No'] },
    { id: 'class_size', type: 'text', label: 'Typical class size, and how many adults are in the room', ph: 'For example: about 12 dancers, 1 teacher and 1 assistant' },
    { id: 'tyrone', type: 'text', label: 'Which Saturday classes does Tyrone Owusu Slater drum for?' },
    { id: 'teach_email', type: 'text', label: 'Email address for people who want to teach at the school' },
    { id: 'tweetie_bio', type: 'long', label: 'Tweetie Boogie’s bio', hint: 'Training, credits and how they came to the school. A few sentences is plenty.' },
    { id: 'tweetie_photo', type: 'files', accept: 'image/*', label: 'A photo of Tweetie Boogie', hint: 'A clear, well-lit photo where they’re the only person in the picture.' }
  ]},

  { id: 'assistants', title: 'Assistant teachers', on: [['Teachers', 'teachers']], intro: 'New this week, from your feedback: a row of smaller photos under the teachers, with first names only.', fields: [
    { id: 'asst_role', type: 'long', label: 'What do assistants do in class?', ph: 'For example: help the youngest dancers line up, lead warm-ups, demonstrate steps' },
    { id: 'asst', type: 'people', label: 'Your assistants', hint: 'First name, the classes they help in, and a photo. Add as many as you have.', max: 10 },
    { id: 'asst_ok', type: 'check', label: 'Every assistant has agreed to have their photo and first name on the website. For anyone under 18, a parent or guardian has agreed too.', hint: 'We’ll only post assistants you’ve checked this for.' }
  ]},

  { id: 'tuition', title: 'Tuition and paying', on: [['Home', 'home'], ['For parents', 'parents']], intro: 'Parents look for this first. If you’d rather not list prices, tell us and the site will say “call us.”', fields: [
    { id: 'show_prices', type: 'choice', label: 'Should the website show prices?', opts: ['Yes, show them', 'No, ask parents to call'] },
    { id: 'tuition', type: 'text', label: 'Tuition', ph: 'For example: $__ a month, or $__ a semester' },
    { id: 'reg_fee', type: 'text', label: 'Registration fee', ph: 'For example: $__ once a year' },
    { id: 'costume_fee', type: 'text', label: 'Recital costume fee', ph: 'For example: $__ per dancer' },
    { id: 'sibling', type: 'text', label: 'Sibling discount', ph: 'For example: 10% off for a second child' },
    { id: 'aid', type: 'multi', label: 'Is there help for families who can’t pay full tuition?', opts: ['Scholarships', 'Sliding scale', 'Payment plans', 'None right now'], ask: 'How do families ask for it?' },
    { id: 'pay_online', type: 'choice', label: 'Can families pay tuition online?', opts: ['Yes, through Akada', { label: 'Yes, another way', ask: 'How?' }, 'No'] },
    { id: 'makeup', type: 'long', label: 'Make-up classes and withdrawals', hint: 'What happens if a child misses a class, and how families leave or get a refund.' }
  ]},

  { id: 'saturdays', title: 'Saturdays: drop-off, safety and staying in touch', on: [['For parents', 'parents'], ['Teachers', 'teachers']], intro: 'The practical things a new family needs before their first Saturday.', fields: [
    { id: 'door', type: 'long', label: 'Which door families use on Saturdays, and where to sign in' },
    { id: 'dropoff', type: 'long', label: 'Drop-off and pickup', hint: 'When children can be dropped off, where parents can wait, and who can pick up.' },
    { id: 'watch', type: 'long', label: 'Can parents watch class? Are there viewing days?' },
    { id: 'comms', type: 'long', label: 'How the school reaches parents', hint: 'Email, text or Akada, and how closures and bad-weather days are announced.' },
    { id: 'subs', type: 'long', label: 'When a teacher is out, who covers the class and how are parents told?' },
    { id: 'safety', type: 'long', label: 'Background checks and child-safety training for teachers and assistants' },
    { id: 'elevator', type: 'choice', label: 'Is there an elevator to the 4th floor on Saturdays?', hint: 'Families with strollers or wheelchairs will ask.', opts: ['Yes', 'No', 'Not sure'], ask: 'Anything families should know?' },
    { id: 'spanish', type: 'multi', label: 'Help in Spanish', opts: ['Someone at the school speaks Spanish', 'Forms in Spanish', 'Not right now'] },
    { id: 'photo_release', type: 'choice', label: 'Do families sign a photo permission form when they register?', hint: 'This decides whether we can show class photos on the website and in posts.', opts: ['Yes, every family', 'Some families', 'No', 'Not sure'] },
    { id: 'shy_note', type: 'long', label: 'A short note from Ms. Faye on how teachers help new and shy dancers', hint: 'Two or three sentences, in her words if possible.' }
  ]},

  { id: 'recital', title: 'The 2027 recital', on: [['Recital', 'recital']], intro: 'Fill in what’s decided and skip the rest. You can send more later.', fields: [
    { id: 'r_date', type: 'text', label: 'Date', ph: 'Saturday, June __, 2027' },
    { id: 'r_time', type: 'text', label: 'Show time' },
    { id: 'r_place', type: 'text', label: 'Theater or venue, with address' },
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
    { id: 'performers', type: 'long', label: 'Who performs', hint: 'Every class, or only some? Any fee to take part?' },
    { id: 'program_ads', type: 'long', label: 'Ads in the printed program', hint: 'Price and how a business can buy one.' },
    { id: 'recital_cost', type: 'long', label: 'What a recital costs the school, and what a gift covers' },
    { id: 'show_2026', type: 'long', label: 'The 2026 show in a sentence or two', hint: 'The theme, a standout moment, how many dancers performed.' },
    { id: 'show_2025', type: 'long', label: 'The 2025 show in a sentence or two' },
    { id: 'recital_files', type: 'files', label: 'Programs, flyers or photos from past recitals', hint: 'We’ll pull dates and details from these.' }
  ]},

  { id: 'give', title: 'Giving', on: [['Give', 'give']], intro: 'The Give page shows what each gift pays for. Real examples work best.', fields: [
    { id: 'give_platform', type: 'choice', label: 'Where do people donate online?', opts: ['Zeffy', 'Givebutter', { label: 'Somewhere else', ask: 'Where?' }, 'Nowhere yet'] },
    { id: 'give_link', type: 'text', label: 'Donation link', ph: 'https://' },
    { id: 'gift_25', type: 'text', label: 'What does a $25 gift pay for?', ph: 'For example: a pair of tap shoes for a student who needs them' },
    { id: 'gift_50', type: 'text', label: 'What does a $50 gift pay for?', ph: 'For example: a month of classes for one dancer' },
    { id: 'gift_100', type: 'text', label: 'What does a $100 gift pay for?' },
    { id: 'gift_250', type: 'text', label: 'What does a $250 gift pay for?', ph: 'For example: a recital costume' },
    { id: 'sponsors', type: 'long', label: 'Sponsor levels and how sponsors are thanked' },
    { id: 'volunteer', type: 'long', label: 'Ways to help on recital day and on Saturdays' }
  ]},

  { id: 'records', title: 'Our story and the school’s records', on: [['Our story', 'story']], intro: 'Funders look for these before they give.', fields: [
    { id: 'board', type: 'long', label: 'Board of directors', hint: 'Names and roles, for example: Jane Smith, Treasurer.' },
    { id: 'ein', type: 'text', label: 'Tax ID (EIN)', ph: '__-_______' },
    { id: 'reports', type: 'long', label: 'Links to the IRS Form 990 or annual report', hint: 'Or upload them below.' },
    { id: 'report_files', type: 'files', accept: '.pdf,image/*', label: 'Form 990 or annual report files' },
    { id: 'story_fix', type: 'long', label: 'Anything in Ms. Faye’s story that should change?', hint: 'Dates, names, schools, anything.' }
  ]},

  { id: 'quotes', title: 'Parent quotes', on: [['Home', 'home']], intro: 'Short quotes from parents, collected at Saturday pickup. First names only.', fields: [
    { id: 'quotes', type: 'quotes', label: 'Quotes', hint: 'For example: what changed for their child, recital day, or the teachers.', max: 4 },
    { id: 'quotes_ok', type: 'check', label: 'Each parent agreed to be quoted on the website with their first name.' }
  ]},

  { id: 'check', title: 'Quick checks', intro: 'These already appear on the website, videos and posts.', fields: [
    { id: 'contact_ok', type: 'choice', label: 'Is this right? (929) 358-5330 · 6 Edgecombe Ave, 4th floor, New York, NY 10030 · theharlemdancerswarehouse@gmail.com', opts: ['All correct', { label: 'Something’s wrong', ask: 'What should it say?' }] },
    { id: 'dec_line', type: 'choice', label: '“Enrollment open through December” is on the promo video and flyers. In January it will be out of date.', opts: ['Keep it for now', { label: 'Use a different date', ask: 'What date?' }, 'Take it off'] }
  ]},

  { id: 'files', title: 'Files and anything else', intro: 'Send anything that answers questions above: schedules, handbooks, registration forms, flyers, photos. We’ll pull the details out so you don’t have to type them.', fields: [
    { id: 'files', type: 'files', label: 'Upload files', hint: 'Photos, PDFs, Word files or spreadsheets, up to 25 MB each. For videos, paste a link below instead.' },
    { id: 'photos_ok', type: 'check', label: 'If any photos show children, their families signed the photo permission form.' },
    { id: 'links', type: 'long', label: 'Links', hint: 'Google Drive or Dropbox folders, videos, anything online.' },
    { id: 'notes', type: 'long', label: 'Anything else' }
  ]}
];

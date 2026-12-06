"""Interface text that website/build/motion.py adds with JavaScript, so it is not in the boards.

Placeholders in {braces} are filled in by code; keep them in the Spanish.
When wiring Spanish in, motion.py should read these from the catalog instead of hard-coding them.
"""
UI = [
    # "Happening now" bar (Saturdays only)
    ('Happening now', 'ui-happening'),
    ('Classes start at 9:30 this morning', 'ui-happening'),
    ('Right now, {time}: {classes}', 'ui-happening'),
    ('{class} (ages {ages})', 'ui-happening'),
    ('all ages', 'ui-happening'),
    # add-to-calendar button and the event it creates
    ('+ Add a Saturday to your calendar', 'ui-calendar'),
    ('Choose your calendar', 'ui-calendar'),
    ('Next Saturday, 9:30 a.m.–2 p.m., at Mott Hall', 'ui-calendar'),
    ('Apple Calendar (iCal)', 'ui-calendar'),
    ('Google Calendar', 'ui-calendar'),
    ('Outlook.com', 'ui-calendar'),
    ('Outlook (work or school)', 'ui-calendar'),
    ('Download .ics file', 'ui-calendar'),
    ('Dance classes at The Harlem Dancer’s Warehouse', 'ui-calendar'),
    ('Classes run 9:30 a.m. to 2 p.m. Find your child’s class at theharlemdancerswarehouse.org', 'ui-calendar'),
    # recital countdown
    ('{n} days until the recital', 'ui-countdown'),
    ('days', 'ui-countdown'),
    ('hours', 'ui-countdown'),
    ('minutes', 'ui-countdown'),
    # photo viewer
    ('Photo viewer', 'ui-lightbox'),
    ('Close', 'ui-lightbox'),
    ('Previous photo', 'ui-lightbox'),
    ('Next photo', 'ui-lightbox'),
    ('{section} · {n} of {total}', 'ui-lightbox'),
    # video player
    ('Video: {title}', 'ui-video'),
    ('Close video', 'ui-video'),
    ('Watch on YouTube ↗', 'ui-video'),
    ('Class video', 'ui-video'),
    ('Previous video', 'ui-video'),
    ('Next video', 'ui-video'),
    ('All videos →', 'ui-video'),
    ('{n} of {total}', 'ui-video'),
    ('More videos', 'ui-video'),
    ('Play: {title}', 'ui-video'),
    # gallery "show all" button (built in the gallery board's script)
    ('Show all {n} photos', 'ui-gallery'),
    ('Show fewer', 'ui-gallery'),
]

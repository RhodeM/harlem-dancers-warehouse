"""The school's YouTube videos the site plays on the page. One list for the gallery and the site-wide player.

Each entry: (YouTube id, title, level or None, kind, duration or '', group)
  group 'class' = Saturday class clips, 'stage' = on stage (recitals and dress rehearsals).
  The player's prev/next steps through the videos in the same group (on the gallery, through all of them).
Only videos already public on the school's own YouTube channel.
"""
AGES = {'T1': 'Ages 2–3', 'T2': 'Ages 3–4', 'T3': 'Ages 4–5', 'K1': 'Ages 5–6', 'PW': 'Ages 7–9', 'PT': 'Ages 10–12', 'TN': 'Ages 13–18'}

VIDS = [
    ('5xpA8q8bAaE', 'Tap, ballet and tumbling', 'T3', 'Class', '0:28', 'class'),
    ('gjj-lyCln04', 'Ballet', 'K1', 'Class', '0:41', 'class'),
    ('k09IbBE0nS0', 'Tap', 'T3', 'Class', '1:44', 'class'),
    ('LJpJwPXovFo', 'Tap and ballet', 'T3', 'Class', '0:45', 'class'),
    ('yTqLp73FmMI', 'Creative dance warm-up', 'T1', 'In the studio', '0:53', 'class'),
    ('cr4v_TJFEpM', 'Tap', 'T2', 'Class', '1:02', 'class'),
    ('cpbv_ARzRX0', 'Pom Pom Party', 'T1', 'Recital dress rehearsal', '2:02', 'stage'),
    ('hLMyRCNNQTw', 'On stage, June 2026', None, 'Recital dress rehearsal', '', 'stage'),
]


def meta(level, kind):
    parts = [AGES[level]] if level else []
    if kind != 'Class':
        parts.append(kind)
    return ' · '.join(parts)


def player_map():
    """id -> [title, meta, group], for the site-wide player."""
    return {i: [t, meta(c, k), g] for i, t, c, k, d, g in VIDS}

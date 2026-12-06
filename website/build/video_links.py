"""Make every video entry point on Home and Recital open the on-page player (safe to run again).

- The photo tiles with a play button (Home: recital photo; Recital: "60-second recap") were not links at all.
  They become links to the dress-rehearsal video, labelled for what it is.
- "Watch a class" (Home) and "Watch highlights" (Recital) keep their gallery link as a fallback,
  but open the player right where the visitor is.
The player itself lives in motion.py (JS5); the video list in videos.py.
"""
import os, re

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'boards')
STAGE = 'hLMyRCNNQTw'
CLASS = '5xpA8q8bAaE'
LINK = 'href="https://www.youtube.com/watch?v=%s" data-yt="%s" aria-label="Play video: %s"'


def tile(s, img, old_label, new_label, aria):
    i = s.find('src="img/%s' % img)
    if i < 0 or s.rfind('data-yt="%s"' % STAGE, max(0, i - 900), i) >= 0:
        return s  # missing, or already a link
    st = s.rfind('<div ', 0, i)
    end = s.find('</div>', i)
    seg = s[st:end + 6]
    new = ('<a ' + LINK % (STAGE, STAGE, aria) + ' style="text-decoration:none;color:inherit;' + seg[len('<div style="'):])
    new = new[:-len('</div>')] + '</a>'
    new = new.replace('>%s</span>' % old_label, '>%s</span>' % new_label)
    return s[:st] + new + s[end + 6:]


def button(s, label, vid):
    m = re.search(r'<a href="([AB]-Gallery\.dc\.html#videos)"(?![^>]*data-yt)([^>]*>%s</a>)' % re.escape(label), s)
    if not m:
        return s
    return s[:m.start()] + '<a href="%s" data-yt="%s"%s' % (m.group(1), vid, m.group(2)) + s[m.end():]


def main():
    for look in 'AB':
        p = os.path.join(B, '%s-Home.dc.html' % look); s = open(p, encoding='utf-8').read()
        s = tile(s, 'recital-2026-stage.jpg', 'Watch the recital reel', 'Watch the 2026 dress rehearsal', 'the 2026 dress rehearsal')
        s = button(s, '▶ Watch a class', CLASS)
        open(p, 'w', encoding='utf-8').write(s)
        p = os.path.join(B, '%s-Recital.dc.html' % look); s = open(p, encoding='utf-8').read()
        s = tile(s, 'recital-teddy-duet.jpg', '60-second recap', 'Dress rehearsal', 'the 2026 dress rehearsal')
        s = button(s, '▶ Watch highlights', STAGE)
        open(p, 'w', encoding='utf-8').write(s)
        print(look, 'done')


if __name__ == '__main__':
    main()

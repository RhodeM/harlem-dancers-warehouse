"""Give every dead link (href="#") on the site boards a real destination, or stop it pretending to be a link.
Safe to run again: it only touches links that are still href="#".

Destinations:
- Enroll / Go to Akada / Register: the school's public Akada class-signup page (from its current site).
- Phone and email text: tel: and mailto: links.
- Phone mockup buttons: the matching pages.
- "En español": the FAQ (which answers "¿Hablan español?") until Spanish pages exist (see i18n/README.md).
- Sponsor / Volunteer: an email to the school with a subject line.
- Links with nothing real behind them yet (recital program, attire PDF, employer matching card) become plain text or are removed,
  and their missing pieces are listed in docs/PRODUCTION_READINESS.md.
"""
import os, re

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'boards')
AKADA = 'https://app.akadadance.com/customer/classes?schoolId=AK605073J'
EMAIL = 'theharlemdancerswarehouse@gmail.com'
TEL = 'tel:+19293585330'
BOARDS = ['Home', 'Classes', 'Teachers', 'Families', 'Recital', 'Gallery', 'Give', 'Story', 'Mobile']
A_RE = re.compile(r'<a href="#"((?:\s[^>]*)?)>(.*?)</a>', re.S)


def mail(subject):
    return 'mailto:%s?subject=%s' % (EMAIL, subject.replace(' ', '%20'))


def fix(look, text):
    def sub(m):
        attrs, inner = m.group(1), m.group(2)
        t = re.sub(r'<[^>]+>', ' ', inner); t = re.sub(r'\s+', ' ', t).strip()
        def link(href):
            return '<a href="%s"%s>%s</a>' % (href, attrs, inner)
        if t.startswith(('Enroll', 'Go to Akada', 'Register')):
            return link(AKADA)
        if EMAIL in t and len(t) <= len(EMAIL) + 2:
            return link('mailto:' + EMAIL)
        if '358-5330' in t:
            return link(TEL)
        if t.startswith('Find a class'):
            return link('%s-Classes.dc.html' % look)
        if t == 'Give':
            return link('%s-Give.dc.html' % look)
        if t.lower() == 'en español':
            return link('#faq')
        if t.startswith('Sponsor or advertise'):
            return link(mail('Sponsoring the recital'))
        if t.startswith('Volunteer'):
            return link(mail('Volunteering'))
        if t.startswith('Double it at work'):
            return '<div%s>%s</div>' % (attrs, inner)  # information card, nothing to click through to
        if t.startswith(('See the program', 'Download the full attire list')):
            return ''  # nothing to link to yet; listed as a launch item
        return m.group(0)
    return A_RE.sub(sub, text)


def main():
    left = []
    for look in 'AB':
        for b in BOARDS:
            p = os.path.join(B, '%s-%s.dc.html' % (look, b))
            s = open(p, encoding='utf-8').read(); n = fix(look, s)
            if n != s:
                open(p, 'w', encoding='utf-8').write(n)
            left += ['%s-%s: %s' % (look, b, re.sub(r'<[^>]+>', ' ', m.group(2)).strip()[:50]) for m in A_RE.finditer(n)]
    print('dead links left:', left or 'none')


if __name__ == '__main__':
    main()

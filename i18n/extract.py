"""Pull every piece of visitor-facing copy out of the website boards into i18n/catalog.json.

Run from the repo root:  python3 i18n/extract.py
Safe to run again: existing Spanish is kept; new or changed English is marked "todo";
English that no longer appears anywhere is marked "unused" (not deleted).

What counts as copy:
  - text in the page markup, one entry per sentence-level element, with inline markup
    (bold, links, line breaks) kept as numbered tags like <1>…</1> so translators keep it;
  - alt, aria-label, title and placeholder attributes;
  - text inside each page's script data (class lists, teacher bios, FAQs, timelines);
  - interface text added by the motion layer and the gallery (i18n/ui_strings.py).
"""
import hashlib, json, os, re, sys
from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOARDS = os.path.join(ROOT, 'website', 'boards')
CAT = os.path.join(ROOT, 'i18n', 'catalog.json')
sys.path.insert(0, os.path.join(ROOT, 'i18n'))
from ui_strings import UI  # noqa: E402

# site page -> board, per look (same pages build.py publishes; the identity boards are internal)
PAGES = {'home': 'Home', 'classes': 'Classes', 'teachers': 'Teachers', 'parents': 'Families', 'recital': 'Recital',
         'gallery': 'Gallery', 'give': 'Give', 'story': 'Story', 'phone': 'Mobile'}
BLOCK = set('div p h1 h2 h3 h4 h5 h6 li ul ol section header footer nav article figure figcaption details summary table '
            'thead tbody tr td th dl dt dd label form blockquote main aside sc-for sc-if select option'.split())
SKIP = {'script', 'style', 'svg', 'template', 'noscript', 'head', 'title', 'meta', 'link', 'iframe'}
ATTRS = ('alt', 'aria-label', 'title', 'placeholder')
TPL = re.compile(r'\{\{[^}]*\}\}')


def sid(en):
    return hashlib.sha1(en.encode()).hexdigest()[:10]


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def has_words(s):
    t = TPL.sub('', s)
    t = re.sub(r'<[^>]+>', '', t)
    return bool(re.search(r'[A-Za-z]{2}', t))


def unit_html(el):
    """Inner HTML of a sentence-level element, inline tags swapped for <1>..</1>, <br/>."""
    n = [0]
    def walk(node):
        out = ''
        for c in node.children:
            if isinstance(c, NavigableString):
                if c.__class__.__name__ == 'Comment':
                    continue
                out += str(c)
            elif isinstance(c, Tag):
                if c.name == 'br':
                    out += '<br/>'
                elif c.name in SKIP:
                    continue
                else:
                    n[0] += 1; k = n[0]
                    out += f'<{k}>' + walk(c) + f'</{k}>'
        return out
    return norm(walk(el))


def markup_units(soup):
    found = []
    def visit(el):
        if el.name in SKIP:
            return
        for a in ATTRS:
            v = el.get(a)
            if isinstance(v, str) and has_words(v) and not TPL.fullmatch(v.strip()):
                found.append((norm(v), 'attr:' + a))
        direct = any(isinstance(c, NavigableString) and c.__class__.__name__ != 'Comment' and c.strip() for c in el.children)
        blocky = el.find(lambda t: isinstance(t, Tag) and t.name in BLOCK) is not None
        if direct and not blocky:
            u = unit_html(el)
            if has_words(u):
                found.append((u, 'text'))
            for d in el.find_all(True):  # attributes on inline children still count
                for a in ATTRS:
                    v = d.get(a)
                    if isinstance(v, str) and has_words(v) and not TPL.fullmatch(v.strip()):
                        found.append((norm(v), 'attr:' + a))
            return
        for c in el.children:
            if isinstance(c, Tag):
                visit(c)
            elif isinstance(c, NavigableString) and c.__class__.__name__ != 'Comment' and c.strip() and has_words(c):
                found.append((norm(c), 'text'))
    visit(soup.body or soup)
    return found


STR = re.compile(r"""'((?:[^'\\\n]|\\.)*)'|"((?:[^"\\\n]|\\.)*)"|`((?:[^`\\]|\\.)*)`""")
NOT_COPY = re.compile(r'^(#[0-9a-fA-F]{3,8}|rgba?\(|https?:|mailto:|tel:|img/|\.{0,2}/|[\w-]+\.(jpg|png|svg|html|js|css)\b|'
                      r'[a-z-]+:[^ ]|[\d.]+(px|%|em|rem|s|ms|deg|fr)\b|[A-Z0-9]{1,3}$|true$|false$)')


def script_units(soup):
    found = []
    for sc in soup.find_all('script'):
        if sc.get('type') != 'text/x-dc':
            continue
        js = sc.string or ''
        js = re.sub(r'(?<![:"\'\w])//[^\n]*', '', js)  # comments, not the // in https://
        for m in STR.finditer(js):
            raw = next(g for g in m.groups() if g is not None)
            s = raw.replace("\\'", "'").replace('\\"', '"')
            t = s.strip()
            if not t or not has_words(t) or NOT_COPY.match(t):
                continue
            if '<' in t and re.search(r'<\w+[^>]*style=', t):
                continue  # markup builders, not copy
            if re.fullmatch(r'[\w-]{11}', t) and re.search(r'[A-Z]', t[1:]) and re.search(r'[a-z]', t):
                continue  # YouTube video ids
            if ' ' not in t and not re.match(r'^[A-Z]', t) and not re.search(r'[^\x00-\x7f]', t):
                continue  # identifiers and keys
            kind = 'script:fragment' if s != t or t.endswith((' ·', ':')) else 'script'
            found.append((norm(s) if kind == 'script' else s, kind))
    return found


def main():
    old = json.load(open(CAT)) if os.path.exists(CAT) else {}
    new = {}
    def add(en, kind, where):
        k = sid(en)
        e = new.setdefault(k, {'en': en, 'es': '', 'status': 'todo', 'kind': kind, 'where': []})
        if where not in e['where']:
            e['where'].append(where)
    for look in 'AB':
        for page, board in PAGES.items():
            p = os.path.join(BOARDS, f'{look}-{board}.dc.html')
            soup = BeautifulSoup(open(p, encoding='utf-8').read(), 'html.parser')
            for en, kind in markup_units(soup) + script_units(soup):
                add(en, kind, f'{look.lower()}-{page}')
    for en, where in UI:
        add(en, 'ui', where)
    for k, e in new.items():
        if k in old:
            for f in ('es', 'status', 'notes'):
                if old[k].get(f):
                    e[f] = old[k][f]
    for k, e in old.items():
        if k not in new:
            e['status'] = 'unused'; new[k] = e
    ordered = dict(sorted(new.items(), key=lambda kv: (min(kv[1]['where']) if kv[1]['where'] else 'zz', kv[0])))
    json.dump(ordered, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    live = [e for e in ordered.values() if e['status'] != 'unused']
    words = sum(len(re.sub(r'<[^>]+>', ' ', e['en']).split()) for e in live)
    todo = sum(e['status'] == 'todo' for e in live)
    print(f'{len(live)} strings, {words} words, {todo} to translate')


if __name__ == '__main__':
    main()

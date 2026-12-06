"""Check the Spanish in i18n/catalog.json and export i18n/catalog.csv for review.

Run from the repo root:  python3 i18n/check.py
  --merge DIR   first copy translations from DIR/*.json ({id: spanish}) into the catalog

Status values:
  todo         no Spanish yet
  done         translated and passes the checks
  placeholder  translated, but the English still has [brackets to confirm]; translate again once confirmed
  unused       the English no longer appears on the site (kept for history)
Exits non-zero if any check fails, so it can run before a deploy.
"""
import csv, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = os.path.join(ROOT, 'i18n', 'catalog.json')
CSV = os.path.join(ROOT, 'i18n', 'catalog.csv')

KEEP = [r'\{\{[^}]+\}\}', r'\{[a-z]+\}', r'</?\d+>', r'<br/>', r'\(\d{3}\) \d{3}-\d{4}', r'[\w.]+@[\w.]+\.\w+',
        r'\$\d[\d,]*', r'501\(c\)\(3\)', r'→', r'↗', r'▶']


def tokens(s):
    out = []
    for p in KEEP:
        out += re.findall(p, s)
    return sorted(out)


def letters(s):
    return re.sub(r'\{\{[^}]+\}\}|\{[a-z]+\}|<[^>]+>|[^A-Za-zÁÉÍÓÚÑÜáéíóúñü]', '', s)


def problems(en, es):
    p = []
    if tokens(en) != tokens(es):
        p.append('placeholders/tags/contacts differ: %s vs %s' % (tokens(en), tokens(es)))
    if (en[:1] == ' ') != (es[:1] == ' ') or (en[-1:] == ' ') != (es[-1:] == ' '):
        p.append('leading/trailing space differs (this is a fragment joined in code)')
    le, ls = letters(en), letters(es)
    if len(le) > 3 and le.isupper() and not ls.isupper():
        p.append('English is ALL CAPS, Spanish is not')
    if en.count('[') != es.count('['):
        p.append('bracket count differs')
    return p


def main():
    cat = json.load(open(CAT, encoding='utf-8'))
    if '--merge' in sys.argv:
        d = sys.argv[sys.argv.index('--merge') + 1]
        n = 0
        for f in sorted(glob.glob(os.path.join(d, '*.json'))):
            for k, es in json.load(open(f, encoding='utf-8')).items():
                if k in cat:
                    cat[k]['es'] = es; n += 1
                else:
                    print('unknown id in', f, k)
        print('merged', n)
    bad = 0
    for k, e in cat.items():
        if e['status'] == 'unused':
            continue
        if not e.get('es'):
            e['status'] = 'todo'; continue
        p = [] if str(e.get('notes', '')).startswith('checked:') else problems(e['en'], e['es'])
        if p:
            bad += 1
            print(k, repr(e['en'][:60]), '|', '; '.join(p))
        e['status'] = 'placeholder' if '[' in e['en'] else 'done'
    json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(CSV, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['id', 'pages', 'kind', 'status', 'english', 'spanish', 'notes'])
        for k, e in cat.items():
            w.writerow([k, ' '.join(e['where']), e['kind'], e['status'], e['en'], e.get('es', ''), e.get('notes', '')])
    live = [e for e in cat.values() if e['status'] != 'unused']
    count = {s: sum(e['status'] == s for e in live) for s in ('done', 'placeholder', 'todo')}
    print(f"{len(live)} strings: {count['done']} done, {count['placeholder']} placeholder, {count['todo']} todo; {bad} with problems")
    sys.exit(1 if bad or count['todo'] else 0)


if __name__ == '__main__':
    main()

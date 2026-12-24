"""Downloads free language data for one language and makes a small, fast word list from it. Nothing here is stored in the repo (data/ is ignored by git).
  python tools/get_data.py or            all sources for Odia
  python tools/get_data.py hi --yes      do not ask before a big download
Sources (keep their credit if you share anything made from them, see DATA_LICENSES.md):
  Wiktionary, prepared by kaikki.org   CC BY-SA 4.0 and GFDL
  Tatoeba sentences                    CC BY 2.0 FR
  Wikipedia, Wiktionary, Wikisource in the language itself   CC BY-SA 4.0: only counted, to see which spellings people really use
Python 3.9 or newer, no extra packages."""
import bz2, collections, json, re, sqlite3, sys, time, unicodedata, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {'User-Agent': 'bhasha-story-writer/0.4 (language data download)'}


def fetch(url, to, yes, first_mb=0):
    """first_mb: take only the beginning of a very big file; that is enough to count spellings"""
    if to.exists(): print('have', to.name); return True
    for wait in (20, 40, 80, 0):
        try: r = urllib.request.urlopen(urllib.request.Request(url, headers={**UA, 'Range': f'bytes=0-{first_mb * 1000000 - 1}'} if first_mb else UA), timeout=60); break
        except urllib.error.HTTPError as e:
            if e.code != 429 or not wait: print('not available:', url, e); return False
            print(f'the server is busy, trying again in {wait} seconds'); time.sleep(wait)      # Wikimedia allows two downloads at a time
        except Exception as e: print('not available:', url, e); return False
    size = int(r.headers.get('Content-Length') or 0); print(f'{to.name}: {size / 1e6:.1f} MB from {url}')
    if size > 50e6 and not yes and input('Download it? (y/n) ').strip().lower() != 'y': return False
    part = to.with_suffix(to.suffix + '.part')
    with open(part, 'wb') as f:
        while b := r.read(1 << 20): f.write(b)
    if size and part.stat().st_size != size: part.unlink(); print('download was cut off: run it again'); return False
    part.replace(to); return True


def lines(t):
    try: yield from bz2.open(t, 'rt', encoding='utf-8', errors='ignore')
    except EOFError: pass      # only the first part of the file was downloaded


def norm(s): return re.sub('[\u064b-\u0652\u200c\u200d]', '', unicodedata.normalize('NFC', s)).strip()      # Urdu vowel marks are optional


def build(code, L, folder):
    db = folder / f'{code}.sqlite'; tmp = db.with_suffix('.tmp'); tmp.unlink(missing_ok=True); c = sqlite3.connect(tmp)
    c.executescript('create table word(w text, pos text, gloss text, roman text, tags text); create table form(f text, w text, tags text); create table sentence(id integer, s text); create table seen(w text primary key, n integer);')
    n = m = k = 0; d = folder / f'{code}.jsonl'
    if d.exists():
        for line in open(d, encoding='utf-8'):
            e = json.loads(line); w = norm(e.get('word', ''))
            for s in e.get('senses', []):
                g = '; '.join(s.get('glosses', [])[-1:]); c.execute('insert into word values(?,?,?,?,?)', (w, e.get('pos'), g, next((f.get('form') for f in e.get('forms', []) if 'romanization' in f.get('tags', [])), ''), ','.join(s.get('tags', [])))); n += 1
            for f in e.get('forms', []):
                if 'romanization' in f.get('tags', []) or f.get('source') == 'table-tags': continue
                c.execute('insert into form values(?,?,?)', (norm(f.get('form', '')), w, ','.join(f.get('tags', [])))); m += 1
    t = folder / f'{code}_sentences.tsv.bz2'
    if t.exists():
        for line in bz2.open(t, 'rt', encoding='utf-8'):
            p = line.rstrip('\n').split('\t')
            if len(p) >= 3: c.execute('insert into sentence values(?,?)', (p[0], norm(p[2]))); k += 1
    C = collections.Counter(); lo, hi = L['range']; word = re.compile(f"[{chr(int(lo, 16))}-{chr(int(hi, 16))}\u200c\u200d'’]+")      # how often each spelling appears in real texts
    for t in sorted(folder.glob(f'{code}_wiki_*.xml.bz2')):
        for line in lines(t): C.update(norm(w).replace('’', "'").strip("'।॥᱾꯫۔") for w in word.findall(line))
    if t := [s for (s,) in c.execute('select s from sentence')]:
        for s in t: C.update(norm(w).strip("'।॥᱾꯫۔") for w in word.findall(s))
    c.executemany('insert into seen values(?,?)', sorted((w, n) for w, n in C.items() if len(w) > 1 and (n > 1 or len(C) < 1_000_000))); print(f'{len(C)} different spellings seen in real texts')
    c.executescript('create index i1 on word(w); create index i2 on form(f);'); c.commit(); c.close(); tmp.replace(db); print(f'{db.name}: {n} meanings, {m} word forms, {k} sentences')


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    code = sys.argv[1]; f = ROOT / 'languages' / code / 'language.json'
    if not f.exists(): sys.exit(f'no language {code}: see languages/')
    J = json.loads(f.read_text(encoding='utf-8')); L = {**J['data'], 'range': J['range']}; folder = ROOT / 'data'
    if not any(L.get(k) for k in ('kaikki', 'tatoeba', 'wikis')): sys.exit(f'There is no free word data for {J["name"]} yet.')
    folder.mkdir(exist_ok=True)
    if L.get('kaikki'): name = L['kaikki']; fetch(f'https://kaikki.org/dictionary/{name}/kaikki.org-dictionary-{name}.jsonl'.replace(' ', '%20'), folder / f'{code}.jsonl', '--yes' in sys.argv)
    if L.get('tatoeba'): t = L['tatoeba']; fetch(f'https://downloads.tatoeba.org/exports/per_language/{t}/{t}_sentences.tsv.bz2', folder / f'{code}_sentences.tsv.bz2', '--yes' in sys.argv)
    for w in L.get('wikis', []): fetch(f'https://dumps.wikimedia.org/{w}/latest/{w}-latest-pages-articles.xml.bz2', folder / f'{code}_wiki_{w}.xml.bz2', '--yes' in sys.argv, L.get('first_mb', {}).get(w, 0))
    build(code, L, folder)

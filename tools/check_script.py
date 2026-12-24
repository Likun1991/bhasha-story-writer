"""Checks a script before recording.   python tools/check_script.py LANGUAGE FILE.txt [--seconds 60]
Finds: length in seconds, long sentences, letters from another script, mixed respect levels, bookish words, words to respell for the voice,
and (if tools/get_data.py has been run) words that no free data knows. It gives hints, not a verdict: a native speaker decides."""
import json, re, sqlite3, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def norm(s): return re.sub('[\u064b-\u0652\u200c\u200d]', '', unicodedata.normalize('NFC', s))      # Urdu vowel marks are optional
def words(t): return [w.rstrip('-') for w in re.findall(r"[^\W\d_](?:(?![।॥\uABEB])[\w\u0670\u0900-\u0DFF\uABC0-\uABFF'\-])*", norm(t).replace('’', "'"))]


def known(db, w, endings=()):
    """in the dictionary, or a form of a word in it, or seen at least 3 times in real texts"""
    parts = [p for p in w.split('-') if p] if '-' in w else []
    if parts and all(known(db, p, endings) for p in parts): return True
    for x in dict.fromkeys([w, w.strip("'-"), w.lower()] + [w[:-len(e)] for e in endings if w.endswith(e) and len(w) > len(e) + 1]):
        if (db.execute('select n from seen where w=?', (x,)).fetchone() or [0])[0] >= 3: return True
        if db.execute('select 1 from word where w=? limit 1', (x,)).fetchone() or db.execute('select 1 from form where f=? limit 1', (x,)).fetchone(): return True
    return False


def check(code, text, seconds=None):
    L = json.loads((ROOT / 'languages' / code / 'language.json').read_text(encoding='utf-8')); text = norm(text); W = words(text); out = []
    pauses = text.count('…') * .5 + text.count('...') * .5 + len(re.findall(r'[।۔᱾꯫.!?؟]', text.replace('...', ''))) * .3; t = len(W) / L['wpm'] * 60 + pauses * .3
    if L['status'] == 'draft': out.append('FIRST DRAFT LANGUAGE: do not publish before a native speaker has corrected the script')
    out.append(f'{len(W)} words, about {t:.0f} seconds ({L["wpm_from"]})')
    if seconds and t > seconds: out.append(f'TOO LONG for {seconds} seconds: cut about {round((t - seconds) / 60 * L["wpm"])} words')
    for s in re.split(r'[।۔᱾꯫.!?؟…\n]+', text):
        n = len(words(s))
        if n > 22: out.append(f'LONG SENTENCE ({n} words): {s.strip()[:70]}…')
    lo, hi = (int(x, 16) for x in L['range']); bad = sorted({w for w in W if any(unicodedata.category(c)[0] == 'L' and not lo <= ord(c) <= hi for c in w)})
    if bad: out.append('OTHER SCRIPT: ' + ', '.join(bad[:15]))
    wrong = [f'{w} -> {"".join(L["letters"].get(c, c) for c in w)}' for w in dict.fromkeys(W) if any(c in L['letters'] for c in w)] if L.get('letters') else []
    if wrong: out.append('WRONG LETTER: ' + ', '.join(wrong[:15]))
    used = {k: [w for w in v if w in W] for k, v in L['levels'].items()}; used = {k: v for k, v in used.items() if v}
    if len(used) > 1: out.append('MIXED RESPECT: ' + '; '.join(f'{k}: {", ".join(v)}' for k, v in used.items()) + ' (fine if different people speak)')
    b = [f'{w} -> {L["bookish"][w]}' for w in dict.fromkeys(W) if w in L['bookish'] or w.lower() in L['bookish']] if L['bookish'] else []
    if b: out.append('BOOKISH: ' + '; '.join(b))
    v = [f'{w} -> {L["voice"][w]}' for w in dict.fromkeys(W) if w in L['voice']]
    if v: out.append('FOR THE VOICE, write: ' + '; '.join(v))
    d = ROOT / 'data' / f'{code}.sqlite'
    if d.exists():
        db = sqlite3.connect(d); un = [w for w in dict.fromkeys(W) if not known(db, w, L.get('endings', ()))]; out.append(f'free data knows {len(set(W)) - len(un)} of {len(set(W))} different words' + (f'; look at: {", ".join(un)}' if un else ''))
    elif not any(L['data'].get(k) for k in ('kaikki', 'tatoeba', 'wikis')): out.append('(there is no free word data for this language: no tool can check the words)')
    else: out.append(f'(run  python tools/get_data.py {code}  to check words against a free dictionary)')
    return out


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if len(a) < 2: sys.exit(__doc__)
    s = float(a[2]) if '--seconds' in sys.argv and len(a) > 2 else None
    print('\n'.join(check(a[0], Path(a[1]).read_text(encoding='utf-8'), s)))

"""Looks a word up in the free data.   python tools/lookup.py or ମାଠିଆ      (run tools/get_data.py or  first)
Give an English word to find words with that meaning:   python tools/lookup.py or --english pot"""
import sqlite3, sys
from pathlib import Path
from check_script import norm

if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    d = Path(__file__).resolve().parent.parent / 'data' / f'{sys.argv[1]}.sqlite'
    if not d.exists(): sys.exit(f'No data yet: python tools/get_data.py {sys.argv[1]}')
    c = sqlite3.connect(d)
    if sys.argv[2] == '--english':
        e = sys.argv[3].lower(); r = c.execute("select w,pos,gloss,roman from word where ' '||lower(replace(replace(gloss,',',' '),';',' '))||' ' like ? order by length(gloss) limit 25", (f'% {e} %',)).fetchall()
        print('\n'.join(f'{w} ({ro}) {p}: {g[:90]}' for w, p, g, ro in r) or 'nothing found')
    else:
        w = norm(sys.argv[2]); r = c.execute('select w,pos,gloss,roman,tags from word where w=?', (w,)).fetchall(); f = c.execute('select distinct w,tags from form where f=? limit 8', (w,)).fetchall()
        for x in r: print(f'{x[0]} ({x[3]}) {x[1]}: {x[2]}' + (f'  [{x[4]}]' if x[4] else ''))
        for x in f: print(f'a form of {x[0]}: {x[1]}')
        if not r and not f: print('not in the dictionary (it may still be right: small languages have small dictionaries)')
        for i, s in c.execute('select id,s from sentence where s like ? limit 5', (f'%{w}%',)): print(f'  example: {s}   (Tatoeba {i})')

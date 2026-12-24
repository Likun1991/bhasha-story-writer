"""Checks that every language folder is complete and honest.   python tools/validate.py"""
import json, re, sys
from pathlib import Path
import build_chat_files

ROOT = Path(__file__).resolve().parent.parent
HEAD = ['## 1.', '## 2.', '## 3.', '## 4.', '## 5.', '## 6.', '## 7.', '## 8.']


def problems():
    P = []
    for d in sorted(p for p in (ROOT / 'languages').iterdir() if p.is_dir() and p.name != '_template'):
        for f in ('language.json', 'guide.md', 'story.md'):
            if not (d / f).exists(): P.append(f'{d.name}: {f} is missing')
        if any(x.startswith(d.name + ':') for x in P): continue
        L = json.loads((d / 'language.json').read_text(encoding='utf-8')); g = (d / 'guide.md').read_text(encoding='utf-8'); s = (d / 'story.md').read_text(encoding='utf-8')
        if L['code'] != d.name: P.append(f'{d.name}: code is {L["code"]}')
        P += [f'{d.name}: guide has no section {h}' for h in HEAD if h not in g]
        lo, hi = (int(x, 16) for x in L['range'])
        if sum(lo <= ord(c) <= hi for c in s) < 200: P.append(f'{d.name}: the story is not in its own script')
        if L['status'] == 'checked' and not L['checked_by']: P.append(f'{d.name}: says checked, but by nobody')
        if L['status'] != 'checked' and 'not checked by a native speaker' not in g: P.append(f'{d.name}: the guide must say it is not checked yet')
        if L['status'] not in ('draft', 'not checked', 'checked'): P.append(f'{d.name}: status must be draft, not checked or checked')
        if (L['status'] == 'draft') != ('FIRST DRAFT' in g): P.append(f'{d.name}: "FIRST DRAFT" in the guide and the status in language.json must agree')
        if d.name != 'en':
            for row in re.findall(r'^\|(.+)\|$', g.split('## 6.')[1].split('## 7.')[0], re.M)[2:]:
                if len(row.split('|')) < 3 or not row.split('|')[2].strip(): P.append(f'{d.name}: a proverb has no source: {row.strip()[:40]}')
    return P


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    P = problems() + build_chat_files.problems(); print('\n'.join(P) or 'all languages are complete, and the chat files are up to date'); sys.exit(bool(P))

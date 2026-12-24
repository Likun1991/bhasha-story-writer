"""Makes the files in chat/ from the guides, for people who use ChatGPT or Claude in the browser.   python tools/build_chat_files.py
  chat/bhasha-guides.md            every guide and story in one file, to upload to a ChatGPT project, a custom GPT or a Claude project
  chat/bhasha-story-writer.zip     the whole skill in one file, for accounts that can upload skills
Run it again after every change in core/, languages/, skills/ or tools/."""
import json, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIRST = ['hi', 'en']
TOOLS = ['check_script.py', 'lookup.py', 'get_data.py', 'new_language.py', 'validate.py']
read = lambda p: p.read_text(encoding='utf-8').strip()


def languages(root=ROOT):
    L = [json.loads(read(p)) for p in (root / 'languages').glob('*/language.json') if p.parent.name != '_template']
    return sorted(L, key=lambda x: (x['code'] not in FIRST, FIRST.index(x['code']) if x['code'] in FIRST else 0, x['name']))


def one_file(root=ROOT):
    """all guides as one text; every heading goes one step down so that each language is a chapter"""
    L = languages(root); down = lambda t: '\n'.join('#' + x if x.startswith('#') else x for x in t.split('\n'))
    out = ['# Bhasha Story Writer: all guides in one file', 'Made by tools/build_chat_files.py. Do not edit here: change the files in languages/.', 'Languages: ' + ', '.join(f'{x["name"]} ({x["code"]})' for x in L), down(read(root / 'core/story-rules.md'))]
    for x in L: d = root / 'languages' / x['code']; out += [down(read(d / 'guide.md')), f'### {x["name"]}: sample story', read(d / 'story.md')]
    return '\n\n'.join(out) + '\n'


def skill_files(root=ROOT):
    s = read(root / 'skills/bhasha-story-writer/SKILL.md'); old = 'Files are two folders up from this one, at the root of the repo.'
    if old not in s: raise SystemExit('SKILL.md changed: the line about where the files are is missing')
    F = {'SKILL.md': s.replace(old, 'Files are in the same folder as this one.') + '\n', 'LICENSE': read(root / 'LICENSE') + '\n'}
    for p in [root / 'core/story-rules.md', *(root / 'tools' / t for t in TOOLS), *sorted((root / 'languages').rglob('*'))]:
        if p.is_file() and not p.name.startswith('.'): F[p.relative_to(root).as_posix()] = p.read_text(encoding='utf-8')
    return {f'bhasha-story-writer/{k}': v for k, v in F.items()}


def build(root=ROOT):
    c = root / 'chat'; c.mkdir(exist_ok=True); (c / 'bhasha-guides.md').write_text(one_file(root), encoding='utf-8')
    with zipfile.ZipFile(c / 'bhasha-story-writer.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for k, v in sorted(skill_files(root).items()): i = zipfile.ZipInfo(k, (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o644 << 16; z.writestr(i, v.encode('utf-8'))


def problems(root=ROOT):
    c = root / 'chat'; P = []; again = ': run python tools/build_chat_files.py'
    if not (c / 'bhasha-guides.md').exists() or (c / 'bhasha-guides.md').read_text(encoding='utf-8') != one_file(root): P.append('chat/bhasha-guides.md is old' + again)
    if not (c / 'bhasha-story-writer.zip').exists(): return P + ['chat/bhasha-story-writer.zip is missing' + again]
    with zipfile.ZipFile(c / 'bhasha-story-writer.zip') as z:
        if {n: z.read(n).decode('utf-8') for n in z.namelist()} != skill_files(root): P.append('chat/bhasha-story-writer.zip is old' + again)
    return P


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    build(); print('\n'.join(f'{p.relative_to(ROOT)}: {p.stat().st_size / 1000:.0f} KB' for p in sorted((ROOT / 'chat').iterdir()) if p.is_file()))

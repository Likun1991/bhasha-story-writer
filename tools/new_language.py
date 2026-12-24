"""Starts a new language from the template.   python tools/new_language.py mr Marathi मराठी"""
import json, shutil, sys
from pathlib import Path

if __name__ == '__main__':
    if len(sys.argv) < 4: sys.exit(__doc__)
    code, name, own = sys.argv[1:4]; R = Path(__file__).resolve().parent.parent / 'languages'; d = R / code
    if d.exists(): sys.exit(f'{d} exists already')
    shutil.copytree(R / '_template', d); j = d / 'language.json'; L = json.loads(j.read_text(encoding='utf-8')); L.update(code=code, name=name, own_name=own); L['data']['kaikki'] = name
    j.write_text(json.dumps(L, ensure_ascii=False, indent=1), encoding='utf-8'); g = d / 'guide.md'; g.write_text(g.read_text(encoding='utf-8').replace('NAME (OWN NAME)', f'{name} ({own})'), encoding='utf-8')
    print(f'made {d}\nNext: fill language.json (script range, respect words), write guide.md and story.md, then run  python tools/validate.py')

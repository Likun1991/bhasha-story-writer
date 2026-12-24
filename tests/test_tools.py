"""python -m unittest discover tests      (needs no downloads)"""
import json, shutil, sqlite3, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools')); sys.dont_write_bytecode = True
import build_chat_files as B, check_script as C, validate as V


class Tools(unittest.TestCase):
    def test_all_languages_complete(self): self.assertEqual(V.problems(), [])
    def test_chat_files_are_up_to_date(self): self.assertEqual(B.problems(), [])
    def test_versions_agree(self): self.assertEqual(*(json.loads((ROOT / f).read_text(encoding='utf-8'))['version'] for f in ('plugin.json', '.claude-plugin/plugin.json')))
    def test_urdu_sentences(self): self.assertEqual(C.words('کوا آیا۔ پانی اُوپر آیا؟'), ['کوا', 'آیا', 'پانی', 'اوپر', 'آیا']); self.assertFalse(any('LONG' in x for x in C.check('ur', 'کوا اڑ کر آیا اور بیٹھ گیا۔ ' * 6)))
    def test_meetei_and_ol_chiki(self): self.assertEqual(C.words('ꯀ꯭ꯋꯥꯛꯅ ꯏꯁꯤꯡ ꯊꯛꯈꯤ꯫'), ['ꯀ꯭ꯋꯥꯛꯅ', 'ꯏꯁꯤꯡ', 'ꯊꯛꯈꯤ']); self.assertEqual(C.words('ᱫᱟᱜ ᱮ ᱧᱩ ᱠᱮᱫᱟ᱾'), ['ᱫᱟᱜ', 'ᱮ', 'ᱧᱩ', 'ᱠᱮᱫᱟ'])
    def test_draft_warning(self): self.assertTrue(any('FIRST DRAFT' in x for x in C.check('brx', 'दावखाया दै लोंयो।'))); self.assertFalse(any('FIRST DRAFT' in x for x in C.check('hi', 'कौआ आया।')))
    def test_all_official_languages(self): self.assertLessEqual(set('as bn brx doi gu hi kn kok ks mai ml mni mr ne or pa sa sat sd ta te ur'.split()), {p.name for p in (ROOT / 'languages').iterdir()})
    def test_bengali_letter_in_assamese(self): self.assertTrue(any('WRONG LETTER' in x and 'কাৰ' in x for x in C.check('as', 'কার পানী।'))); self.assertFalse(any('WRONG' in x for x in C.check('as', 'কাৰ পানী।')))
    def test_full_stop_is_not_part_of_a_word(self): self.assertEqual(C.words('कौआ आया। ପାଣି ଅଛି।'), ['कौआ', 'आया', 'ପାଣି', 'ଅଛି'])
    def test_mixed_respect(self): self.assertTrue(any('MIXED RESPECT' in x for x in C.check('hi', 'तू जा। आप जाइए।'))); self.assertFalse(any('MIXED' in x for x in C.check('hi', 'तुम जाओ। तुम्हारा घर।')))
    def test_bookish_and_voice(self): r = '\n'.join(C.check('hi', 'किन्तु कौआ उड़ गया।')); self.assertIn('किन्तु', r); self.assertIn('कौवा', r)
    def test_other_script(self): self.assertTrue(any('OTHER SCRIPT' in x and 'पानी' in x for x in C.check('or', 'କାଉ पानी ପିଇଲା।')))
    def test_too_long(self): self.assertTrue(any('TOO LONG' in x for x in C.check('en', 'word ' * 400, 60))); self.assertFalse(any('TOO LONG' in x for x in C.check('en', 'A crow drank.', 60)))
    def test_long_sentence(self): self.assertTrue(any('LONG SENTENCE' in x for x in C.check('en', 'and then ' * 20 + '.')))
    def test_word_endings(self):
        d = sqlite3.connect(':memory:'); d.executescript("create table word(w,pos,gloss,roman,tags);create table form(f,w,tags);create table seen(w,n);insert into word values('କାଉ','noun','crow','','');insert into seen values('ଠିକ',2)")
        self.assertTrue(C.known(d, 'କାଉକୁ', ['କୁ'])); self.assertFalse(C.known(d, 'କାଉକୁ')); self.assertFalse(C.known(d, 'ଠିକ'))
    def test_new_language(self):
        with tempfile.TemporaryDirectory() as t:
            shutil.copytree(ROOT / 'tools', Path(t) / 'tools'); shutil.copytree(ROOT / 'languages', Path(t) / 'languages'); [shutil.copytree(ROOT / x, Path(t) / x) for x in ('core', 'skills', 'chat')]; shutil.copy(ROOT / 'LICENSE', t); run = lambda *a: subprocess.run([sys.executable, '-B', *a], cwd=t, capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(run('tools/new_language.py', 'tcy', 'Tulu', 'ತುಳು').returncode, 0); L = json.loads((Path(t) / 'languages/tcy/language.json').read_text(encoding='utf-8')); self.assertEqual((L['code'], L['name']), ('tcy', 'Tulu'))
            self.assertNotEqual(run('tools/new_language.py', 'tcy', 'Tulu', 'ತುಳು').returncode, 0); self.assertIn('tcy: the story is not in its own script', run('tools/validate.py').stdout)
    def test_checked_needs_a_name(self):
        with tempfile.TemporaryDirectory() as t:
            shutil.copytree(ROOT / 'languages', Path(t) / 'languages'); f = Path(t) / 'languages/or/language.json'; L = json.loads(f.read_text(encoding='utf-8')); L['status'] = 'checked'; f.write_text(json.dumps(L), encoding='utf-8')
            old = V.ROOT; V.ROOT = Path(t)
            try: self.assertIn('or: says checked, but by nobody', V.problems())
            finally: V.ROOT = old


if __name__ == '__main__': unittest.main()

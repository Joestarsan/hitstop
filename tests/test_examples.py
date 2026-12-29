"""The pictures in the repo must be exactly what the code makes today."""
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest
import xml.dom.minidom

from hitstop import problems

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXAMPLES = {'examples.jump': 'examples/jump.svg', 'examples.compare': 'examples/compare.svg',
            'examples.boss_fight': 'examples/boss_fight/fight.svg'}


class ExamplesTest(unittest.TestCase):
    def test_a_fresh_build_changes_nothing(self):
        for module, path in EXAMPLES.items():
            with self.subTest(module):
                file = ROOT / path
                before = file.read_text(encoding='utf-8')
                subprocess.run([sys.executable, '-m', module], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
                self.assertTrue(before == file.read_text(encoding='utf-8'), f'{path} was built from other code')

    def test_the_code_in_the_readme_runs_as_printed(self):
        code = re.search(r'```python\n(.*?)```', (ROOT / 'README.md').read_text(encoding='utf-8'), re.S).group(1)
        with tempfile.TemporaryDirectory() as folder:
            subprocess.run([sys.executable, '-c', f'import sys; sys.path.insert(0, {str(ROOT)!r})\n' + code], cwd=folder,
                           check=True, stdout=subprocess.DEVNULL)
            self.assertIn('box0', (pathlib.Path(folder) / 'jump.svg').read_text(encoding='utf-8'))

    def test_they_are_valid_and_play_on_github(self):
        for path in EXAMPLES.values():
            with self.subTest(path):
                text = (ROOT / path).read_text(encoding='utf-8')
                xml.dom.minidom.parseString(text)
                self.assertEqual(problems(text), [])

    def test_every_class_and_id_that_is_used_exists(self):
        for path in EXAMPLES.values():
            with self.subTest(path):
                text = (ROOT / path).read_text(encoding='utf-8')
                css = re.search(r'<style>(.*?)</style>', text, re.S).group(1)
                used = {c for group in re.findall(r'class="([^"]+)"', text) for c in group.split()}
                self.assertEqual(used - set(re.findall(r'\.([A-Za-z][\w-]*)\{', css)), set())
                ids = set(re.findall(r'\sid="([^"]+)"', text))
                self.assertEqual(set(re.findall(r'(?:href="#|url\(#)([^")]+)', text)) - ids, set())


if __name__ == '__main__':
    unittest.main()

import io
import json
import re
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree

from build_editor import build
from hitstop import problems
from hitstop.__main__ import main
from hitstop.covers import cover
from hitstop.profile import DEMO, GLYPHS, THEMES, fight, pull_label


class Profiles(unittest.TestCase):
    def test_examples_and_offline_editor_are_fresh(self):
        self.assertEqual(build(), Path('docs/index.html').read_text('utf8'))
        for name, scene in {
            'profile': fight('Joestarsan', moves=['COFFEE', 'ONE MORE COFFEE', 'OUT OF OFFICE']),
            'exams': fight('atlas', 'FINAL EXAMS', 'violet', ['OPEN BOOK', 'ALL NIGHT', 'LUCKY GUESS']),
            'skyline': cover('Mika Chen', 'I MAKE TINY GAMES'),
            'terminal': cover('atlas.dev', 'BUILDING TOOLS FOR WRITERS', 'terminal', 'jade')
        }.items():
            self.assertTrue(scene == Path(f'examples/{name}.svg').read_text('utf8'), name)

    def test_public_profile_scenes(self):
        for theme in THEMES:
            for art in (fight('A'*39, 'B'*32, theme, list(map(pull_label, DEMO))),
                        cover('A', 'B', 'skyline', theme), cover('A', 'B', 'terminal', theme)):
                self.assertEqual(problems(art), [])
                self.assertLess(len(art), 150*1024)
                ids = [node.get('id') for node in ElementTree.fromstring(art).iter() if node.get('id')]
                self.assertEqual(len(ids), len(set(ids)))
                self.assertTrue(set(re.findall(r'(?:href="#|url\(#)([^")]+)', art)) <= set(ids))
                self.assertNotIn('__NAME', art)
        self.assertEqual(len(GLYPHS), 44)

    def test_disallow_markup_and_invalid_handles(self):
        for user in ('bad--name', 'abc-', 'a/b', 'a'*40, '', 'a\n'):
            with self.assertRaises(ValueError):
                fight(user)
        with self.assertRaises(ValueError):
            fight('foo', '<SCRIPT>')
        with self.assertRaises(ValueError):
            pull_label('../bad/route#8')
        self.assertLessEqual(len(pull_label('a/' + 'x'*100 + '#321')), 29)

    @patch('hitstop.__main__.urlopen')
    def test_cli_offline_github_and_preservation(self, fetch):
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()):
            path = Path(folder) / 'fight.svg'
            cmd = ['me', '-o', str(path)]
            main(cmd)
            fetch.assert_not_called()
            before = path.read_bytes()
            with self.assertRaises(SystemExit):
                main(cmd)
            fetch.side_effect = OSError('offline')
            with self.assertRaises(SystemExit):
                main(cmd + ['--github', '--force'])
            self.assertEqual(path.read_bytes(), before)
            fetch.side_effect = None
            for items in ([], [{'html_url':'https://github.com/a/test/pull/77', 'title':'@import 🎈'}]):
                fetch.return_value = io.BytesIO(json.dumps(dict(items=items)).encode())
                main(cmd + ['--github', '--force'])
                self.assertIn('is%3Apublic', fetch.call_args[0][0].full_url)
                self.assertIn('test #77' if items else 'QUICK DRAW', path.read_text())
            self.assertIn('https://github.com/a/test/pull/77', out.getvalue())
            fetch.return_value = io.BytesIO(b'{"items":[{"html_url":"https://other.invalid/a/x/pull/1"}]}')
            with self.assertRaises(SystemExit):
                main(cmd + ['--github', '--force'])

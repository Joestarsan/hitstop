import json
import unittest
from pathlib import Path
from make_profile import draft


class Drafts(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path('examples/profile.json').read_text('utf8'))

    def test_no_projects(self):
        self.data['projects'] = []
        self.assertNotIn('Selected work', draft(self.data)['README.md'])

    def test_student(self):
        self.data.update(login='new-student', intro='Learning Python', style='terminal')
        result = draft(self.data)
        self.assertIn('Learning Python', result['README.md'])
        self.assertNotIn('Joestarsan', str(result))

    def test_many(self):
        self.data['projects'] = [dict(self.data['projects'][0], full_name=f'Joestarsan/test{i}') for i in range(100)]
        self.assertEqual(draft(self.data)['README.md'].count('github.com'), 3)

    def test_language_and_injection(self):
        self.data.update(intro='Привет, mình là <script> & 花 [x](link)', heading='Работы')
        result = draft(self.data)
        self.assertNotIn('<script>', result['preview.html'])
        self.assertIn('Работы', result['README.md'])
        self.assertNotIn('[x](link)', result['README.md'])

    def test_do_not_reveal_private_fork_or_unknown_visibility(self):
        project = self.data['projects'][0]
        self.data['projects'] = [dict(project, **flags) for flags in
                                 ({'private': True}, {'visibility': 'internal'}, {'fork': True},
                                  {'archived': True}, {'private': None}, {'full_name':'other/repo'})] + [{}]
        self.assertNotIn('github.com', str(draft(self.data)))

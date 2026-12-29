import pathlib
import tempfile
import unittest

from hitstop import Loop, problems, save, svg


def page(body='', css=''):
    loop = Loop(1)
    loop.rule(css)
    return svg(10, 10, 'test', [loop], body)


class ProblemsTest(unittest.TestCase):
    def test_a_clean_file_passes(self):
        self.assertEqual(problems(page('<use href="#a"/><image href="data:image/png;base64,AAAA"/>'
                                       '<rect fill="url(#g)"/>')), [])

    def test_everything_github_drops_is_found(self):
        for body, css, word in (('<script>1</script>', '', 'script'), ('<g onclick="x()"/>', '', 'event handler'),
                                ('<foreignObject/>', '', 'foreignObject'), ('', '@import "a.css";', '@import'),
                                ('<text>hi</text>', '', 'live text'), ('<image href="a.png"/>', '', 'another file'),
                                ('<image xlink:href="https://a.b/c.png"/>', '', 'another file'),
                                ('', '@font-face{src:url(https://a.b/c.woff2)}', 'inside the CSS')):
            with self.subTest(word=word):
                found = problems(page(body, css))
                self.assertEqual(len(found), 1, found)
                self.assertIn(word, found[0])

    def test_a_still_version_is_required(self):
        self.assertEqual(len(problems('<svg/>')), 1)

    def test_a_broken_file_is_not_written(self):
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / 'a.svg'
            with self.assertRaisesRegex(ValueError, 'script'):
                save(path, page('<script/>'))
            self.assertFalse(path.exists())


if __name__ == '__main__':
    unittest.main()

import pathlib
import tempfile
import unittest
import xml.dom.minidom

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
                                ('<image xmlns:xlink="x" xlink:href="https://a.b/c.png"/>', '', 'another file'),
                                ('', '@font-face{src:url(https://a.b/c.woff2)}', 'inside the CSS')):
            with self.subTest(word=word):
                found = problems(page(body, css))
                self.assertEqual(len(found), 1, found)
                self.assertIn(word, found[0])

    def test_a_still_version_is_required(self):
        self.assertEqual(len(problems('<svg/>')), 1)

    def test_a_title_may_have_special_characters(self):
        text = svg(10, 10, 'Rock & roll <3', [Loop(1)], '')
        self.assertEqual(problems(text), [])
        self.assertEqual(xml.dom.minidom.parseString(text).getElementsByTagName('title')[0].firstChild.data, 'Rock & roll <3')

    def test_a_file_that_cannot_open_is_found(self):
        for body in ('<g>', '<desc>Rock & roll</desc>', '<rect width=10/>', '<use xlink:href="#a"/>'):
            with self.subTest(body):
                found = problems(page(body))
                self.assertEqual(len(found), 1, found)
                self.assertIn('broken XML', found[0])

    def test_a_broken_file_is_not_written(self):
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / 'a.svg'
            with self.assertRaisesRegex(ValueError, 'script'):
                save(path, page('<script/>'))
            self.assertFalse(path.exists())


if __name__ == '__main__':
    unittest.main()

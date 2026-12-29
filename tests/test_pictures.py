import unittest

try:
    from PIL import Image, ImageDraw
except ImportError:
    Image = None

from hitstop.pictures import cut_sheet, key_out, picture, shrink


@unittest.skipUnless(Image, 'needs Pillow')
class PicturesTest(unittest.TestCase):
    def sheet(self):
        """Four drawings on a 2 by 2 grid. The first one reaches into its neighbour's cell."""
        sheet = Image.new('RGBA', (800, 800))
        pen = ImageDraw.Draw(sheet)
        pen.rectangle((60, 300, 460, 340), fill='red')
        pen.rectangle((500, 60, 700, 260), fill='green')
        pen.rectangle((60, 500, 260, 700), fill='blue')
        pen.rectangle((500, 500, 700, 760), fill='white')
        return sheet

    def test_drawings_come_out_whole_and_in_order(self):
        poses = cut_sheet(self.sheet(), 2, 2)
        colors = [pose.getpixel((pose.width // 2, pose.height // 2))[:3] for pose in poses]
        self.assertEqual(colors, [(255, 0, 0), (0, 128, 0), (0, 0, 255), (255, 255, 255)])
        self.assertEqual(poses[0].size, (401, 41))

    def test_a_wrong_count_is_an_error(self):
        with self.assertRaisesRegex(ValueError, 'found 4 separate drawings, expected 6'):
            cut_sheet(self.sheet(), 3, 2)

    def test_magenta_goes_and_the_rest_stays(self):
        image = Image.new('RGB', (3, 1), (255, 0, 255))
        image.putpixel((1, 0), (255, 59, 42))
        image.putpixel((2, 0), (253, 236, 208))
        out = key_out(image)
        self.assertEqual([out.getpixel((x, 0))[3] for x in range(3)], [0, 255, 255])
        self.assertEqual(out.getpixel((2, 0))[:3], (253, 236, 208))

    def test_a_soft_edge_does_not_stay_pink(self):
        half = Image.new('RGB', (1, 1), (159, 104, 214))  # half magenta, half teal
        r, g, b, alpha = key_out(half).getpixel((0, 0))
        self.assertLessEqual(min(r, b), g)
        self.assertTrue(0 < alpha < 255)

    def test_a_pose_keeps_its_size_on_screen(self):
        pose = picture(Image.new('RGBA', (400, 200)), .5, foot=.3)
        self.assertEqual((pose.width, pose.height, pose.foot), (200, 100, .3))
        self.assertTrue(pose.href.startswith('data:image/webp;base64,'))

    def test_shrink_never_makes_a_picture_bigger(self):
        import io
        self.assertEqual(Image.open(io.BytesIO(shrink(Image.new('RGBA', (50, 20)), 500))).width, 50)


if __name__ == '__main__':
    unittest.main()

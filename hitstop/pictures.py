"""Your own drawings: cut a sheet into poses, make the background see-through, embed the result."""
import base64
import io
import pathlib

from .actor import Picture

TYPES = {'.webp': 'webp', '.png': 'png', '.jpg': 'jpeg', '.jpeg': 'jpeg'}


def embed(path):
    """A picture file as text for an href, byte for byte. Needs nothing installed."""
    path = pathlib.Path(path)
    return f'data:image/{TYPES[path.suffix.lower()]};base64,' + base64.b64encode(path.read_bytes()).decode()


def _pillow():
    try:
        from PIL import Image, ImageChops, ImageDraw, ImageFilter
    except ImportError:
        raise SystemExit('cutting pictures needs Pillow: pip install pillow') from None
    return Image, ImageChops, ImageDraw, ImageFilter


def shrink(image, width, quality=72):
    """WebP bytes at most `width` pixels wide. 1.2 times the size on screen is enough."""
    Image, *_ = _pillow()
    width = min(image.width, round(width))
    small = image.resize((width, round(image.height * width / image.width)), Image.LANCZOS)
    out = io.BytesIO()
    small.save(out, 'WEBP', quality=quality, method=6)
    return out.getvalue()


def picture(image, scale, foot=.5):
    """One cut-out drawing as a pose for an Actor. Use the same scale for every pose of a character."""
    width = image.width * scale
    data = shrink(image, width * 1.2)
    href = 'data:image/webp;base64,' + base64.b64encode(data).decode()
    return Picture(href, width, image.height * scale, foot)


def key_out(image, low=40, high=170):
    """Flat magenta (#FF00FF) becomes see-through, without a pink rim around the edges."""
    Image, ImageChops, *_ = _pillow()
    r, g, b = image.convert('RGB').split()
    pink = ImageChops.subtract(ImageChops.darker(r, b), g)  # how magenta each pixel is
    alpha = pink.point(lambda v: 255 if v < low else 0 if v > high else round(255 * (high - v) / (high - low)))
    return Image.merge('RGBA', (ImageChops.subtract(r, pink), g, ImageChops.subtract(b, pink), alpha))


def cut_sheet(image, columns, rows, count=None):
    """Split a sheet with a see-through background into poses, in reading order.

    It follows outlines instead of a grid, so a sword may reach into the next cell.
    """
    Image, ImageChops, ImageDraw, ImageFilter = _pillow()

    def solid(alpha):
        return alpha.point(lambda v: 255 if v > 20 else 0)

    count = count or columns * rows
    image = image.convert('RGBA')
    mask = solid(image.getchannel('A'))
    left = mask.resize((mask.width // 4, mask.height // 4), Image.BOX).point(lambda v: 255 if v > 60 else 0)
    found = []
    while box := left.getbbox():
        pixels = left.load()
        seed = next(((x, y) for y in range(box[1], box[3]) for x in range(box[0], box[2])
                     if pixels[x, y] == 255), None)
        ImageDraw.floodfill(left, seed, 128)
        part = left.point(lambda v: 255 if v == 128 else 0)
        left = left.point(lambda v: 0 if v == 128 else v)
        if part.histogram()[255] < 500:
            continue  # a speck
        around = part.filter(ImageFilter.MaxFilter(3)).resize(mask.size, Image.NEAREST)
        pose = image.copy()
        pose.putalpha(ImageChops.multiply(image.getchannel('A'), around))
        x0, y0, x1, y1 = solid(pose.getchannel('A')).getbbox()
        row = int((y0 + y1) / 2 / image.height * rows)
        found.append((row, (x0 + x1) / 2, pose.crop((x0, y0, x1, y1))))
    if len(found) != count:
        raise ValueError(f'found {len(found)} separate drawings, expected {count}: do two of them touch?')
    return [pose for *_, pose in sorted(found, key=lambda f: f[:2])]

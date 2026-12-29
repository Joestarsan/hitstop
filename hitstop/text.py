"""Text as outlines. A README picture cannot load a font, so letters go in as shapes."""


class Font:
    """Any .ttf, .otf or .woff2 file. Needs fontTools."""

    def __init__(self, path):
        try:
            from fontTools.ttLib import TTFont
        except ImportError:
            raise SystemExit('text needs fontTools: pip install "fonttools[woff]"') from None
        font = TTFont(path)
        self.path_of = font.getGlyphSet()
        self.names = font.getBestCmap()
        self.units = font['head'].unitsPerEm

    def glyphs(self, text, size, x=0, y=0, track=0):
        """[(letter, path data, x, advance)], one entry per letter, for when each one moves alone."""
        from fontTools.pens.svgPathPen import SVGPathPen
        from fontTools.pens.transformPen import TransformPen
        k = size / self.units
        out = []
        for ch in text:
            name = self.names.get(ord(ch))
            if name is None:
                raise ValueError(f'the font has no {ch!r}')
            pen = SVGPathPen(self.path_of, ntos=lambda v: ('%.1f' % v).rstrip('0').rstrip('.'))
            self.path_of[name].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            advance = self.path_of[name].width * k + track
            out.append((ch, pen.getCommands(), x, advance))
            x += advance
        return out

    def path(self, text, size, x=0, y=0, track=0, anchor='start'):
        """(path data, width) of a whole line. `anchor` is start, middle or end."""
        width = sum(advance for *_, advance in self.glyphs(text, size, 0, y, track)) - track
        left = {'start': x, 'middle': x - width / 2, 'end': x - width}[anchor]
        return ''.join(d for _, d, _, _ in self.glyphs(text, size, left, y, track)), width

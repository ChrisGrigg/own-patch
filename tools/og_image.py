"""Draws the 1200 x 630 social share images in the Own Search brand.

Usage, from the repository root:
  python3 tools/og_image.py <Archivo.ttf> og-image.png local
  python3 tools/og_image.py <Archivo.ttf> og-image-seo-services.png seo
Archivo is the variable font from github.com/google/fonts (ofl/archivo). Needs Pillow.
"""
import sys
from PIL import Image, ImageDraw, ImageFont
FONT, OUT, KIND = sys.argv[1], sys.argv[2], sys.argv[3]
EYEBROW, LINE1, (PRE, RED_WORD, POST), SUB, RIGHT = {
    'local': ('LOCAL SEO FOR UK SMALL BUSINESSES', 'Own your local search', ('on ', 'Google Maps', '.'),
              'Start with a free 3 to 5 minute video audit of your profile.', 'One trade, one town.'),
    'seo': ('SEO SERVICES FOR UK SMALL BUSINESSES', 'SEO services,', ('done by an ', 'engineer', '.'),
            'Start with a free 3 to 5 minute video audit of your website.', 'No contract. Cancel any time.'),
}[KIND]
W, H, M = 1200, 630, 80
INK, RED, DARKRED, BEIGE, RULE = (32,30,29), (236,48,19), (174,24,0), (246,241,233), (166,165,164)
def f(size, w):
    x = ImageFont.truetype(FONT, size); x.set_variation_by_axes([w, 100]); return x
im = Image.new('RGB', (W, H), BEIGE); d = ImageDraw.Draw(im)
logo = Image.open('logo-horizontal.png').convert('RGBA'); lw = 440
logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS); im.paste(logo, (M, M), logo)
d.text((M, 190), EYEBROW, font=f(22, 600), fill=DARKRED)
h = f(84, 800); y = 232
d.text((M, y), LINE1, font=h, fill=INK)
x, y2 = M, y + 96
for t, c in ((PRE, INK), (RED_WORD, RED), (POST, INK)):
    d.text((x, y2), t, font=h, fill=c); x += d.textlength(t, font=h)
s = f(32, 400); d.text((M, y2 + 122), SUB, font=s, fill=INK)
d.line([(M, H - 110), (W - M, H - 110)], fill=RULE, width=2)
r = f(28, 600); d.text((M, H - 88), 'ownsearch.co.uk', font=r, fill=INK)
d.text((W - M - d.textlength(RIGHT, font=r), H - 88), RIGHT, font=r, fill=INK)
assert max(x, M + d.textlength(LINE1, font=h), M + d.textlength(SUB, font=s)) < W - M
im.save(OUT, optimize=True)

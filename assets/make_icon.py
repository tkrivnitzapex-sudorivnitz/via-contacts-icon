#!/usr/bin/env python3
"""Generate the Via 'Contacts' launcher icon assets from the icons8 source glyph.
   foreground (adaptive) -> res/drawable-xxxhdpi/cb.png   (432x432, transparent)
   legacy fallback        -> res/mipmap-xxhdpi/ic_launcher.png (144x144, white bg)
"""
from PIL import Image

src = Image.open('contacts-source.png').convert('RGBA')
glyph = src.crop(src.getbbox())

def place(g, px, frac, bg):
    g = g.copy()
    s = (px * frac) / max(g.size)
    g = g.resize((round(g.size[0]*s), round(g.size[1]*s)), Image.LANCZOS)
    canvas = Image.new('RGBA', (px, px), bg or (0,0,0,0))
    canvas.alpha_composite(g, ((px-g.size[0])//2, (px-g.size[1])//2))
    return canvas

place(glyph, 432, 0.55, None).save('cb.png')                      # adaptive foreground
place(glyph, 144, 0.64, (255,255,255,255)).save('ic_launcher.png')# legacy fallback
print('done')

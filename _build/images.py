"""Resize the client's photos into img/*.webp (run: python3 _build/images.py)."""
import glob, os, sys
from PIL import Image, ImageOps
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_src', 'autoboday')
OUT = os.path.join(ROOT, 'img')
fs = sorted(glob.glob(os.path.join(SRC, '*.jpg')))
# index in sorted list -> slug, widths
MAP = {
 0:('exterior-sign-lot',(640,1200)), 1:('white-sedan-rear-masked',(480,900)), 2:('shop-lot-bays',(480,900)),
 3:('suv-side-masked',(480,900)), 4:('office',(640,1200)), 5:('white-sedan-front-masked',(480,900)),
 6:('navy-fender-masked',(480,900)), 7:('bumper-grey-stand',(480,900)), 8:('navy-quarter-masked',(480,900)),
 9:('suv-frame-rack',(480,900)), 10:('bumper-sage-stand',(480,900)), 11:('hood-navy-stand',(480,900)),
 12:('alfa-front-damage',(640,1200)), 13:('navy-rear-masked',(480,900)), 14:('panel-grey-booth',(480,900)),
 15:('navy-sedan-masked',(480,900)), 16:('navy-door-stand',(480,900)), 17:('grey-sedan-masked-booth',(480,900)),
 18:('shop-bay-suv',(480,900)), 19:('bumper-sage-stand-2',(480,900)), 20:('alfa-front-damage-2',(480,900)),
 21:('black-car-masked-booth',(480,900)), 22:('navy-door-masked',(480,900)), 23:('primer-hood-booth',(640,1200)),
 24:('hood-grey-floor',(480,900)), 25:('corolla-primer-doors',(640,1200)), 26:('parts-yard',(480,900)),
 27:('booth-hatchback-masked',(640,960,1440)), 29:('grey-sedan-front-masked',(480,900)),
 30:('shop-floor',(480,900)), 31:('bumper-primer-stand',(480,900)), 32:('bumper-primer-stand-2',(480,900)),
 33:('painter-in-booth',(640,1200)), 34:('grey-sedan-front-booth',(480,900)), 35:('shop-bays-wide',(480,900)),
 36:('bumper-silver-stand',(480,900)), 37:('corolla-finished',(640,1200)), 38:('primer-quarter-booth',(480,900)),
 39:('shop-hood-up',(480,900)), 40:('booth-exterior-truck',(640,1200)), 41:('rav4-frame-rack',(480,900)),
 42:('bmw-front-damage',(480,900)), 43:('door-silver-stand',(480,900)), 44:('logo-sign-wall',(640,1200)),
 45:('lexus-frame-rack',(640,1200)), 46:('frame-machine-booth',(640,1200)), 47:('lexus-finished-rear',(640,1200)),
 48:('bmw-front-damage-2',(480,900)), 49:('lexus-finished-front',(640,1200)), 50:('shop-wide-bmw',(480,900)),
 52:('shop-wide-hood',(480,900)), 53:('shop-wide-alfa',(480,900)), 54:('exterior-evening',(640,1200)),
}
total = 0
for i, (slug, widths) in MAP.items():
    im = ImageOps.exif_transpose(Image.open(fs[i])).convert('RGB')
    for w in widths:
        c = im.copy()
        if c.width > w:
            c = c.resize((w, round(c.height * w / c.width)), Image.LANCZOS)
        p = os.path.join(OUT, f'{slug}-{w}.webp')
        c.save(p, 'WEBP', quality=62 if w >= 900 else 66, method=6)
        total += os.path.getsize(p)
    print(slug, im.size)
print('total KB', total // 1024)

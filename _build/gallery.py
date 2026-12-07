"""Fill <!--GALLERY--> in index.html and sync every <img> width/height with the real file."""
import os, re, html
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
G = [  # slug, category, alt
 ('painter-in-booth','paint','Painter spraying a bumper inside the paint booth'),
 ('alfa-front-damage','collision','Red Alfa Romeo with front-end collision damage'),
 ('grey-sedan-front-booth','paint','Grey sedan in the booth with a fresh coat on the hood and fender'),
 ('lexus-frame-rack','collision','Lexus IS 250 on the frame rack'),
 ('hood-navy-stand','paint','Navy hood freshly painted on a stand in the booth'),
 ('bmw-front-damage','collision','Black BMW with a crushed front end'),
 ('primer-hood-booth','paint','Hood and fender in primer, car masked in the booth'),
 ('frame-machine-booth','shop','Spot welder next to a silver sedan, paint booth behind'),
 ('navy-quarter-masked','paint','Navy car masked for paint, door openings taped off'),
 ('suv-frame-rack','collision','Black SUV with rear damage on the frame rack'),
 ('bumper-sage-stand','paint','Freshly painted bumper on a stand in the booth'),
 ('exterior-sign-lot','shop','The shop lot and sign on Aldine Meadows Rd'),
 ('grey-sedan-masked-booth','paint','Grey car masked in the booth, fresh paint on the front'),
 ('rav4-frame-rack','collision','White Toyota RAV4 on the frame rack'),
 ('navy-door-stand','paint','Navy door painted on a stand'),
 ('shop-wide-alfa','shop','Inside the shop with cars in for collision repair'),
 ('lexus-finished-rear','collision','Silver Lexus IS 250 after repair, rear view'),
 ('primer-quarter-booth','paint','Front end in primer, masked with tape and plastic'),
 ('bmw-front-damage-2','collision','BMW front-end damage, close up of the headlight and fender'),
 ('bumper-grey-stand','paint','Grey bumper painted on a stand'),
 ('navy-sedan-masked','paint','Navy sedan masked for paint in the booth'),
 ('corolla-primer-doors','collision','Toyota Corolla with doors in primer'),
 ('booth-exterior-truck','shop','The blue paint booth with a truck bed under repair'),
 ('white-sedan-rear-masked','paint','White car masked for a rear bumper repaint'),
 ('alfa-front-damage-2','collision','Alfa Romeo front-end damage in the shop'),
 ('black-car-masked-booth','paint','Black car masked in the booth'),
 ('shop-bays-wide','shop','Shop bays with cars waiting for repair'),
 ('bumper-primer-stand-2','paint','Bumper in primer on a stand'),
 ('navy-rear-masked','paint','Navy car masked around the rear wheel arch'),
 ('suv-side-masked','paint','Dark SUV side masked for paint'),
 ('door-silver-stand','paint','Silver door painted on a stand'),
 ('shop-bay-suv','shop','Black SUV in the shop bay'),
 ('navy-fender-masked','paint','Navy front fender masked for paint'),
 ('bumper-silver-stand','paint','Silver bumper on a stand in the booth'),
 ('white-sedan-front-masked','paint','White car masked in the booth'),
 ('navy-door-masked','paint','Navy car with the door masked off'),
 ('grey-sedan-front-masked','paint','Grey sedan front end masked for paint'),
 ('panel-grey-booth','paint','Freshly painted panel in the booth'),
 ('bumper-sage-stand-2','paint','Front bumper painted on a stand'),
 ('bumper-primer-stand','paint','Bumper in primer ready for color'),
 ('hood-grey-floor','paint','Grey hood after paint in the shop'),
 ('shop-floor','shop','Cars in the shop for bodywork'),
 ('shop-hood-up','shop','Cars in the shop with the hood up'),
 ('shop-wide-bmw','shop','The shop floor with cars in for repair'),
 ('shop-wide-hood','shop','Inside the shop'),
 ('shop-lot-bays','shop','The shop yard and bays'),
 ('parts-yard','shop','Parts laid out behind the shop'),
 ('office','shop','The office with the chrome Auto Body Repair sign'),
 ('exterior-evening','shop','The shop in the evening'),
 ('corolla-finished','collision','Toyota Corolla after repair'),
 ('lexus-finished-front','collision','Lexus IS 250 after repair, front view'),
 ('logo-sign-wall','shop','Chrome Auto Body Repair sign on the office wall'),
]
VISIBLE = 12
def pick(slug):
    for small, big in ((480, 900), (640, 1200)):
        if os.path.exists(f'img/{slug}-{small}.webp'):
            return small, big
    raise SystemExit('missing ' + slug)
items = []
for i, (slug, cat, alt) in enumerate(G):
    s, b = pick(slug)
    w, h = Image.open(f'img/{slug}-{s}.webp').size
    extra = ' extra' if i >= VISIBLE else ''
    items.append(f'      <button class="g{extra}" type="button" data-cat="{cat}" data-full="img/{slug}-{b}.webp"><img src="img/{slug}-{s}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{html.escape(alt)}"></button>')
block = ('<!--GALLERY-->\n    <div class="gal collapsed" id="gal">\n' + '\n'.join(items) + '\n    </div>\n'
         f'    <div class="gal-more"><button class="btn btn-line" type="button" id="gal-more">Show all {len(G)} photos</button></div>\n    <!--/GALLERY-->')
src = open('index.html').read()
src = re.sub(r'<!--GALLERY-->.*?<!--/GALLERY-->|<!--GALLERY-->', lambda m: block, src, count=1, flags=re.S)
def fix(m):
    tag = m.group(0)
    s = re.search(r'\ssrc="(img/[^"]+)"', tag)
    if not s or not os.path.exists(s.group(1)): return tag
    w, h = Image.open(s.group(1)).size
    tag = re.sub(r'\swidth="\d+"', f' width="{w}"', tag)
    tag = re.sub(r'\sheight="\d+"', f' height="{h}"', tag)
    return tag
src = re.sub(r'<img\b[^>]*>', fix, src)
open('index.html', 'w').write(src)
print(len(G), 'gallery items')

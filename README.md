# Auto Body Repair - Houston, TX

One-page static site for Auto Body Repair (collision, frame repair, paint, touch ups, insurance claims),
1410 Aldine Meadows Rd, Houston, TX 77032. Hand-written HTML/CSS/JS, no build step needed to serve.

Live preview: https://welcometothenextlevel.github.io/auto-body-repair-houston/

- `index.html` - all markup with the CSS inlined
- `js/main.js` - menu, floating quote button, gallery filters + lightbox, click-to-play reels, quote form.
  The form has no backend: it builds the request and opens a text (with photos) or an email to the shop.
  Phone and email live in `CONTACT` at the top of the file.
- `img/` - WebP photos (480/640 thumbs, 900/1200 large, hero at 640/960/1440), logo, icons, og-image
- `video/` - two of the client's reels (audio stripped), click to play
- `_build/images.py` - re-creates `img/` from the client's originals in `_src/` (not in git)
- `_build/gallery.py` - rewrites the gallery block and syncs every `<img>` width/height

## Placeholders still to fill

    grep -n "\[PHONE\]\|\[HOURS\]\|TODO" index.html js/main.js

- `[PHONE]` (call + text) - in index.html and in `CONTACT.phone` in js/main.js
- `[HOURS]` - Visit card, FAQ and footer
- JSON-LD: add `telephone` and `openingHoursSpecification` once known

## Before launch on the client's domain

Remove the `noindex` meta tag, point the canonical, og:url, og:image and JSON-LD URLs at the real domain.

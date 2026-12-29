"""/art/dali/ sayfasindaki salonlari rooms/*.json dosyalarindan yazar, kucuk resimleri uretir.

  python tools/art_dali/make_rooms.py

Sira "order" alanindadir (yapim yili). Resmi olmayan salon atlanir. Sayfadaki salonlar elle duzeltilmez.
"""
import glob
import html
import json
import os
import re

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PAGE = os.path.join(ROOT, "_pages", "art-dali.html")
IMAGES = os.path.join(ROOT, "images", "art", "dali")
PARTS = (("see", "What you see"), ("about", "What it is about"), ("famous", "Why it is famous"), ("differs", "How ours is different"))


def room(r, first):
    w, h = Image.open(os.path.join(IMAGES, r["id"] + ".png")).size
    t = {k: html.escape(v, quote=k in ("alt", "name")) if isinstance(v, str) else v for k, v in r.items()}
    text = "\n".join(f"        <h3>{head}</h3>\n        <p>{t[k]}</p>" for k, head in PARTS)
    load = 'fetchpriority="high"' if first else 'loading="lazy"'
    return f"""    <section class="dali-room" id="{r['id']}" data-name="{t['name']}">
      <div class="dali-wall"><div class="dali-frame"><img src="/images/art/dali/{r['id']}.png" alt="{t['alt']}" width="{w}" height="{h}" {load}></div></div>
      <nav class="dali-nav" aria-label="Rooms"></nav>
      <div class="dali-label">
        <h2>{t['name']}</h2>
        <p class="dali-facts">{t['facts']} · <a href="{t['link']}">See the real one</a></p>
{text}
      </div>
    </section>"""


def main():
    rooms = []
    for path in glob.glob(os.path.join(HERE, "rooms", "*.json")):
        with open(path, encoding="utf-8") as f:
            r = json.load(f)
        if os.path.exists(os.path.join(IMAGES, r["id"] + ".png")):
            rooms.append(r)
    rooms.sort(key=lambda r: (r["order"], r["id"]))
    os.makedirs(os.path.join(IMAGES, "thumb"), exist_ok=True)
    for r in rooms:
        im = Image.open(os.path.join(IMAGES, r["id"] + ".png")).convert("RGB")
        s = min(im.size)
        x, y = int((im.width - s) * r.get("focus", .5)), int((im.height - s) * .35)
        im.crop((x, y, x + s, y + s)).resize((144, 144), Image.LANCZOS).save(os.path.join(IMAGES, "thumb", r["id"] + ".webp"), quality=82)
    with open(PAGE, encoding="utf-8") as f:
        page = f.read()
    body = "\n\n".join(room(r, i == 0) for i, r in enumerate(rooms))
    new = re.sub(r'(<div id="dali-rooms">\n).*?(  </div>\n\n  <ol)', lambda m: m[1] + body + "\n" + m[2], page, flags=re.S)
    if new != page:
        with open(PAGE, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)
    print(len(rooms), "rooms:", ", ".join(r["id"] for r in rooms))


if __name__ == "__main__":
    main()

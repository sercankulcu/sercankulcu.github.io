"""Make the /art/ card images: images/art/<slug>.webp from images/art/<slug>.png.

The PNGs stay as the originals (scene pages use them as header.image and
share image). The card on /art/ loads the WebP. Lossless WebP keeps the
pixel edges exact and is about half the size of the PNG; lossy WebP is
larger on this kind of picture and blurs the edges.

Idempotent: a WebP whose pixels already match its PNG is not rewritten.

    python tools/make_art_webp.py
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "images" / "art"


def pixels(im):
    im = im.convert("RGBA")
    if im.getchannel("A").getextrema() == (255, 255):
        im = im.convert("RGB")
    return im


def main():
    made = same = 0
    for png in sorted(ART.glob("*.png")):
        webp = png.with_suffix(".webp")
        with Image.open(png) as im:
            src = pixels(im)
        if webp.exists():
            with Image.open(webp) as old:
                cur = pixels(old)
            if cur.mode == src.mode and cur.size == src.size and cur.tobytes() == src.tobytes():
                same += 1
                continue
        src.save(webp, "WEBP", lossless=True, quality=100, method=6, exact=True)
        made += 1
        print(f"{webp.relative_to(ROOT).as_posix()}  {png.stat().st_size} -> {webp.stat().st_size}")
    print(f"{made} written, {same} up to date")


if __name__ == "__main__":
    main()

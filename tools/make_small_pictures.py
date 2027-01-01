"""Create the small gallery version of every picture that does not have one.

Needs Pillow: python -m pip install pillow
"""

from pathlib import Path

from PIL import Image

IMAGES = Path(__file__).parent.parent / "site" / "images"
WIDTH = 1000

for original in sorted(IMAGES.glob("*.jpg")):
    small = IMAGES / "small" / f"{original.stem}.webp"
    if small.exists():
        continue
    small.parent.mkdir(exist_ok=True)
    with Image.open(original) as picture:
        picture.thumbnail((WIDTH, picture.height))
        picture.convert("RGB").save(small, quality=80)
        print(f'{small.name}: width="{picture.width}" height="{picture.height}", {small.stat().st_size // 1024} KB')

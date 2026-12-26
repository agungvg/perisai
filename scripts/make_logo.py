"""Perisai logo: shield + swipe check. PNG (never JPG)."""
import pathlib
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[1]
S = 1024
INK = (16, 42, 38, 255)      # deep teal-ink
TEAL = (13, 110, 92, 255)
GOLD = (212, 160, 32, 255)
PAPER = (247, 243, 233, 255)

img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
# shield body
shield = [(512, 70), (830, 190), (830, 470), (512, 950), (194, 470), (194, 190)]
d.polygon(shield, fill=INK)
inner = [(512, 150), (752, 242), (752, 462), (512, 862), (272, 462), (272, 242)]
d.polygon(inner, fill=TEAL)
# gold swipe arc: thick check that reads as a swipe tick
d.line([(360, 520), (478, 638), (682, 392)], fill=GOLD, width=86, joint="curve")
for x, y in [(360, 520), (478, 638), (682, 392)]:
    d.ellipse([x - 43, y - 43, x + 43, y + 43], fill=GOLD)
# paper dot = the message being judged
d.ellipse([512 - 34, 268 - 34, 512 + 34, 268 + 34], fill=PAPER)

img.save(ROOT / "assets" / "logo.png")
img.resize((256, 256), Image.LANCZOS).save(ROOT / "assets" / "logo-256.png")
print("logo.png + logo-256.png written")

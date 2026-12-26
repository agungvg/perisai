"""Render Perisai demo video from PIL slides + real web screenshot (ffmpeg)."""
import pathlib, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
W, H = 1280, 720
PAPER, INK, MUT, TEAL, GOLD, RED, CARD, LINE = (247,243,233),(16,42,38),(92,106,97),(13,110,92),(212,160,32),(179,55,42),(255,253,246),(221,211,186)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def f(p, s): return ImageFont.truetype(p, s)

SCENES = [
 (10, "title", "Swipe the scam away.", "Perisai — a guardian that stops the scam\nbefore the savings are gone."),
 (15, "kpi", "70% faced a scam. 73% on WhatsApp.", "Indonesian adults, last 12 months (GASA 2026 survey).\nRp9.1 trillion reported lost to the national anti-scam centre."),
 (20, "web", "Play it in 10 seconds", "Scam or safe? Swipe real-pattern messages.\nThe game is the training. The training is the product."),
 (15, "cite", "Every verdict cites its signals", "OTP ask +34 · authority threat +20 · urgency +14\nSCAM 86/100 — advice in Bahasa and English. No black box."),
 (15, "prove", "Receipts, not promises", "Each verdict hash-chained. Message stored only as SHA-256.\nTamper with one receipt and the chain breaks. Tested."),
 (15, "agent", "Agents prove who they are", "TradeBot: unlimited, no proof, no expiry — denied 82/100.\nCapped, expiring, identity-proven — approved."),
 (15, "ask", "The honest gap. The ask.", "Paraphrase probe: 0/10 — published. Grant funds field data\n+ open model. $25,000 · 3 milestones · MIT · agungvg.github.io/perisai"),
]

def slide(kind, title, body):
    img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=TEAL)
    logo = Image.open(ROOT / "assets/logo.png").convert("RGBA")
    if kind == "title":
        big = logo.resize((300, 300)); img.paste(big, (W//2-150, 40), big)
        d.text((W//2, 420), title, font=f(FS, 64), anchor="mm", fill=INK)
        y = 500
        for i, line in enumerate(body.split("\n")):
            d.text((W//2, y+i*44), line, font=f(FR, 32), anchor="mm", fill=MUT)
    elif kind == "web":
        shot = Image.open(ROOT / "evidence/web-desktop.png").convert("RGB")
        shot.thumbnail((760, 560))
        img.paste(shot, (W-800, 90))
        d.rectangle([W-800, 90, W-800+shot.width, 90+shot.height], outline=INK, width=3)
        small = logo.resize((80, 80)); img.paste(small, (56, 44), small)
        d.text((150, 84), "PERISAI", font=f(FB, 28), anchor="lm", fill=TEAL)
        y = 200
        for line in textwrap.wrap(title, 16):
            d.text((60, y), line, font=f(FS, 46), fill=INK); y += 56
        y += 14
        for line in body.split("\n"):
            for wline in textwrap.wrap(line, 26):
                d.text((60, y), wline, font=f(FR, 27), fill=MUT); y += 38
    else:
        small = logo.resize((92, 92)); img.paste(small, (56, 44), small)
        d.text((170, 90), "PERISAI", font=f(FB, 30), anchor="lm", fill=TEAL)
        y = 205
        for line in textwrap.wrap(title, 34):
            d.text((70, y), line, font=f(FS, 52), fill=INK); y += 62
        y += 18
        if kind in ("cite", "agent"):
            d.rounded_rectangle([70, y, W-70, y+84], 16, fill=INK)
            txt = "SCAM 86/100 · otp_ask +34 · impersonation +18 · urgency +14" if kind == "cite" \
                else "DENIED 82/100 · unbounded +34 · no identity +30 · no expiry +18"
            d.text((100, y+42), txt, font=f(FM, 27), anchor="lm", fill=(247, 243, 233)); y += 114
        if kind == "ask":
            d.rounded_rectangle([70, y, W-70, y+84], 16, fill=CARD, outline=LINE, width=2)
            d.rectangle([70, y, 80, y+84], fill=RED)
            d.text((105, y+42), "probe recall 0/10 · false alarms 0/10 · published as-is",
                   font=f(FM, 28), anchor="lm", fill=INK); y += 114
        for line in body.split("\n"):
            d.text((70, y), line, font=f(FR, 33), anchor="lm", fill=MUT); y += 46
    d.text((70, H-40), "Demo data synthetic + labelled · stats: GASA 2026 survey / IASC reported losses · MIT",
           font=f(FR, 20), fill=MUT)
    return img

import sys
only = [int(x) for x in sys.argv[1:]] or None
tmp = ROOT / "video/_frames"; tmp.mkdir(parents=True, exist_ok=True)
parts = []
for i, (dur, kind, title, body) in enumerate(SCENES):
    if only is not None and i not in only:
        parts.append(tmp / f"s{i}.mp4"); continue
    png = tmp / f"s{i}.png"; slide(kind, title, body).save(png)
    mp4 = tmp / f"s{i}.mp4"; parts.append(mp4)
    subprocess.run(["ffmpeg", "-y", "-loop", "1", "-i", str(png), "-t", str(dur), "-r", "24",
                    "-vf", "scale=1280:720,format=yuv420p", "-c:v", "libx264",
                    "-preset", "ultrafast", "-crf", "23", str(mp4)],
                   check=True, capture_output=True)
lst = tmp / "list.txt"
lst.write_text("".join(f"file '{p}'\n" for p in parts))
out = ROOT / "video/perisai-demo.mp4"
subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                "-c", "copy", str(out)], check=True, capture_output=True)
print(out, out.stat().st_size, "bytes")

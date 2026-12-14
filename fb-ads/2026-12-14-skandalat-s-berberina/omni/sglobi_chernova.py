"""Assemble a silent draft of the berberine-scandal video from the Omni Flash chunks.

Adds the step cards (paper background, "Стъпка N") and the one-word black cards,
in the order of the script. Voice, captions and the product shot come later.
Output: ./chernova.mp4 (720x1280, 24 fps, no audio).
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random

HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(HERE, "video")
TMP = os.path.join(HERE, "tmp_cards")
os.makedirs(TMP, exist_ok=True)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
W, H = 720, 1280


def paper(text, path):
    random.seed(text)
    im = Image.new("RGB", (W, H), (244, 237, 224))
    d = ImageDraw.Draw(im)
    for _ in range(400):  # light pencil hatching for a paper feel
        x, y = random.randint(0, W), random.randint(0, H)
        d.line((x, y, x + random.randint(20, 80), y - random.randint(5, 30)), fill=(226, 217, 200), width=1)
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, 72)
    tw, th = d.textbbox((0, 0), text, font=f)[2:]
    bx, by = (W - tw) // 2 - 40, (H - th) // 2 - 30
    d.rounded_rectangle((bx, by, bx + tw + 80, by + th + 60), radius=18, outline=(60, 55, 50), width=4)
    d.text(((W - tw) // 2, (H - th) // 2 - 8), text, font=f, fill=(50, 45, 40))
    im.save(path)


def black(text, path):
    im = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, 76)
    tw, th = d.textbbox((0, 0), text, font=f)[2:]
    d.text(((W - tw) // 2, (H - th) // 2), text, font=f, fill=(255, 255, 255))
    im.save(path)


def still(img, sec, name):
    out = os.path.join(TMP, name + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", img, "-t", str(sec), "-r", "24",
                    "-vf", "format=yuv420p", "-c:v", "libx264", "-pix_fmt", "yuv420p", out], check=True)
    return out


def clip(name, start=None, dur=None):
    src = os.path.join(V, name + ".mp4")
    out = os.path.join(TMP, name + "_n.mp4")
    cmd = ["ffmpeg", "-v", "error", "-y"]
    if start is not None:
        cmd += ["-ss", str(start)]
    cmd += ["-i", src]
    if dur is not None:
        cmd += ["-t", str(dur)]
    cmd += ["-an", "-vf", f"scale={W}:{H},fps=24,format=yuv420p", "-c:v", "libx264", out]
    subprocess.run(cmd, check=True)
    return out


def card(n):
    p = os.path.join(TMP, f"step{n}.png"); paper(f"Стъпка {n}", p); return still(p, 1.5, f"step{n}")


def bcard(word, name):
    p = os.path.join(TMP, name + ".png"); black(word, p); return still(p, 1.0, name)


parts = [
    clip("c01_kuka"),
    card(1), clip("c02_stapka1a"), clip("c03_stapka1b"),
    card(2), clip("c04_stapka2"), bcard("КОРЕНЪТ", "b_korenat"),
    card(3), clip("c05_stapka3", 0, 11),
    card(4), clip("c06_stapka4"), bcard("ДВА ПЪТИ", "b_dva_pati"),
    card(5), clip("c07_stapka5a"), clip("c08_stapka5b", 0, 9), clip("c08b_simptomi"),
    clip("c09_stapka5c"), clip("c10_stapka5d"), clip("c11_stapka5e"), clip("c12_stapka5f"),
    card(6), clip("c13_stapka6"),
    card(7), clip("c14_stapka7a"), clip("c15_stapka7b"), clip("c16_final"),
]
lst = os.path.join(TMP, "list.txt")
with open(lst, "w") as f:
    for p in parts:
        f.write(f"file '{p}'\n")
out = os.path.join(HERE, "chernova.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                "-c:v", "libx264", "-crf", "23", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], check=True)
print(out)

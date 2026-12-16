"""Make a 1080x1920 Reel cover (thumbnail) in the Deal Ledger grid style.

Style: dark, desaturated background, a small letter-spaced kicker line,
then a big stacked headline in heavy caps, each line sized to fill the
width, alternating white and gold. Text sits in the middle 3:4 area so
Instagram's profile-grid crop shows all of it.

Usage:
  python3 tools/cover.py plans/<id>.json            # reads plan["cover"]
  python3 tools/cover.py --kicker "NEW TO BRRRR?" --line "BRRRR:w" --line "IN 5 STEPS.:g" \
      --bg shots/r1202_deal.jpg --out covers/test.jpg

plan["cover"] = {"kicker": "NEW TO RENTALS?",
                 "lines": [["HOW MUCH", "w"], ["CASH FOR", "w"], ["YOUR FIRST", "g"], ["RENTAL?", "g"]],
                 "bg": "broll/<clip>.mp4"}           # bg optional: a still/screenshot or a b-roll clip (frame at 1s)
Writes covers/<id>.jpg. Use it as videoThumbnailUrl:
  https://raw.githubusercontent.com/flipdealcalc/media/main/covers/<id>.jpg
"""
import argparse, glob, json, os, random, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

W, H = 1080, 1920
X0, X1 = 84, 996                      # text column (inside the 3:4 grid crop)
WHITE = (246, 246, 242)
GOLD = (233, 178, 82)
KICK = (150, 170, 190)
TINT = (30, 36, 33)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(ROOT, "tools", "fonts")


def font(size, w="InterDisplay-Black.otf"):
    return ImageFont.truetype(os.path.join(FD, w), size)


def background(path):
    if path and os.path.exists(path) and path.lower().endswith((".mp4", ".mov", ".webm")):
        import subprocess, tempfile
        still = tempfile.mktemp(suffix=".jpg")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "1", "-i", path, "-frames:v", "1", still], check=True)
        path = still
    if path and os.path.exists(path):
        im = Image.open(path).convert("RGB")
        im = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(0.5, 0.35))
        im = ImageOps.grayscale(im).convert("RGB")
        im = im.filter(ImageFilter.GaussianBlur(7))
        im = ImageEnhance.Brightness(im).enhance(0.24)
        im = Image.blend(im, Image.new("RGB", (W, H), TINT), 0.45)
    else:
        im = Image.new("RGB", (W, H), TINT)
    # darken toward the middle-bottom where the text sits
    shade = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(shade)
    for y in range(H):
        t = max(0.0, min(1.0, (y - 500) / 900))
        d.line([(0, y), (W, y)], fill=int(150 * t))
    return Image.composite(Image.new("RGB", (W, H), (12, 14, 13)), im, shade)


def fit_line(draw, text, max_size=210, min_size=60):
    """Largest size where the line fits the column width."""
    lo, hi = min_size, max_size
    while lo < hi:
        mid = (lo + hi + 1) // 2
        l, t, r, b = draw.textbbox((0, 0), text, font=font(mid))
        if r - l <= X1 - X0:
            lo = mid
        else:
            hi = mid - 1
    return lo


def make(kicker, lines, bg, out):
    im = background(bg)
    d = ImageDraw.Draw(im)
    sizes = [fit_line(d, t) for t, _ in lines]
    # cap the biggest line so short words don't become huge
    cap = int(min(sizes) * 1.45)
    sizes = [min(s, cap) for s in sizes]
    heights = []
    for (t, _), s in zip(lines, sizes):
        l, tp, r, b = d.textbbox((0, 0), t, font=font(s))
        heights.append((tp, b))
    gap = 6
    block = sum(b - tp for tp, b in heights) + gap * (len(lines) - 1)
    kf = font(34, "InterDisplay-ExtraBold.otf")
    kh = 34 + 30
    top = 960 - (block + kh) // 2          # centered on the grid crop's middle
    top = max(560, top)
    # kicker, letter-spaced
    x = X0
    for ch in kicker.upper():
        d.text((x, top), ch, font=kf, fill=KICK)
        x += d.textlength(ch, font=kf) + 5
    y = top + kh
    for (t, c), s, (tp, b) in zip(lines, sizes, heights):
        d.text((X0 - 4, y - tp), t, font=font(s), fill=GOLD if c == "g" else WHITE)
        y += (b - tp) + gap
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    im.save(out, "JPEG", quality=90)
    return out


def default_bg(seed):
    shots = sorted(glob.glob(os.path.join(ROOT, "shots", "*.jpg")))
    return random.Random(seed).choice(shots) if shots else None


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("plan", nargs="?")
    ap.add_argument("--kicker", default="")
    ap.add_argument("--line", action="append", default=[])
    ap.add_argument("--bg")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.plan:
        p = json.load(open(a.plan))
        c = p.get("cover")
        if not c:
            sys.exit(f"{a.plan}: no 'cover' in plan")
        bg = c.get("bg") and os.path.join(ROOT, c["bg"]) or default_bg(p["id"])
        out = os.path.join(ROOT, "covers", p["id"] + ".jpg")
        print(make(c.get("kicker", ""), [tuple(l) for l in c["lines"]], bg, out))
    else:
        lines = [tuple(s.rsplit(":", 1)) for s in a.line]
        print(make(a.kicker, lines, a.bg, a.out))

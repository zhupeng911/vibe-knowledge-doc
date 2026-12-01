"""封面：4:3 / 3:4 → image/，16:9 → 工程目录（cover_first 接成片开头帧）
python3 cover.py"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import vkit

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../.."))
GOLD, GOLD_L, CREAM = (214, 172, 96), (246, 214, 150), (236, 228, 212)
TITLE, SUB = "稳赢下注法", "为什么都输给了同一个数字"

def font(kind, px): return ImageFont.truetype(vkit.FONTS[kind], int(px), index=vkit.FONT_INDEX.get(kind, 0))

def cover_fit(im, w, h, fx=0.5, fy=0.5):
    s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    l = int((im.width - w) * fx); t = int((im.height - h) * fy)
    return im.crop((l, t, l + w, t + h))

def gold_text(base, xy, s, f, anchor="mm", glow=18, grad=True, stroke=2):
    """鎏金字：竖向金色渐变 + 外发光 + 暗描边"""
    W, H = base.size
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).text(xy, s, font=f, anchor=anchor, fill=255, stroke_width=stroke, stroke_fill=255)
    bb = mask.getbbox()
    shadow = Image.new("RGB", (W, H), (0, 0, 0))
    base.paste(shadow, (6, 8), mask.filter(ImageFilter.GaussianBlur(8)))
    if glow:
        g = Image.new("RGB", (W, H), (200, 140, 50))
        gm = mask.filter(ImageFilter.GaussianBlur(glow)).point(lambda v: int(v * 0.55))
        base.paste(g, (0, 0), gm)
    y0, y1 = bb[1], bb[3]
    yy = np.linspace(0, 1, H)[:, None]
    k = np.clip((yy * H - y0) / max(1, y1 - y0), 0, 1)
    top, mid, bot = np.array((255, 240, 196)), np.array((228, 176, 88)), np.array((150, 96, 40))
    col = np.where(k < 0.5, top + (mid - top) * (k / 0.5), mid + (bot - mid) * ((k - 0.5) / 0.5))
    fill = Image.fromarray(np.repeat(col[:, None, :], W, 1).reshape(H, W, 3).astype(np.uint8)) if grad else Image.new("RGB", (W, H), GOLD_L)
    base.paste(fill, (0, 0), mask)
    edge = Image.new("L", (W, H), 0)
    ImageDraw.Draw(edge).text(xy, s, font=f, anchor=anchor, fill=0, stroke_width=stroke, stroke_fill=255)
    return bb

def frame(d, W, H, m):
    for k, (inset, w) in enumerate(((m, 4), (m + 14, 1))):
        d.rectangle([inset, inset, W - inset, H - inset], outline=GOLD if k == 0 else (150, 118, 64), width=w)
    for cx, cy in ((m, m), (W - m, m), (m, H - m), (W - m, H - m)):
        d.rectangle([cx - 14, cy - 14, cx + 14, cy + 14], fill=(20, 16, 10), outline=GOLD_L, width=3)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=GOLD_L)

def plaque(base, cx, y, size):
    d = ImageDraw.Draw(base)
    f = font("song", size)
    s = "【Vibe知识大赏】"
    w = d.textlength(s, font=f)
    x0, x1, y0, y1 = cx - w / 2 - size * 0.8, cx + w / 2 + size * 0.8, y - size * 0.85, y + size * 0.85
    d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=(26, 20, 12), outline=GOLD, width=4)
    d.rounded_rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], radius=6, outline=(150, 118, 64), width=1)
    gold_text(base, (cx, y), s, f, glow=10, stroke=1)

def wheel_disc(d_size):
    im = Image.open(os.path.join(HERE, "img/raw/roulette_wheel_wiesbaden.jpg")).convert("RGB")
    # 轮盘照片：取轮心附近的方块做圆形
    s = min(im.size); sq = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2)).resize((d_size, d_size), Image.LANCZOS)
    m = Image.new("L", (d_size, d_size), 0); ImageDraw.Draw(m).ellipse([0, 0, d_size, d_size], fill=255)
    return sq, m.filter(ImageFilter.GaussianBlur(d_size * 0.02))

def make(W, H, out, layout):
    bg = Image.open(os.path.join(HERE, "img/raw/monte_carlo_gambling_room_photochrom.jpg")).convert("RGB")
    base = cover_fit(bg, W, H, 0.5, 0.45)
    base = Image.blend(base, Image.new("RGB", (W, H), (8, 12, 26)), 0.72)   # 深海军蓝压暗
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W * 0.5) / (W * 0.6)) ** 2 + ((yy - H * 0.5) / (H * 0.6)) ** 2)
    vig = np.clip(1.15 - 0.75 * r ** 1.6, 0.25, 1.1)[..., None]
    base = Image.fromarray(np.clip(np.asarray(base, np.float32) * vig, 0, 255).astype(np.uint8))
    U = min(W, H)
    # 轮盘照片（圆形）+ 金环 + 发光
    D = int(U * layout["wheel"])
    wx, wy = int(W * layout["wx"]), int(H * layout["wy"])
    disc, m = wheel_disc(D)
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([wx - D * 0.56, wy - D * 0.56, wx + D * 0.56, wy + D * 0.56], fill=170)
    base.paste(Image.new("RGB", (W, H), (210, 150, 60)), (0, 0), glow.filter(ImageFilter.GaussianBlur(D * 0.08)))
    disc = Image.blend(disc, Image.new("RGB", disc.size, (0, 0, 0)), 0.25)
    base.paste(disc, (wx - D // 2, wy - D // 2), m)
    d = ImageDraw.Draw(base)
    d.ellipse([wx - D / 2 - 6, wy - D / 2 - 6, wx + D / 2 + 6, wy + D / 2 + 6], outline=GOLD, width=6)
    # 金粉
    rng = np.random.default_rng(3)
    for _ in range(140):
        x, y, rr = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1, 3.2)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(250, 220, 150))
    # 大号 37 水印
    gold_text(base, (int(W * layout["nx"]), int(H * layout["ny"])), "37", font("geo", U * layout["nsize"]), glow=40, stroke=2)
    # 压一层暗底给标题
    ty = int(H * layout["ty"])
    band = Image.new("L", (W, H), 0)
    ImageDraw.Draw(band).rectangle([0, ty - U * 0.17, W, ty + U * 0.2], fill=150)
    base.paste(Image.new("RGB", (W, H), (4, 6, 14)), (0, 0), band.filter(ImageFilter.GaussianBlur(U * 0.06)))
    d = ImageDraw.Draw(base)
    frame(d, W, H, int(U * 0.03))
    plaque(base, W // 2, int(H * layout["py"]), U * 0.042)
    gold_text(base, (W // 2, ty), TITLE, font("song", U * layout["tsize"]), glow=26, stroke=3)
    f2 = font("song", U * layout["ssize"])
    sy = ty + int(U * layout["sgap"])
    sw = ImageDraw.Draw(base).textlength(SUB, font=f2)
    d = ImageDraw.Draw(base)
    for s_ in (-1, 1):
        x0 = W / 2 + s_ * (sw / 2 + U * 0.03); x1 = x0 + s_ * U * 0.12
        d.line([(x0, sy), (x1, sy)], fill=GOLD, width=3)
        d.ellipse([x1 - 5, sy - 5, x1 + 5, sy + 5], fill=GOLD_L)
    gold_text(base, (W // 2, sy), SUB, f2, glow=8, grad=False, stroke=1)
    base.save(out, quality=94)
    print("cover →", out, base.size)

L169 = dict(wheel=0.95, wx=0.83, wy=0.62, nx=0.13, ny=0.80, nsize=0.34, py=0.11, ty=0.47, tsize=0.21, ssize=0.058, sgap=0.19)
L43 = dict(wheel=0.80, wx=0.80, wy=0.70, nx=0.17, ny=0.74, nsize=0.36, py=0.11, ty=0.44, tsize=0.17, ssize=0.05, sgap=0.16)
L34 = dict(wheel=0.95, wx=0.5, wy=0.82, nx=0.5, ny=0.26, nsize=0.36, py=0.08, ty=0.53, tsize=0.17, ssize=0.055, sgap=0.15)

if __name__ == "__main__":
    make(1920, 1080, os.path.join(HERE, "cover_16x9.jpg"), L169)
    make(1600, 1200, os.path.join(ROOT, "image/稳赢下注法4*3.jpg"), L43)
    make(1200, 1600, os.path.join(ROOT, "image/稳赢下注法3*4.jpg"), L34)

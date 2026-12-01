"""所有"稳赢"下注法，都输给了同一个数字 —— Vibe知识大赏 · 黑金 + 实图佐证 · 16:9

python3 prep_sim.py                              B08 赛跑示意轨迹 → build/sim.json
python3 video.py preview out.jpg 3 10 22        抽帧自查
python3 video.py frames                          全片帧
python3 mix.py                                   人声 + 音效 + BGM → build/audio.wav
python3 video.py encode ../../finalcut/稳赢下注法_16x9_成片.mp4
"""
import json, math, os, re, random
import numpy as np
from PIL import Image, ImageDraw
import vkit
from vkit import *

HERE = os.path.dirname(os.path.abspath(__file__))
_TJ = json.load(open(os.path.join(HERE, "build/timings.json")))
IDS = sorted(_TJ["beats"])
BT = {}
for _i in IDS:
    _b = _TJ["beats"][_i]
    BT[_i] = {"t0": float(_b["start"]), "t1": float(_b["end"]), "text": _b["text"], "chars": [float(x) for x in _b["chars"]]}
TOTAL = float(_TJ["total"])
TAIL = 4.0
DUR = round(TOTAL + TAIL, 2)
LOUDNORM = True
SEAL = "赌"
vkit.BG = BG = (10, 10, 12)
CX, CY = W / 2, H / 2
SIM = json.load(open(os.path.join(HERE, "build/sim.json")))

# 轮盘配色
R_RED = (176, 38, 34)
R_BLK = (26, 24, 24)
R_GRN = (24, 128, 72)
WIN = (96, 196, 128)
LOSE = (214, 84, 64)

# ---------- 旁白对位 ----------
def T(bid, phrase, end=False):
    b = BT[bid]; i = b["text"].find(phrase)
    if i < 0: raise KeyError(f"{bid}: 找不到「{phrase}」")
    ch = b["chars"]
    if end:
        j = i + len(phrase)
        return ch[j] if j < len(ch) else b["t1"]
    return ch[i]

def B0(bid): return BT[bid]["t0"]
def B1(bid): return BT[bid]["t1"]
def up(t, t0, d=0.5): return ease((t - t0) / d)
def gone(t, t0, d=0.4): return 1 - ease((t - t0) / d)

# ---------- 图片 ----------
IMG_DIR = os.path.join(HERE, "img/raw")
_IMC = {}
def img(name):
    if name not in _IMC:
        p = os.path.join(IMG_DIR, name)
        if not os.path.exists(p): _IMC[name] = None
        else:
            im = Image.open(p).convert("RGB"); im.thumbnail((2600, 2600), Image.LANCZOS); _IMC[name] = im
    return _IMC[name]

def _blend_paste(cv, tile, x0, y0, a):
    X, Y = int(x0 * SS), int(y0 * SS)
    if a < 0.999:
        under = cv.im.crop((X, Y, X + tile.width, Y + tile.height))
        tile = Image.blend(under, tile, clamp(a))
    cv.im.paste(tile, (X, Y))

def photo(cv, name, x0, y0, x1, y1, a=1.0, zoom=1.0, fx=0.5, fy=0.5, border=True, fit="cover", caption=None, cap_a=None, darken=0.0):
    """图片卡：cover/contain 填进框，zoom>1 以 (fx, fy) 为中心放大（Ken Burns），细金边 + 底部图注"""
    if a <= 0: return
    im = img(name)
    if im is None: return
    bw, bh = int((x1 - x0) * SS), int((y1 - y0) * SS)
    iw, ih = im.size
    if fit == "cover":
        s = max(bw / iw, bh / ih) * zoom
        cw, ch = bw / s, bh / s
        cx, cy = fx * iw, fy * ih
        l = clamp(cx - cw / 2, 0, iw - cw); t_ = clamp(cy - ch / 2, 0, ih - ch)
        tile = im.transform((bw, bh), Image.EXTENT, (l, t_, l + cw, t_ + ch), Image.BILINEAR)
    else:
        s = min(bw / iw, bh / ih)
        tw_, th_ = int(iw * s), int(ih * s)
        tile = Image.new("RGB", (bw, bh), cv.bg)
        tile.paste(im.resize((tw_, th_), Image.BILINEAR), ((bw - tw_) // 2, (bh - th_) // 2))
    if darken > 0:
        tile = Image.blend(tile, Image.new("RGB", tile.size, (0, 0, 0)), clamp(darken))
    _blend_paste(cv, tile, x0, y0, a)
    if border:
        rect(cv, x0, y0, x1, y1, outline=sc(GOLD, 0.8), w=2, a=a)
        for cx_, cy_ in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
            gdot(cv, cx_, cy_, 8, GOLD_L, a * 0.5)
    if caption:
        ca = a if cap_a is None else cap_a
        w = Fp('song', 22 * SS).getlength(caption) / SS
        rect(cv, x0, y1 - 40, x0 + w + 32, y1, fill=(8, 8, 10), a=ca * 0.85)
        rich(cv, [(caption, CREAM_D, 22, 'song')], x0 + 16, y1 - 12, 'l', ca)

def full(cv, name, t, t0, a, zoom0=1.0, zoom1=1.08, d=8.0, fx=0.5, fy=0.5, darken=0.35):
    """满屏实图 + 慢推"""
    photo(cv, name, 0, 0, W, H, a, zoom=lerp(zoom0, zoom1, clamp((t - t0) / d)), fx=fx, fy=fy, border=False, darken=darken)

def credit(cv, s, a, x=60, y=H - 150):
    """满屏图的左下图注"""
    if a <= 0: return
    w = Fp('song', 22 * SS).getlength(s) / SS
    rect(cv, x - 14, y - 30, x + w + 14, y + 10, fill=(6, 6, 8), a=a * 0.75, r=4)
    rich(cv, [(s, CREAM_D, 22, 'song')], x, y, 'l', a)

# ---------- 图元 ----------
def panel(cv, x0, y0, x1, y1, a, fill=(12, 12, 14)):
    rect(cv, x0, y0, x1, y1, fill=fill, outline=sc(GOLD, 0.55), w=1.5, a=a, r=6)

def tag(cv, s, x, y, a, c=GOLD_L, size=36, font='song', anchor='m', plate=True, gl=0.7):
    if a <= 0: return
    w = Fp(font, size * SS).getlength(s) / SS
    x0 = x - w / 2 if anchor == 'm' else (x - w if anchor == 'r' else x)
    if plate:
        rect(cv, x0 - 22, y - size * 1.02, x0 + w + 22, y + size * 0.42, fill=(8, 8, 10), outline=sc(GOLD, 0.45), w=1, a=a * 0.88, r=6)
    rich(cv, [(s, c, size, font, gl)], x0, y, 'l', a)

def seal(cv, s, x, y, size, t, t0, a=1.0):
    """朱印：从 1.6 倍砸下来"""
    if t < t0 or a <= 0: return
    u = ease((t - t0) / 0.22)
    k = lerp(1.6, 1.0, u); aa = a * clamp(u * 4)
    n = len(s); cols = 1 if n <= 3 else 2
    rows = math.ceil(n / cols)
    w = size * cols * k + size * 0.5 * k; h = size * rows * k + size * 0.5 * k
    rect(cv, x - w / 2, y - h / 2, x + w / 2, y + h / 2, fill=RED, a=aa * 0.95, r=4)
    rect(cv, x - w / 2 + 5, y - h / 2 + 5, x + w / 2 - 5, y + h / 2 - 5, outline=(236, 214, 196), w=2, a=aa * 0.8, r=3)
    for i, ch in enumerate(s):
        c = i % cols if cols > 1 else 0
        r = i // cols if cols > 1 else i
        cx_ = x + (c - (cols - 1) / 2) * size * k
        cy_ = y + (r - (rows - 1) / 2) * size * k + size * 0.36 * k
        rich(cv, [(ch, (246, 232, 218), size * k * 0.92, 'kai')], cx_, cy_, 'm', aa)

def bubble(cv, s, x, y, a, size=40, c=GOLD_L, tail=(-1, 1)):
    if a <= 0: return
    k = lerp(0.8, 1.0, a)
    w = Fp('kai', size * SS).getlength(s) / SS * k
    x0, x1, y0, y1 = x - w / 2 - 30, x + w / 2 + 30, y - size * 0.9 * k, y + size * 0.65 * k
    tx, ty = x + tail[0] * w * 0.25, y1
    polygon(cv, [(tx - 16, ty - 2), (tx + 16, ty - 2), (tx + tail[0] * 34, ty + 34 * tail[1])], fill=(16, 14, 12), a=a)
    rect(cv, x0, y0, x1, y1, fill=(16, 14, 12), outline=GOLD, w=2, a=a, r=22)
    rich(cv, [(s, c, size * k, 'kai', 0.7)], x, y + size * 0.3 * k, 'm', a)

def arrow(cv, x0, y0, x1, y1, c=GOLD_L, w=3, a=1.0, head=18, glow=0.8):
    if a <= 0 or math.dist((x0, y0), (x1, y1)) < 2: return
    ang = math.atan2(y1 - y0, x1 - x0)
    bx, by = x1 - head * math.cos(ang), y1 - head * math.sin(ang)
    line(cv, [(x0, y0), (bx, by)], c, w, a, glow=glow)
    polygon(cv, [(x1, y1), (bx + head * 0.5 * math.sin(ang), by - head * 0.5 * math.cos(ang)),
                 (bx - head * 0.5 * math.sin(ang), by + head * 0.5 * math.cos(ang))], fill=c, a=a)

def big(cv, s, x, y, size, c, a, font='geo', gl=0.9):
    rich(cv, [(s, c, size, font, gl)], x, y, 'm', a)

def chip(cv, x, y, r, a, label="", c=GOLD, txt=(20, 16, 10), size=None):
    """金色筹码：外圈 + 6 道白色刻纹 + 内圈 + 面额"""
    if a <= 0: return
    ellipse(cv, x, y, r, fill=c, a=a)
    for k in range(6):
        ang = k * math.pi / 3
        px, py = x + math.cos(ang) * r * 0.86, y + math.sin(ang) * r * 0.86
        ellipse(cv, px, py, r * 0.12, fill=(240, 232, 214), a=a * 0.9)
    ellipse(cv, x, y, r * 0.66, fill=sc(c, 0.78), outline=(240, 226, 190), w=max(1, r * 0.04), a=a)
    gdot(cv, x, y, r * 1.2, GOLD_L, a * 0.35)
    if label:
        rich(cv, [(label, txt, size or r * 0.62, 'geo')], x, y + (size or r * 0.62) * 0.36, 'm', a)

def stack(cv, x, y, n, a, r=46, c=GOLD):
    """一摞筹码（侧视）：n 枚，从 y 往上堆"""
    for k in range(int(n)):
        yy = y - k * r * 0.24
        ellipse(cv, x, yy, r, fill=sc(c, 0.55), outline=(240, 226, 190), w=1, a=a)
        rect(cv, x - r, yy - r * 0.12, x + r, yy, fill=sc(c, 0.7), a=a)
    if n > 0:
        yy = y - (int(n) - 1) * r * 0.24
        ellipse(cv, x, yy - r * 0.12, r, fill=c, outline=(240, 226, 190), w=1, a=a)

def cell(cv, x, y, s, fill, a, txt=None, tc=CREAM, r=4, fs=0.45):
    if a <= 0: return
    rect(cv, x - s / 2, y - s / 2, x + s / 2, y + s / 2, fill=fill, a=a, r=r)
    if txt: rich(cv, [(txt, tc, s * fs, 'geo')], x, y + s * fs * 0.36, 'm', a)

# 欧洲单零轮盘（真实排列）
WHEEL = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26]
REDS = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}
def pocket_col(n): return R_GRN if n == 0 else (R_RED if n in REDS else R_BLK)

def wheel(cv, x, y, R, a, rot=0.0, lit=37, hi=None, nums=True, split=0.0):
    """代码轮盘：37 格扇形；lit=点亮到第几格；hi(n)→额外高亮系数；split>0 时红格向左、黑+零向右分离"""
    if a <= 0: return
    r0 = R * 0.62
    ellipse(cv, x, y, R * 1.06, fill=(52, 34, 20), outline=sc(GOLD, 0.7), w=3, a=a)
    for i, n in enumerate(WHEEL):
        a0 = rot + (i - 0.5) * 2 * math.pi / 37 - math.pi / 2
        a1 = a0 + 2 * math.pi / 37
        on = clamp(lit - i)
        col = pocket_col(n)
        dx = 0
        if split > 0:
            dx = -split * 260 if n in REDS else split * 260
        k = 0.35 + 0.65 * on
        if hi: k = max(k, hi(n))
        pts = [(x + dx + math.cos(a0 + (a1 - a0) * u / 4) * R, y + math.sin(a0 + (a1 - a0) * u / 4) * R) for u in range(5)]
        pts += [(x + dx + math.cos(a1 - (a1 - a0) * u / 4) * r0, y + math.sin(a1 - (a1 - a0) * u / 4) * r0) for u in range(5)]
        polygon(cv, pts, fill=sc(col, k) if col != R_BLK else sc((60, 56, 56), k), a=a)
        if nums and on > 0:
            am = (a0 + a1) / 2
            rich(cv, [(str(n), (240, 232, 214), R * 0.075, 'geo')], x + dx + math.cos(am) * R * 0.82, y + math.sin(am) * R * 0.82 + R * 0.026, 'm', a * on)
    if split <= 0:
        ellipse(cv, x, y, r0, fill=(70, 46, 26), outline=sc(GOLD, 0.6), w=2, a=a)
        ellipse(cv, x, y, r0 * 0.5, fill=(110, 80, 40), a=a)
        for k in range(4):
            ang = rot * 1.3 + k * math.pi / 2
            line(cv, [(x, y), (x + math.cos(ang) * r0 * 0.8, y + math.sin(ang) * r0 * 0.8)], GOLD, 5, a, glow=0.4)
        ellipse(cv, x, y, r0 * 0.12, fill=GOLD_L, a=a)

def pocket_xy(x, y, R, idx, rot=0.0, rr=0.82):
    am = rot + idx * 2 * math.pi / 37 - math.pi / 2
    return x + math.cos(am) * R * rr, y + math.sin(am) * R * rr

def disclaimer(cv, s, a):
    if a <= 0: return
    tag(cv, s, W - 70, 196, a, CREAM_D, 22, anchor='r', gl=0)

# ======================= 场景 =======================
def _dots(n, p, seed):
    R = random.Random(seed); return [R.random() < p for _ in range(n)]
DOTS = _dots(1200, 0.889, 5)

def s01(cv, t):
    """B01 钩子：加倍 → 四十万场赢快九成 → 亏了 → 四位选手"""
    b = "B01"
    ts, tr, tl, tc = T(b, "加倍"), T(b, "我让电脑"), T(b, "亏了"), T(b, "今天就把")
    # 1 枚筹码落下并裂变
    a1 = gone(t, tr + 0.2, 0.4)
    if a1 > 0:
        wheel(cv, CX, 470, 430, a1 * 0.45 * up(t, 0, 0.6), rot=t * 0.9, nums=False)
        fall = up(t, 0.15, 0.45)
        n = 1 if t < ts else (2 if t < ts + 0.25 else (4 if t < ts + 0.5 else 8))
        for k in range(n):
            ang = k * 2 * math.pi / n
            rr = 0 if n == 1 else lerp(0, 150 + 40 * (n > 4), up(t, ts + 0.06 * k, 0.3))
            chip(cv, CX + math.cos(ang) * rr, lerp(-120, 470, fall) + math.sin(ang) * rr, 74, a1 * fall, "10")
        tag(cv, "输了就加倍", CX, 800, up(t, 0.4, 0.4) * a1, GOLD_L, 60)
    # 四十万场：点阵 40×30
    a2 = up(t, tr, 0.4) * gone(t, tc, 0.5)
    if a2 > 0:
        fill = clamp((t - T(b, "跑了")) / 2.2)
        lose_k = up(t, tl, 0.5)
        x0, y0, s = 330, 210, 21
        for i, ok in enumerate(DOTS):
            if i / len(DOTS) > fill: break
            c = WIN if ok else LOSE
            if lose_k > 0: c = lerpc(c, (70, 70, 74) if ok else LOSE, lose_k)
            ellipse(cv, x0 + (i % 40) * s, y0 + (i // 40) * s, 7, fill=c, a=a2)
        n = int(400000 * fill)
        rich(cv, [("模拟场次", CREAM_D, 30, 'song')], 1300, 300, 'l', a2)
        rich(cv, [(f"{n:,}", CREAM, 64, 'geo')], 1300, 380, 'l', a2)
        ar = up(t, T(b, "赢了快九成"), 0.4)
        rich(cv, [("成功率", CREAM_D, 30, 'song')], 1300, 480, 'l', a2 * ar)
        rich(cv, [("88.9%", WIN, 96, 'geo', 0.8)], 1300, 590, 'l', a2 * ar)
        al = up(t, tl, 0.3)
        rich(cv, [("平均盈亏", CREAM_D, 30, 'song')], 1300, 690, 'l', a2 * al)
        rich(cv, [("−22", LOSE, 120 * lerp(1.4, 1, al), 'geo', 1.0)], 1300, 820, 'l', a2 * al)
        disclaimer(cv, "示意 · 模拟：本金 1000，赚 100 就走", a2)
    # 四位选手
    a3 = up(t, tc - 0.2, 0.5)
    if a3 > 0:
        full(cv, "monte_carlo_casino_photochrom_1890s.jpg", t, tc, a3, 1.02, 1.12, 6, fy=0.45, darken=0.45)
        names = ["倍投", "斐波那契", "达朗贝尔", "反马丁格尔"]
        for k, nm in enumerate(names):
            ak = up(t, T(b, "一个个") + 0.18 * k, 0.35) * a3
            x = 330 + k * 420
            panel(cv, x - 170, 560, x + 170, 760, ak)
            chip(cv, x, 625, 34, ak, str(k + 1), size=30)
            rich(cv, [(nm, GOLD_L, 40, 'song', 0.6)], x, 728, 'm', ak)
        tag(cv, "号称“稳赢”的下注法", CX, 300, up(t, T(b, "四种") - 0.2, 0.4) * a3, GOLD_L, 56)
        credit(cv, "蒙特卡洛赌场，1890 年代彩色照片（美国国会图书馆）", a3, y=H - 140)

def s02(cv, t):
    """B02 策略一 · 倍投：怎么玩 + 卡萨诺瓦"""
    b = "B02"
    tk = T(b, "大情圣")
    a1 = gone(t, tk - 0.1, 0.4)
    if a1 > 0:
        photo(cv, "roulette_wheel_wiesbaden.jpg", 80, 170, 760, 850, a1, zoom=1.05 + 0.03 * (t - B0(b)), caption="单零轮盘（威斯巴登赌场）")
        tag(cv, "策略一 · 倍投", 1290, 250, up(t, B0(b) + 0.1, 0.4) * a1, GOLD_L, 56)
        rich(cv, [("Martingale", DIM, 26, 'geoi')], 1290, 310, 'm', up(t, T(b, "马丁格尔"), 0.4) * a1)
        tf = T(b, "输了就翻倍")
        bets = [10, 20, 40, 80]
        for k, v in enumerate(bets):
            ak = up(t, tf + 0.32 * k, 0.3) * a1
            x = 950 + k * 190; yb = 720
            h = 30 + v * 3.6
            last = k == len(bets) - 1
            win_k = up(t, T(b, "只要赢一把"), 0.3) if last else 1
            c = (WIN if last else LOSE)
            rect(cv, x - 60, yb - h * ak, x + 60, yb, fill=sc(GOLD, 0.75), a=ak)
            rich(cv, [(str(v), CREAM, 36, 'geo')], x, yb - h * ak - 14, 'm', ak)
            mark = "✓" if last else "✗"
            rich(cv, [(mark, c, 40, 'song')], x, yb + 48, 'm', ak * (win_k if last else 1))
        line(cv, [(880, 720), (1700, 720)], DIM, 1.5, a1 * up(t, tf, 0.3))
        al = up(t, T(b, "前面输的"), 0.4) * a1
        if al > 0:
            panel(cv, 900, 800, 1680, 900, al)
            rich(cv, [("−10 −20 −40 ", LOSE, 40, 'geo'), ("+80", WIN, 40, 'geo'), ("  =  ", CREAM, 40, 'geo'),
                      ("+10", GOLD_L, 52 * lerp(1.3, 1, up(t, T(b, "倒赚"), 0.3)), 'geo', 1.0)], 1290, 868, 'm', al)
    # 卡萨诺瓦
    a2 = up(t, tk - 0.2, 0.5)
    if a2 > 0:
        photo(cv, "casanova_portrait.jpg", 170, 170, 170 + 560, 170 + 700, a2, zoom=1.02 + 0.02 * (t - tk), fy=0.4, caption="卡萨诺瓦像（其弟弗朗切斯科绘，约 1750）")
        tm = T(b, "回忆录")
        am = up(t, tm - 0.2, 0.5)
        photo(cv, "casanova_histoire_manuscript.jpg", 860, 170, 860 + 520, 170 + 700, am, zoom=1.0, caption="《我的一生》手稿")
        aq = up(t, tm + 0.4, 0.5)
        if aq > 0:
            panel(cv, 1180, 520, 1840, 700, aq, fill=(10, 10, 12))
            rich(cv, [("« Jouant à la martingale,", GOLD_L, 30, 'geoi')], 1210, 580, 'l', aq)
            rich(cv, [("j'ai perdu des très grosses sommes »", GOLD_L, 30, 'geoi')], 1210, 622, 'l', aq)
            rich(cv, [("“玩马丁格尔，我输了很大的数目”", CREAM_D, 26, 'song')], 1210, 672, 'l', aq)
        td = T(b, "钻石")
        ad = up(t, td - 0.1, 0.3)
        if ad > 0:
            u = ease((t - td) / 1.0)
            x, y = lerp(620, 1500, u), lerp(360, 820, u) - math.sin(u * math.pi) * 160
            polygon(cv, [(x, y - 40), (x + 34, y - 10), (x, y + 44), (x - 34, y - 10)], fill=(170, 220, 240), outline=(240, 250, 255), a=ad * (1 - 0.6 * u))
            gdot(cv, x, y, 50, (170, 220, 240), ad * (1 - u))
            tag(cv, "情人的钻石", 1510, 850, up(t, td + 0.5, 0.3), GOLD_L, 40)

def s03(cv, t):
    """B03 连输十把 → 0.13% → 据说 1913 → 26 把黑 → 赌徒 → 我没有记忆"""
    b = "B03"
    tq, tm = T(b, "你说千分之"), T(b, "据说")
    a1 = gone(t, tq - 0.1, 0.35)
    if a1 > 0:
        t10 = T(b, "十块起押")
        tag(cv, "倍投怕连输", 560, 230, up(t, B0(b), 0.4) * a1, GOLD_L, 56)
        x0, yb, H0 = 260, 860, 690
        top = 10240
        line(cv, [(x0 - 40, yb), (x0 + 11 * 120, yb)], DIM, 1.5, a1)
        y1000 = yb - 1000 / top * H0
        dashed(cv, x0 - 40, x0 + 11 * 120, y1000, LOSE, a1 * 0.9, 14, 10, 2)
        rich(cv, [("本金 1000", LOSE, 26, 'song')], x0 - 40, y1000 - 14, 'l', a1)
        for k in range(11):
            v = 10 * 2 ** k
            ak = up(t, t10 + 0.3 * k, 0.25) * a1
            if ak <= 0: break
            h = max(4, v / top * H0) * ak
            x = x0 + k * 120 + 40
            last = k == 10
            rect(cv, x - 40, yb - h, x + 40, yb, fill=(GOLD_L if last else sc(GOLD, 0.7)), a=ak)
            if k >= 6 or last:
                rich(cv, [(f"{v:,}", GOLD_L if last else CREAM, 46 if last else 26, 'geo', 0.9 if last else 0)], x, yb - h - 14, 'm', ak)
            rich(cv, [(f"第{k + 1}把", DIM, 20, 'song')], x, yb + 34, 'm', ak)
        nl = int(clamp((t - t10) / 0.3 + 1, 0, 10)) if t > t10 else 0
        for k in range(nl):
            cell(cv, 300 + k * 64, 300, 52, LOSE, a1, "输" if False else None)
            rich(cv, [("输", (250, 240, 230), 28, 'song')], 300 + k * 64, 310, 'm', a1)
        lost = 10 * (2 ** nl - 1)
        if nl: rich(cv, [("已经亏了 ", CREAM_D, 34, 'song'), (f"{lost:,}", LOSE, 56, 'geo', 0.6)], 980, 320, 'l', a1)
        tag(cv, "第 11 把：10,240", 1000, 420, up(t, T(b, "一万零二百四"), 0.3) * a1, GOLD_L, 50)
    a2 = up(t, tq - 0.2, 0.35) * gone(t, tm - 0.1, 0.35)
    if a2 > 0:
        x0, y0, s = 560, 190, 20
        for i in range(1000):
            x, y = x0 + (i % 40) * s, y0 + (i // 40) * s
            on = i == 517
            rect(cv, x, y, x + s - 4, y + s - 4, fill=(LOSE if on else (44, 42, 40)), a=a2 * (1 if not on else 0.6 + 0.4 * math.sin(t * 10) ** 2))
        gdot(cv, x0 + 37 * s + 8, y0 + 12 * s + 8, 40, LOSE, a2)
        big(cv, "0.13%", CX, 780, 110, LOSE, a2)
        rich(cv, [("连输十把的概率 ≈ 一千次里 1.3 次", CREAM_D, 30, 'song')], CX, 850, 'm', a2)
    # 1913
    tg, tr, tn = T(b, "一屋子"), T(b, "轮盘：不好意思"), T(b, "二十六把黑")
    a3 = up(t, tm - 0.2, 0.5) * gone(t, tg, 0.4)
    if a3 > 0:
        full(cv, "monte_carlo_gambling_room_photochrom.jpg", t, tm, a3, 1.0, 1.1, 6, darken=0.4)
        tag(cv, "据说 · 1913 年 8 月 18 日", 380, 220, a3, GOLD_L, 40)
        credit(cv, "蒙特卡洛赌场大厅，1890 年代（美国国会图书馆）", a3)
        k = int(clamp((t - tn + 0.4) / 1.6) * 26)
        if k > 0:
            panel(cv, 150, 560, 1770, 720, a3, fill=(8, 8, 10))
            for i in range(k):
                x = 200 + i * 59
                ellipse(cv, x, 640, 24, fill=(22, 20, 20), outline=sc(GOLD, 0.6), w=1.5, a=a3)
            big(cv, f"黑 × {k}", CX, 820, 72, GOLD_L, a3, font='song')
    a4 = up(t, tg - 0.2, 0.4) * gone(t, tr - 0.1, 0.35)
    if a4 > 0:
        full(cv, "monte_carlo_la_roulette_met.jpg", t, tg, a4, 1.05, 1.25, 4, fx=0.45, fy=0.45, darken=0.15)
        bubble(cv, "下一把总该出红了吧？", 1300, 240, up(t, T(b, "下一把"), 0.3) * a4, 46)
        credit(cv, "Sem《轮盘》，约 1910（大都会艺术博物馆）", a4)
    a5 = up(t, tr - 0.2, 0.4)
    if a5 > 0:
        full(cv, "munch_roulette_monte_carlo.jpg", t, tr, a5, 1.0, 1.08, 4, darken=0.3)
        bubble(cv, "不好意思，我没有记忆", CX, 300, up(t, T(b, "不好意思"), 0.3) * a5, 56, tail=(0, 1))
        credit(cv, "蒙克《蒙特卡洛的轮盘》，1892", a5)

FIB = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
def s04(cv, t):
    """B04 策略二 · 斐波那契"""
    b = "B04"
    t0 = B0(b)
    tc, tl = T(b, "涨得是慢"), T(b, "连输十把")
    a1 = gone(t, tc, 0.4)
    if a1 > 0:
        photo(cv, "fibonacci_portrait.jpg", 120, 180, 480, 640, up(t, t0 + 0.2, 0.4) * a1, caption="斐波那契像（19 世纪版画）")
        tag(cv, "策略二 · 斐波那契", 1150, 240, up(t, t0 + 0.2, 0.4) * a1, GOLD_L, 56)
        rich(cv, [("倍投太猛 → 慢点涨", CREAM_D, 34, 'song')], 1150, 330, 'm', up(t, t0 + 0.6, 0.4) * a1 * gone(t, T(b, "数列") - 0.3, 0.3))
        ab = up(t, T(b, "数列") - 0.3, 0.4) * a1
        photo(cv, "liber_abbaci_rabbits_f124r.jpg", 560, 300, 860, 760, ab, fit="cover", fy=0.5, caption="《计算之书》兔子问题页")
        rect(cv, 790, 330, 850, 740, outline=GOLD_L, w=3, a=ab * up(t, T(b, "一、一"), 0.3))
        # 数列
        ts = T(b, "一、一")
        for k, v in enumerate(FIB[:8]):
            ak = up(t, ts + 0.22 * k, 0.3) * a1
            x = 980 + k * 112; y = 470
            cell(cv, x, y, 92, (24, 22, 20), ak, str(v), GOLD_L)
            rect(cv, x - 46, y - 46, x + 46, y + 46, outline=sc(GOLD, 0.5), w=1, a=ak, r=4)
        # 光标：输了往后一格，赢了退两格
        tw = T(b, "赢了")
        tL = T(b, "往后走")
        if t > tL:
            pos = lerp(0, 1, up(t, tL, 0.4))
            pos = lerp(pos, pos + 3, up(t, ts + 0.6, 2.0))
            pos = lerp(pos, pos - 2, up(t, tw, 0.4))
            x = 980 + pos * 112
            polygon(cv, [(x, 560), (x - 18, 590), (x + 18, 590)], fill=GOLD_L, a=a1)
            gdot(cv, x, 575, 30, GOLD_L, a1 * 0.7)
        rich(cv, [("输 → 后走一格", LOSE, 34, 'song')], 1000, 680, 'l', up(t, tL, 0.3) * a1)
        rich(cv, [("赢 → 退两格", WIN, 34, 'song')], 1400, 680, 'l', up(t, tw, 0.3) * a1)
    a2 = up(t, tc - 0.2, 0.4)
    if a2 > 0:
        acc = 0; x0, yb = 300, 840
        line(cv, [(x0 - 30, yb), (x0 + 10 * 130, yb)], DIM, 1.5, a2)
        for k, v in enumerate(FIB):
            ak = up(t, tc + 0.3 + 0.2 * k, 0.25) * a2
            if ak <= 0: break
            acc += v
            x = x0 + k * 130 + 40; h = v * 9 * ak
            rect(cv, x - 44, yb - h, x + 44, yb, fill=sc(GOLD, 0.75), a=ak)
            rich(cv, [(str(v), CREAM, 30, 'geo')], x, yb - h - 12, 'm', ak)
        n = int(sum(FIB[:max(0, min(10, int((t - tc - 0.3) / 0.2) + 1))])) if t > tc + 0.3 else 0
        rich(cv, [("连输十把，累计押出", CREAM_D, 32, 'song')], 620, 330, 'm', a2 * up(t, tl, 0.3))
        rich(cv, [(str(n), GOLD_L, 120, 'geo', 0.9), (" 注", GOLD_L, 60, 'song', 0.6)], 620, 460, 'm', a2 * up(t, tl, 0.3))
        tag(cv, "只是死得慢一点", 620, 600, up(t, T(b, "只是死得"), 0.3) * a2, GOLD_L, 48)
        tag(cv, "策略二 · 斐波那契", 700, 230, a2 * 0.8, GOLD_L, 36)

# 达朗贝尔：28 输 22 赢的一组顺序（固定种子），逐把记账
def _dal_seq():
    R = random.Random(4)
    while True:
        s = [0] * 28 + [1] * 22; R.shuffle(s)
        u, net, ok = 1, 0, True
        for w in s:
            net += u if w else -u
            u = max(1, u - 1) if w else u + 1
        if net == 1: return s
DAL = _dal_seq()

def s05(cv, t):
    """B05 策略三 · 达朗贝尔：输 28 赢 22 还赚一注"""
    b = "B05"
    tag(cv, "策略三 · 达朗贝尔", CX, 220, up(t, T(b, "策略三"), 0.4), GOLD_L, 56)
    ai = up(t, B0(b) - 0.1, 0.4) * gone(t, T(b, "输了加一注") - 0.3, 0.4)
    if ai > 0:
        rich(cv, [("连输时，下一注涨多快？", CREAM, 44, 'song', 0.4)], CX, 330, 'm', ai)
        x0, x1, y0, hh = 460, 1460, 880, 460
        line(cv, [(x0, y0), (x1, y0)], DIM, 1.5, ai); line(cv, [(x0, y0), (x0, y0 - hh)], DIM, 1.5, ai)
        pr = clamp((t - B0(b)) / 2.4)
        for fn, nm, c in ((lambda n: 2 ** n, "倍投 ×2", LOSE), (lambda n: FIB[min(9, int(n))] * 1.0, "斐波那契", GOLD), (lambda n: n + 1, "达朗贝尔 +1", WIN)):
            pts = [(lerp(x0, x1, i / 60), y0 - math.log2(fn(9 * i / 60) + 1) / math.log2(513) * hh) for i in range(int(60 * pr) + 1)]
            line(cv, pts, c, 4, ai, glow=0.8)
            if pr > 0.95: rich(cv, [(nm, c, 32, 'song', 0.5)], pts[-1][0] + 20, pts[-1][1] + 10, 'l', ai)
        rich(cv, [("连输次数 →", DIM, 24, 'song')], x1, y0 + 40, 'r', ai)
    ts = T(b, "输了加一注")
    a1 = up(t, ts - 0.2, 0.4) * gone(t, T(b, "输二十八把") - 0.3, 0.4)
    if a1 > 0:
        steps = [1, 2, 3, 2, 3, 4, 3, 2, 1]
        for k, v in enumerate(steps):
            ak = up(t, ts + 0.22 * k, 0.25) * a1
            x = 420 + k * 135; yb = 800
            rect(cv, x - 50, yb - v * 90 * ak, x + 50, yb, fill=sc(GOLD, 0.75), a=ak)
            if k > 0:
                w = v < steps[k - 1]
                rich(cv, [("赢 −1" if w else "输 +1", WIN if w else LOSE, 26, 'song')], x, yb + 40, 'm', ak)
            rich(cv, [(str(v), CREAM, 34, 'geo')], x, yb - v * 90 * ak - 14, 'm', ak)
    tk = T(b, "输二十八把")
    a2 = up(t, tk - 0.3, 0.4)
    if a2 > 0:
        fill = clamp((t - tk) / 2.6)
        u, net = 1, 0
        for i, w in enumerate(DAL):
            if i / 50 >= fill: break
            net += u if w else -u
            u = max(1, u - 1) if w else u + 1
            x, y = 300 + (i % 25) * 42, 420 + (i // 25) * 56
            cell(cv, x, y, 34, (WIN if w else LOSE), a2)
        nl = sum(1 for w in DAL[:int(fill * 50)] if not w); nw = int(fill * 50) - nl
        big(cv, f"输 {nl} : 赢 {nw}", 800, 640, 60, CREAM, a2, font='song', gl=0)
        rich(cv, [("账本", CREAM_D, 32, 'song')], 1620, 400, 'm', a2)
        done = up(t, T(b, "居然还能"), 0.3)
        col = GOLD_L if done > 0 else (LOSE if net < 0 else CREAM)
        rich(cv, [((f"{net:+d}" if done <= 0 else "+1"), col, 110 * lerp(1.3, 1, done) if done > 0 else 90, 'geo', 0.8), (" 注", col, 50, 'song')], 1620, 540, 'm', a2)
        if done > 0:
            gdot(cv, 1600, 510, 90, GOLD_L, done * 0.5)

def s06(cv, t):
    """B06 达朗贝尔本人 + bug + 窟窿"""
    b = "B06"
    tj, tb, th = T(b, "他就坚信"), T(b, "这套下注法"), T(b, "输赢差距")
    a0 = gone(t, th - 0.1, 0.4)
    photo(cv, "dalembert_la_tour.jpg", 140, 160, 140 + 560, 160 + 720, a0 * up(t, B0(b), 0.5), zoom=1.03 + 0.02 * (t - B0(b)), fy=0.35,
          caption="达朗贝尔（1717–1783），德·拉图尔绘")
    rich(cv, [("Jean le Rond d'Alembert", DIM, 26, 'geoi')], 420, 930, 'm', a0 * up(t, B0(b) + 0.4, 0.5))
    a1 = up(t, tj - 0.2, 0.4) * gone(t, tb, 0.4)
    if a1 > 0:
        photo(cv, "ecu_louis_xv_1766.jpg", 860, 260, 1780, 720, a1, fit="contain", border=False)
        rich(cv, [("路易十五埃居银币，1766", CREAM_D, 22, 'song')], 1320, 760, 'm', a1)
        n = int(clamp((t - tj) / 1.2) * 5)
        rich(cv, [("正 " * n, GOLD_L, 40, 'song')], 1320, 220, 'm', a1)
        bubble(cv, "该出反面了吧？", 1420, 860, up(t, T(b, "下回越该"), 0.3) * a1, 44)
    a2 = up(t, tb - 0.2, 0.4) * gone(t, th - 0.1, 0.4)
    if a2 > 0:
        photo(cv, "encyclopedie_title_page.jpg", 900, 180, 1300, 720, a2, caption="他主编的《百科全书》")
        panel(cv, 1380, 380, 1800, 520, a2)
        rich(cv, [("达朗贝尔系统", GOLD_L, 44, 'song', 0.6)], 1590, 470, 'm', a2)
        ug = up(t, T(b, "bug"), 0.5)
        if ug > 0:
            bx, by = lerp(1250, 1700, ug), lerp(700, 390, ug)
            for k in range(6):
                for j in range(4):
                    if (k + j) % 2 == 0 or j == 1:
                        rect(cv, bx + k * 10 - 30, by + j * 10 - 20, bx + k * 10 - 21, by + j * 10 - 11, fill=(120, 230, 120), a=a2)
            tag(cv, "BUG", bx, by - 40, a2 * ug, (140, 240, 140), 34, font='geo')
    a3 = up(t, th - 0.2, 0.4)
    if a3 > 0:
        D = int(1 + clamp((t - th) / 2.6) * 9)
        tag(cv, "输赢差距一拉开", CX, 200, a3, GOLD_L, 48)
        s = 44
        for d in range(1, D + 1):
            for j in range(d):
                x = 380 + (d - 1) * (s + 5); y = 880 - j * (s + 5)
                rect(cv, x, y - s, x + s, y, fill=LOSE, a=a3 * 0.85, r=3)
        rich(cv, [("差距 ", CREAM_D, 36, 'song'), (str(D), GOLD_L, 56, 'geo')], 1300, 520, 'l', a3)
        rich(cv, [("要补的窟窿 ", CREAM_D, 36, 'song'), (str(D * (D + 1) // 2), LOSE, 72, 'geo', 0.8)], 1300, 640, 'l', a3)
        rich(cv, [("D(D+1)/2", DIM, 28, 'geoi')], 1300, 710, 'l', a3)

def s07(cv, t):
    """B07 策略四 · 反马丁格尔"""
    b = "B07"
    tf, tw, tp = T(b, "策略四"), T(b, "赢了才加码"), T(b, "可它要")
    a0 = gone(t, tw - 0.2, 0.4)
    if a0 > 0:
        full(cv, "roulette_my_number.jpg", t, B0(b), a0 * up(t, B0(b) - 0.2, 0.4), 1.0, 1.1, 5, darken=0.62)
        names = ["倍投", "斐波那契", "达朗贝尔"]
        for k, nm in enumerate(names):
            x = 420 + k * 360
            panel(cv, x - 150, 420, x + 150, 620, a0)
            rich(cv, [(nm, CREAM, 38, 'song')], x, 510, 'm', a0)
            rich(cv, [("追输", LOSE, 30, 'song')], x, 570, 'm', a0 * up(t, B0(b) + 0.3 + 0.2 * k, 0.3))
        af = up(t, tf - 0.1, 0.35)
        panel(cv, 1410, 400, 1770, 640, af * a0)
        rich(cv, [("反马丁格尔", GOLD_L, 42, 'song', 0.8)], 1590, 510, 'm', af * a0)
        rich(cv, [("追赢", WIN, 30, 'song')], 1590, 570, 'm', af * a0)
    tag(cv, "策略四 · 反马丁格尔", CX, 220, up(t, tf, 0.4), GOLD_L, 56)
    a1 = up(t, tw - 0.3, 0.4) * gone(t, tp - 0.1, 0.4)
    if a1 > 0:
        photo(cv, "casino_chips_stack.jpg", 120, 300, 820, 860, a1, zoom=1.05, caption="筹码")
        n = 1 + int(clamp((t - tw) / 1.2) * 3)
        stack(cv, 1250, 800, n * 4 if t < T(b, "输了只亏") else 1, a1, 70)
        rich(cv, [("赢 → 押注翻倍" if t < T(b, "输了只亏") else "输 → 只亏一注", WIN if t < T(b, "输了只亏") else LOSE, 40, 'song')], 1250, 400, 'm', a1)
        tag(cv, "最稳的一个", 1250, 920, up(t, T(b, "最稳"), 0.3) * a1, GOLD_L, 40)
    a2 = up(t, tp - 0.2, 0.4)
    if a2 > 0:
        for k in range(3):
            ak = up(t, tp + 0.4 + 0.35 * k, 0.25)
            wheel(cv, 560 + k * 400, 520, 150, a2, rot=k * 0.6, lit=37, hi=None, nums=False)
            tag(cv, f"赢 ×{k + 1}", 560 + k * 400, 760, ak * a2, WIN, 40)
        tp2 = T(b, "概率")
        ap = up(t, tp2, 0.4) * a2
        rect(cv, 460, 840, 1460, 880, fill=(36, 34, 32), a=ap, r=20)
        rect(cv, 460, 840, 460 + 1000 * 0.115 * up(t, tp2, 0.8), 880, fill=WIN, a=ap, r=20)
        rich(cv, [("11.5%", WIN, 56, 'geo', 0.8)], 1500, 878, 'l', ap)

NAMES = [("Mart", "倍投"), ("Fib", "斐波那契"), ("Dal", "达朗贝尔"), ("Par", "反马丁格尔"), ("Flat", "老实人·平注")]
RATE = {"Mart": 88.9, "Fib": 87.3, "Dal": 86.3, "Par": 75.9, "Flat": 58.2}
PNL = {"Mart": -22.0, "Fib": -40.2, "Dal": -43.9, "Par": -158.9, "Flat": -360.2}
WAG = {"Mart": 824, "Fib": 1470, "Dal": 1639, "Par": 5885, "Flat": 13325}

def s08(cv, t):
    """B08 同台：五人上桌 → 赛跑 → 成功率 → 账本全负 → 九次甜头 vs 一次窟窿"""
    b = "B08"
    tr, tk, tz, t9 = T(b, "成功率"), T(b, "翻开账本"), T(b, "倍投怎么亏"), T(b, "十次里")
    a0 = gone(t, tr - 0.2, 0.4)
    if a0 > 0:
        photo(cv, "roulette_casino_table.jpg", 0, 0, W, H, a0, zoom=1.06, border=False, darken=0.7)
        for k, (key, nm) in enumerate(NAMES):
            ak = up(t, B0(b) + 0.25 * k + (1.2 if k == 4 else 0), 0.35) * a0
            x = 250 + k * 355
            panel(cv, x - 150, 180, x + 150, 290, ak)
            rich(cv, [(nm, GOLD_L if k < 4 else CREAM, 34, 'song', 0.5)], x, 248, 'm', ak)
        tag(cv, "本金 1000 · 赚到 100 就走 · 各赌 40 万场", CX, 380, up(t, T(b, "每人带"), 0.4) * a0, GOLD_L, 40)
        # 赛跑：五个小面板里画本金轨迹
        ar = up(t, T(b, "每人带") + 0.3, 0.4) * a0
        if ar > 0:
            prog = clamp((t - T(b, "每人带") - 0.3) / 3.5)
            for k, (key, nm) in enumerate(NAMES):
                x0, x1, yt, yb = 110 + k * 355, 390 + k * 355, 470, 860
                panel(cv, x0 - 10, yt - 20, x1 + 10, yb + 20, ar, fill=(8, 8, 10))
                yv = lambda v: yb - v / 1100 * (yb - yt)
                dashed(cv, x0, x1, yv(1100), WIN, ar * 0.8, 8, 6, 1.5)
                for pth in SIM[key]:
                    pts = pth["pts"]; n = len(pts)
                    m = max(2, int(n * prog))
                    q = [(lerp(x0, x1, i / (n - 1)), yv(pts[i])) for i in range(m)]
                    done = m >= n
                    c = (WIN if pth["ok"] else LOSE) if done else GOLD
                    line(cv, q, c, 1.5, ar * (0.55 if done else 0.4))
            tag(cv, "示意 · 每格 30 条模拟轨迹", CX, 930, ar, CREAM_D, 22, gl=0)
    a1 = up(t, tr - 0.3, 0.4) * gone(t, tz - 0.1, 0.4)
    if a1 > 0:
        flip = up(t, tk, 0.8)
        y0 = 250
        rich(cv, [("成功率" if flip < 0.5 else "平均盈亏（元）", CREAM_D, 36, 'song')], 230, 200, 'l', a1)
        zx = lerp(480, 1240, flip)
        line(cv, [(zx, y0 - 30), (zx, y0 + 5 * 120 - 30)], DIM, 2, a1 * flip)
        for k, (key, nm) in enumerate(NAMES):
            ak = up(t, tr + 0.3 + 0.25 * (k if k < 4 else 6), 0.35) * a1
            y = y0 + k * 120
            rich(cv, [(nm, CREAM, 36, 'song')], 440, y + 12, 'r', ak)
            if flip < 0.5:
                L = RATE[key] / 100 * 1150 * (1 - flip * 2)
                rect(cv, 480, y - 30, 480 + L, y + 30, fill=(WIN if k == 0 else sc(WIN, 0.6)), a=ak, r=4)
                rich(cv, [(f"{RATE[key]}%", CREAM, 38, 'geo')], 500 + L, y + 14, 'l', ak)
            else:
                L = -PNL[key] / 360.2 * 700 * (flip - 0.5) * 2
                rect(cv, zx - L, y - 30, zx, y + 30, fill=LOSE, a=ak, r=4)
                rich(cv, [(f"{PNL[key]:.0f}", LOSE, 38, 'geo')], zx + 20, y + 14, 'l', ak)
        if t < tk:
            tag(cv, "第一！", 1760, y0 + 12, up(t, T(b, "第一"), 0.3) * a1, GOLD_L, 44)
            tag(cv, "垫底", 1400, y0 + 4 * 120 + 12, up(t, T(b, "垫底"), 0.3) * a1, CREAM, 36)
        tag(cv, "全是负数", 1560, 880, up(t, T(b, "全是负数"), 0.3) * a1, LOSE, 52)
        disclaimer(cv, "示意 · 模拟 40 万场 / 每种策略", a1)
    a2 = up(t, tz - 0.2, 0.4)
    if a2 > 0:
        tag(cv, "倍投怎么亏的？", CX, 200, a2, GOLD_L, 50)
        tb = T(b, "输的那一次")
        smash = up(t, T(b, "全没了") - 0.3, 0.25)
        for k in range(10):
            ak = up(t, t9 + 0.15 * k, 0.25) * a2
            x = 330 + k * 140; y = 420
            if k < 9:
                cell(cv, x, y, 116, sc(WIN, 0.85), ak, "+100", (250, 250, 245), fs=0.3)
            else:
                ak = up(t, tb, 0.3) * a2
                cell(cv, x, y - lerp(200, 0, smash), 116, LOSE, ak, "−1000", (250, 250, 245), fs=0.27)
        # 九百 vs 一千
        a9 = up(t, T(b, "攒了九百"), 0.3) * a2
        h9 = 900 * 0.32 * (1 - 0.85 * smash)
        rect(cv, 640, 900 - h9, 860, 900, fill=WIN, a=a9, r=4)
        rich(cv, [("+900", WIN, 50, 'geo')], 750, 900 - h9 - 16, 'm', a9)
        a10 = up(t, tb, 0.3) * a2
        rect(cv, 1060, 900 - 320, 1280, 900, fill=LOSE, a=a10, r=4)
        rich(cv, [("−1000", LOSE, 50, 'geo')], 1170, 900 - 336, 'm', a10)
        tag(cv, "九次的甜头，填不上一次的窟窿", CX, 980 - 60, up(t, T(b, "九次的甜头"), 0.3) * a2 * 0, GOLD_L, 44)
        if t > T(b, "九次的甜头"):
            tag(cv, "填不上", 1560, 760, up(t, T(b, "填不上"), 0.3) * a2, GOLD_L, 52)

def s09(cv, t):
    """B09 散点：亏损 = 总下注 ÷ 37"""
    b = "B09"
    tw = T(b, "为什么")
    a1 = gone(t, tw - 0.1, 0.4) * up(t, B0(b) - 0.1, 0.4)
    if a1 > 0:
        x0, x1, y0, y1 = 300, 1650, 860, 220
        line(cv, [(x0, y0), (x1, y0)], DIM, 2, a1); line(cv, [(x0, y0), (x0, y1)], DIM, 2, a1)
        rich(cv, [("押出去的总钱数", CREAM_D, 30, 'song')], x1, y0 + 56, 'r', a1)
        rich(cv, [("亏掉的钱", CREAM_D, 30, 'song')], x0 - 20, y1 - 20, 'l', a1)
        X = lambda w: lerp(x0, x1, w / 14000); Y = lambda l: lerp(y0, y1, l / 380)
        tl = T(b, "除以")
        al = up(t, tl - 0.2, 0.8) * a1
        if al > 0:
            polygon(cv, [(X(0), Y(0)), (X(14000 * al), Y(14000 * al / 37)), (X(14000 * al), Y(0))], fill=(70, 56, 30), a=a1 * 0.8)
            line(cv, [(X(0), Y(0)), (X(14000 * al), Y(14000 * al / 37))], GOLD_L, 4, a1, glow=1.2)
            tag(cv, "÷ 37", X(10500), Y(10500 / 37) - 70, up(t, tl + 0.3, 0.3) * a1, GOLD_L, 56, font='geo')
        for k, (key, nm) in enumerate(NAMES):
            ak = up(t, T(b, "每个人") + 0.3 * k, 0.3) * a1
            x, y = X(WAG[key]), Y(-PNL[key])
            line(cv, [(x, y), (x, Y(0))], LOSE, 1.5, ak * 0.6)
            ellipse(cv, x, y, 16 + 4 * math.sin(t * 4 + k), fill=LOSE, outline=(250, 240, 230), w=2, a=ak)
            gdot(cv, x, y, 40, LOSE, ak * 0.7)
            if k >= 3: rich(cv, [(f"押 {WAG[key]:,} → 亏 {-PNL[key]:.0f}", CREAM_D, 24, 'song')], x + 30, y + 44, 'l' if k == 3 else 'r', ak)
            dx, dy, an = [(-24, 10, 'r'), (24, 44, 'l'), (0, -34, 'm'), (24, -20, 'l'), (-24, -24, 'r')][k]
            rich(cv, [(nm, CREAM, 26, 'song')], x + dx, y + dy, an, ak)
        tag(cv, "示意 · 模拟结果", 1500, 940, a1, CREAM_D, 22, gl=0)
    a2 = up(t, tw - 0.2, 0.3)
    if a2 > 0:
        big(cv, "37", CX, 640, 360 * lerp(1.3, 1, a2), GOLD_L, a2)
        big(cv, "?", CX + 300, 460, 160, CREAM, up(t, tw + 0.4, 0.3), font='geo')

def s10(cv, t):
    """B10 37 格 → 18:19 → 过路费 2.7 → 汇成 ÷37 → 一定会收"""
    b = "B10"
    tz, ts, tf, tsum, tg = T(b, "再加一个"), T(b, "押红"), T(b, "所以每押"), T(b, "一次次"), T(b, "下注法只能")
    a1 = gone(t, tf - 0.1, 0.4)
    if a1 > 0:
        lit = clamp((t - B0(b) - 0.4) / 2.2) * 37
        if t < ts:
            photo(cv, "roulette_wheel_wiesbaden.jpg", 1120, 200, 1820, 860, a1 * 0.9, zoom=1.15, caption="真实轮盘：绿色的 0")
        wx = 600 if t < ts else CX
        split = up(t, ts + 0.3, 0.8)
        gz = up(t, tz, 0.4)
        wheel(cv, wx, 520, 330, a1 * (1 - split), rot=0.0, lit=lit, hi=(lambda n: 1.0 if n == 0 else 0) if gz > 0 else None)
        if split > 0:
            reds = sorted(REDS); blacks = sorted(n for n in range(1, 37) if n not in REDS)
            for i, n in enumerate(reds):
                cell(cv, 260 + (i % 6) * 96, 380 + (i // 6) * 96, 84, R_RED, a1 * up(t, ts + 0.3 + 0.03 * i, 0.3), str(n), (250, 240, 230), fs=0.4)
            for i, n in enumerate(blacks + [0]):
                cell(cv, 1180 + (i % 6) * 96, 380 + (i // 6) * 96, 84, R_GRN if n == 0 else (60, 56, 56), a1 * up(t, ts + 0.3 + 0.03 * i, 0.3), str(n), (250, 240, 230), fs=0.4)
            big(cv, "18", 500, 300, 90, (240, 120, 110), a1 * split)
            big(cv, "19", 1420, 300, 90, CREAM, a1 * split)
            big(cv, ":", CX, 300, 90, CREAM_D, a1 * split)
        if gz > 0 and split <= 0:
            x, y = pocket_xy(wx, 520, 330, 0)
            ellipse(cv, x, y, 44, outline=GOLD_L, w=4, a=gz * a1)
            gdot(cv, x, y, 70, R_GRN, gz * a1)
            tag(cv, "0", x, y - 70, gz * a1, (120, 230, 150), 44, font='geo')
        rich(cv, [("37 格", GOLD_L, 60, 'song', 0.8)], 600, 120 + 0 * a1, 'm', a1 * up(t, B0(b), 0.4) * (1 - split))
        if split > 0:
            rich(cv, [("押红：18 格赢", (240, 120, 110), 44, 'song', 0.6)], 500, 930, 'm', a1 * split)
            rich(cv, [("18 黑 + 1 个 0：19 格输", CREAM, 44, 'song')], 1420, 930, 'm', a1 * split)
            tag(cv, "0 归赌场", 1660, 200, up(t, T(b, "那个零归"), 0.3) * a1, (120, 230, 150), 44)
    a2 = up(t, tf + 0.25, 0.4) * gone(t, tg - 0.1, 0.4)
    if a2 > 0:
        tc = T(b, "押一百")
        u = clamp((t - tf) / 4.0)
        # 收费闸
        rect(cv, 900, 300, 960, 760, fill=(40, 36, 30), outline=GOLD, w=2, a=a2)
        rich(cv, [("赌场", GOLD_L, 34, 'song')], 930, 280, 'm', a2)
        x = lerp(400, 1400, u)
        cut = x > 930
        chip(cv, x, 530, 110, a2, "100" if not cut else "97.3", size=58 if not cut else 44)
        if cut:
            fy_ = lerp(420, 230, clamp((x - 930) / 300))
            ellipse(cv, 930, fy_, 30, fill=GOLD_L, a=a2)
            rich(cv, [("2.7", (20, 16, 10), 24, 'geo')], 930, fy_ + 8, 'm', a2)
        rich(cv, [("每押一次，平均被抽走", CREAM_D, 36, 'song')], CX, 860, 'm', a2)
        rich(cv, [("1/37 ≈ 2.7%", GOLD_L, 60, 'geo', 0.9)], CX, 940, 'm', a2 * 0.0)
        tag(cv, "过路费 2.7%", 1500, 260, up(t, T(b, "过路费") - 0.3, 0.3) * a2, GOLD_L, 52)
        tag(cv, "不管押多少：1/37", 470, 260, up(t, T(b, "不管押多少"), 0.3) * a2, GOLD_L, 44)
        # 一次次加起来：沙粒落进漏斗
        asum = up(t, tsum, 0.3)
        if asum > 0:
            for k in range(60):
                ph = ((t - tsum) * 0.9 + k / 60) % 1
                gx = 1500 + math.sin(k * 7.1) * 120 * (1 - ph)
                ellipse(cv, gx, 420 + ph * 300, 6, fill=GOLD_L, a=a2 * asum * (1 - ph * 0.5))
            polygon(cv, [(1340, 640), (1660, 640), (1530, 760), (1470, 760)], outline=GOLD, a=a2 * asum)
            rich(cv, [("总钱数 ", GOLD_L, 44, 'song', 0.7), ("÷ 37", GOLD_L, 48, 'geo', 0.7)], 1500, 830, 'm', asum * a2)
    a3 = up(t, tg - 0.2, 0.5)
    if a3 > 0:
        full(cv, "monte_carlo_casino_dusk.jpg", t, tg, a3, 1.0, 1.08, 6, darken=0.35)
        rich(cv, [("什么时候收 · 一次收多少", CREAM, 48, 'song', 0.4)], CX, 330, 'm', a3 * up(t, T(b, "什么时候收"), 0.3))
        seal(cv, "一定会收", CX, 560, 96, t, T(b, "一定会收"))
        credit(cv, "蒙特卡洛赌场夜景（CC BY-SA 3.0）", a3)

def silhouette(cv, x, y, a, beard=0.0, glasses=0.0):
    """剪影人像（示意）"""
    if a <= 0: return
    c = (40, 38, 36)
    ellipse(cv, x, y - 150, 92, fill=c, outline=sc(GOLD, 0.6), w=2, a=a)
    polygon(cv, [(x - 190, y + 200), (x - 150, y - 20), (x + 150, y - 20), (x + 190, y + 200)], fill=c, outline=sc(GOLD, 0.6), a=a)
    if glasses > 0:
        k = lerp(1.6, 1, glasses)
        for s in (-1, 1):
            ellipse(cv, x + s * 38 * k, y - 160, 30 * k, fill=(8, 8, 8), outline=GOLD_L, w=3, a=a * glasses)
        line(cv, [(x - 10, y - 160), (x + 10, y - 160)], GOLD_L, 3, a * glasses)
    if beard > 0:
        k = lerp(1.6, 1, beard)
        polygon(cv, [(x - 70 * k, y - 120), (x + 70 * k, y - 120), (x + 50 * k, y - 40), (x, y - 10), (x - 50 * k, y - 40)], fill=(110, 70, 40), a=a * beard)

def s11(cv, t):
    """B11 唯一的例外：索普"""
    b = "B11"
    ty, tbk, tc, tm, ts = T(b, "有。"), T(b, "一九六二年"), T(b, "他不改押法"), T(b, "一个周末"), T(b, "赌场赶紧")
    tbk = T(b, "数学教授") - 0.3
    a0 = up(t, B0(b), 0.4) * gone(t, tbk, 0.4)
    if a0 > 0:
        full(cv, "las_vegas_strip_night.jpg", t, B0(b), a0, 1.0, 1.12, 4, darken=0.7)
        for k in range(30):
            ang = -math.pi / 2 + (k - 15) * 0.012
            line(cv, [(CX, -40), (CX + math.cos(ang) * 1200, -40 + math.sin(ang) * 1200)], GOLD_L, 6, a0 * 0.05)
        gdot(cv, CX, 560, 300, GOLD_L, a0 * 0.12 * up(t, ty, 0.4))
        big(cv, "唯一的例外", CX, 600, 110, GOLD_L, up(t, ty, 0.3) * a0, font='song')
    a1 = up(t, tbk - 0.2, 0.4) * gone(t, tc, 0.4)
    if a1 > 0:
        # 书本剪影（不用真封面）
        rect(cv, 300, 220, 760, 860, fill=(30, 26, 22), outline=GOLD, w=3, a=a1, r=8)
        rect(cv, 300, 220, 340, 860, fill=(50, 42, 30), a=a1)
        rich(cv, [("BEAT", GOLD_L, 70, 'geo', 0.6)], 550, 400, 'm', a1)
        rich(cv, [("THE", GOLD_L, 44, 'geo', 0.6)], 550, 470, 'm', a1)
        rich(cv, [("DEALER", GOLD_L, 70, 'geo', 0.6)], 550, 560, 'm', a1)
        rich(cv, [("1962", CREAM_D, 40, 'geo')], 550, 760, 'm', a1)
        rich(cv, [("示意，非原书封面", DIM, 20, 'song')], 530, 900, 'm', a1)
        tag(cv, "索普《击败庄家》", 1300, 300, a1, GOLD_L, 52)
        photo(cv, "ibm_704_nasa_1957.jpg", 960, 420, 1640, 840, up(t, T(b, "数学教授"), 0.4) * a1, caption="他用 IBM 704 计算机算 21 点（NASA 照片）")
    a2 = up(t, tc - 0.2, 0.4) * gone(t, tm - 0.1, 0.4)
    if a2 > 0:
        photo(cv, "blackjack_hand.jpg", 120, 200, 820, 760, a2, zoom=1.05, caption="二十一点")
        tag(cv, "不改押法，改胜率", 1300, 240, a2, GOLD_L, 52)
        td = T(b, "用掉的牌")
        for k in range(8):
            u = up(t, td + 0.1 * k, 0.4)
            x, y = lerp(1000, 1500 + k * 18, u), lerp(500, 420, u)
            rect(cv, x - 40, y - 56, x + 40, y + 56, fill=(236, 230, 214), outline=sc(GOLD, 0.6), w=1, a=a2 * u, r=6)
        rich(cv, [("用掉的牌", CREAM_D, 30, 'song')], 1560, 520, 'm', a2 * up(t, td, 0.4))
        tg = T(b, "好坏算得")
        ag = up(t, tg - 0.3, 0.3) * a2
        if ag > 0:
            cx_, cy_ = 1300, 820
            for k in range(41):
                ang = math.pi + k * math.pi / 40
                c = lerpc(LOSE, WIN, k / 40)
                line(cv, [(cx_ + math.cos(ang) * 150, cy_ + math.sin(ang) * 150), (cx_ + math.cos(ang) * 170, cy_ + math.sin(ang) * 170)], c, 6, ag)
            nd = math.pi + lerp(0.3, 0.8, up(t, tg, 0.8)) * math.pi + math.sin(t * 6) * 0.03
            line(cv, [(cx_, cy_), (cx_ + math.cos(nd) * 140, cy_ + math.sin(nd) * 140)], GOLD_L, 5, ag, glow=0.8)
            rich(cv, [("剩下的牌：坏", LOSE, 26, 'song')], cx_ - 260, cy_ + 20, 'm', ag)
            rich(cv, [("好", WIN, 26, 'song')], cx_ + 200, cy_ + 20, 'm', ag)
    a3 = up(t, tm - 0.2, 0.4) * gone(t, ts - 0.1, 0.4)
    if a3 > 0:
        u = up(t, T(b, "赢了一万一"), 0.9)
        v = int(lerp(10000, 21000, u))
        full(cv, "blackjack_table.jpg", t, tm, a3, 1.0, 1.1, 4, darken=0.72)
        rich(cv, [("本钱 ", CREAM_D, 40, 'song'), ("$10,000", CREAM_D, 40, 'geo')], CX, 340, 'm', a3)
        big(cv, f"${v:,}", CX, 560, 150, GOLD_L, a3)
        rich(cv, [("一个周末 · 里诺和太浩湖", CREAM_D, 34, 'song')], CX, 680, 'm', a3)
    a4 = up(t, ts - 0.2, 0.4)
    if a4 > 0:
        photo(cv, "blackjack_card_shoe.jpg", 140, 220, 900, 780, a4 * gone(t, T(b, "他只好"), 0.4), zoom=1.05, caption="多副牌发牌盒")
        tag(cv, "几副牌一起发 · 勤洗牌", 520, 880, up(t, T(b, "几副牌"), 0.3) * a4 * gone(t, T(b, "他只好"), 0.4), GOLD_L, 40)
        tb = T(b, "假胡子")
        silhouette(cv, 1340, 580, a4, beard=up(t, tb, 0.25), glasses=up(t, tb - 0.5, 0.25))
        rich(cv, [("示意", DIM, 22, 'song')], 1340, 860, 'm', a4)
        tag(cv, "戴着假胡子进门", 1340, 960 - 60, up(t, tb + 0.3, 0.3) * a4 * 0, GOLD_L, 40)

def phone(cv, x, y, w, h, a):
    rect(cv, x - w / 2, y - h / 2, x + w / 2, y + h / 2, fill=(16, 16, 20), outline=sc(GOLD, 0.8), w=4, a=a, r=40)
    rect(cv, x - w / 2 + 18, y - h / 2 + 60, x + w / 2 - 18, y + h / 2 - 50, fill=(30, 10, 14), a=a, r=10)
    rect(cv, x - 50, y - h / 2 + 24, x + 50, y - h / 2 + 34, fill=(50, 50, 56), a=a, r=5)

def s12(cv, t):
    """B12 网上：胜率被改的是你"""
    b = "B12"
    tk, tq, ty = T(b, "二零二三年"), T(b, "后台操纵"), T(b, "你在研究")
    a0 = up(t, B0(b), 0.4)
    shrink = up(t, B0(b) + 1.0, 1.0)
    if shrink < 1:
        full(cv, "slot_machines_venetian.jpg", t, B0(b), a0 * (1 - shrink), 1.0, 1.1, 3, darken=0.35)
    px, py = (680, 560)
    phone(cv, px, py, 400, 760, a0 * shrink)
    if shrink > 0:
        rich(cv, [("稳赢计划", GOLD_L, 44, 'song', 0.8)], px, py - 230, 'm', a0 * shrink)
        rich(cv, [("倍投 · 包赚", (240, 130, 120), 32, 'song')], px, py - 170, 'm', a0 * shrink)
        for k in range(3):
            chip(cv, px - 100 + k * 100, py - 30, 40, a0 * shrink, ["10", "20", "40"][k], size=26)
        rect(cv, px - 130, py + 100, px + 130, py + 170, fill=LOSE, a=a0 * shrink, r=30)
        rich(cv, [("立即下注", (250, 240, 230), 34, 'song')], px, py + 148, 'm', a0 * shrink)
        rich(cv, [("示意界面", DIM, 22, 'song')], px, py + 420, 'm', a0 * shrink)
    tag(cv, "改胜率的，是庄家", 1380, 230, up(t, T(b, "只不过"), 0.3) * gone(t, tk, 0.4), GOLD_L, 50)
    # 后台滑杆
    as_ = up(t, T(b, "胜率也能改"), 0.4) * gone(t, tk, 0.4)
    if as_ > 0:
        rich(cv, [("后台", CREAM_D, 34, 'song')], 1380, 400, 'm', as_)
        rect(cv, 1180, 470, 1580, 490, fill=(40, 38, 36), a=as_, r=10)
        kx = lerp(1450, 1200, up(t, T(b, "改的人"), 0.8))
        ellipse(cv, kx, 480, 26, fill=GOLD_L, a=as_)
        rich(cv, [("杀", LOSE, 32, 'song'), ("                     放", WIN, 32, 'song')], 1200, 540, 'l', as_)
    aq = up(t, tk - 0.2, 0.4) * gone(t, ty - 0.1, 0.4)
    if aq > 0:
        panel(cv, 1000, 300, 1820, 720, aq, fill=(12, 12, 14))
        rich(cv, [("“", GOLD, 120, 'song')], 1050, 420, 'l', aq)
        rich(cv, [("长期赌博的赌客", CREAM, 48, 'song')], 1120, 450, 'l', aq)
        rich(cv, [("总胜率仅为 ", CREAM, 48, 'song'), ("5%", LOSE, 96 * lerp(1.3, 1, up(t, T(b, "百分之五"), 0.3)), 'geo', 1.0)], 1120, 560, 'l', aq)
        rich(cv, [("—— 新华社 2023-05-17 · 黑龙江鸡西网赌案", CREAM_D, 26, 'song')], 1120, 660, 'l', aq)
    am = up(t, ty - 0.2, 0.4)
    if am > 0:
        mx, my = px + lerp(300, 60, am), py - 40
        ellipse(cv, mx, my, 110, outline=GOLD_L, w=10, a=am)
        line(cv, [(mx + 78, my + 78), (mx + 190, my + 190)], GOLD_L, 22, am, glow=0.6)
        tag(cv, "人家在研究你", 1400, 560, up(t, T(b, "人家在"), 0.3), GOLD_L, 56)

def s13(cv, t):
    """B13 不下注 → 庄家按计算器 → 回问"""
    b = "B13"
    tn, tc, tq = T(b, "不下注"), T(b, "毕竟"), T(b, "你身边")
    a1 = up(t, B0(b), 0.4) * gone(t, tc - 0.1, 0.4)
    if a1 > 0:
        rect(cv, 0, 620, W, H, fill=(18, 60, 40), a=a1 * 0.6)
        u = up(t, tn - 0.2, 0.8)
        chip(cv, lerp(CX, 420, u), 700, 90, a1, "10")
        big(cv, "只赢不输的下注法？", CX, 300, 76, CREAM, a1, font='song', gl=0.3)
        big(cv, "不下注", CX, 470, 130 * lerp(1.3, 1, up(t, tn, 0.3)), GOLD_L, up(t, tn, 0.3) * a1, font='song')
    a2 = up(t, tc - 0.2, 0.5) * gone(t, tq - 0.1, 0.4)
    if a2 > 0:
        full(cv, "monte_carlo_casino_photochrom_1890s.jpg", t, tc, a2, 1.12, 1.0, 6, darken=0.45)
        x0, y0 = 1180, 250
        rect(cv, x0, y0, x0 + 440, y0 + 600, fill=(24, 22, 20), outline=GOLD, w=3, a=a2, r=24)
        rect(cv, x0 + 30, y0 + 30, x0 + 410, y0 + 150, fill=(60, 80, 60), a=a2, r=8)
        rich(cv, [("÷37", (220, 250, 210), 72, 'geo', 0.6)], x0 + 390, y0 + 120, 'r', a2)
        keys = "789÷456×123−0.=+"
        pk = int((t - tc) * 4) % 16
        for k, ch in enumerate(keys):
            kx, ky = x0 + 70 + (k % 4) * 100, y0 + 230 + (k // 4) * 95
            rect(cv, kx - 38, ky - 36, kx + 38, ky + 36, fill=(GOLD if k == pk else (50, 46, 40)), a=a2, r=10)
            rich(cv, [(ch, CREAM, 36, 'geo')], kx, ky + 13, 'm', a2)
        tag(cv, "庄家只是在按计算器", 560, 300, up(t, T(b, "其实庄家"), 0.3) * a2, GOLD_L, 50)
    a3 = up(t, tq - 0.2, 0.4)
    if a3 > 0:
        full(cv, "munch_roulette_monte_carlo.jpg", t, tq, a3, 1.0, 1.1, 4, darken=0.65)
        panel(cv, 380, 380, 1540, 620, a3)
        spaced(cv, "你身边，有人信过倍投吗？", CX, 530, GOLD_L, 72, 'song', 4, a3, gl=0.9)
        tag(cv, "评论区见", CX, 760, up(t, T(b, "评论区"), 0.3), CREAM, 44)

CREDITS = ["图片：美国国会图书馆、大都会艺术博物馆、荷兰国立博物馆、NASA、Wikimedia Commons 各作者（CC / 公有领域，详见简介）",
           "资料：Wizard of Odds · 卡萨诺瓦《我的一生》 · Thorp《Beat the Dealer》(1962) · 新华社 2023-05-17",
           "模拟数据为本片自制示意 · 赌博违法，远离网赌"]

def s_tail(cv, t):
    t0 = TOTAL + 0.1
    a = up(t, t0, 0.6)
    wheel(cv, CX, 560, 420, 0.25 * a, rot=t * 0.3, nums=False)
    spaced(cv, "Vibe知识大赏", CX, 300, GOLD_L, 56, 'song', 8, a, gl=0.9)
    spaced(cv, "稳赢下注法", CX, 500, GOLD_L, 130, 'song', 20, up(t, t0 + 0.3, 0.6), gl=0.9)
    spaced(cv, "都输给了同一个数字：37", CX, 620, CREAM, 44, 'song', 8, up(t, t0 + 0.6, 0.6))
    for i, s in enumerate(CREDITS):
        rich(cv, [(s, DIM, 20, 'song')], CX, 840 + i * 34, 'm', up(t, t0 + 0.9, 0.6))

# ---------- 时间轴 ----------
def _start(bid): return 0.0 if bid == "B01" else BT[bid]["t0"] - 0.2
_FN = {"B01": s01, "B02": s02, "B03": s03, "B04": s04, "B05": s05, "B06": s06, "B07": s07, "B08": s08,
       "B09": s09, "B10": s10, "B11": s11, "B12": s12, "B13": s13}
_starts = [(_start(i), _FN[i]) for i in IDS] + [(TOTAL + 0.05, s_tail)]
SCENES = [(s0, _starts[k + 1][0] if k + 1 < len(_starts) else DUR + 1, fn) for k, (s0, fn) in enumerate(_starts)]
CUTS = [s0 for s0, _, _ in SCENES[1:]]

# ---------- 动态底层：渐变底 + 漂移光斑 + 金粉 + 慢转轮盘纹 ----------
TINT = {"B03": (150, 40, 30), "B08": (30, 110, 70), "B09": (30, 110, 70), "B10": (30, 110, 70), "B12": (150, 40, 30), "B13": (30, 110, 70)}
WARM = (150, 110, 50)
_BGC = {}
def _bg_img(tint):
    if tint not in _BGC:
        w, h = W // 4, H // 4
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        r = np.sqrt(((xx - w * 0.5) / (w * 0.62)) ** 2 + ((yy - h * 0.46) / (h * 0.62)) ** 2)
        k = np.clip(1 - r, 0, 1) ** 1.8 * 0.16
        base = np.array(BG, np.float32)
        arr = base + (np.array(tint, np.float32) - base) * k[..., None]
        _BGC[tint] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).resize((W * SS, H * SS), Image.BICUBIC)
    return _BGC[tint]

def _beat_at(t):
    cur = IDS[0]
    for i in IDS:
        if t >= _start(i): cur = i
    return cur

_PR = np.random.default_rng(9)
PART = [(_PR.uniform(0, W), _PR.uniform(0, H), _PR.uniform(-6, 6), _PR.uniform(-22, -6), _PR.uniform(1.2, 3.2), _PR.uniform(0, 6.28), _PR.uniform(0.6, 1.8)) for _ in range(70)]

def underlay(cv, t):
    bid = _beat_at(t)
    tint = TINT.get(bid, WARM)
    cv.im.paste(_bg_img(tint), (0, 0)); cv.d = ImageDraw.Draw(cv.im)
    # 漂移光斑（画在辉光层，多圈叠出柔和衰减）
    for j, (ox, oy, sp) in enumerate(((0.3, 0.35, 0.05), (0.72, 0.62, 0.037))):
        x = W * (ox + 0.12 * math.sin(t * sp * 2 * math.pi + j * 2))
        y = H * (oy + 0.10 * math.cos(t * sp * 1.6 * math.pi + j))
        for k in range(7):
            gdot(cv, x, y, 520 - k * 64, sc(tint, 0.9), 0.035)
    # 慢转的轮盘纹（右下角，只露一部分）
    cx_, cy_, R = W * 0.9, H * 1.02, 560
    rot = t * 0.06
    ellipse(cv, cx_, cy_, R, outline=sc(GOLD, 0.16), w=2)
    ellipse(cv, cx_, cy_, R * 0.78, outline=sc(GOLD, 0.12), w=1.5)
    for i in range(37):
        ang = rot + i * 2 * math.pi / 37
        line(cv, [(cx_ + math.cos(ang) * R * 0.78, cy_ + math.sin(ang) * R * 0.78), (cx_ + math.cos(ang) * R, cy_ + math.sin(ang) * R)], sc(GOLD, 0.13), 1.5)
    # 金粉
    for x0, y0, vx, vy, r, ph, f in PART:
        x = (x0 + vx * t) % W; y = (y0 + vy * t) % H
        a = 0.25 + 0.35 * (0.5 + 0.5 * math.sin(t * f + ph))
        ellipse(cv, x, y, r, fill=GOLD_L, a=a * 0.8)
        gdot(cv, x, y, r * 5, GOLD_L, a * 0.25)

def post_scene(cv, t):
    """整体镜头慢推：每个场景内放大 1→1.035，中心轻微漂移"""
    for s0, s1, _ in SCENES:
        if s0 <= t < s1: break
    u = clamp((t - s0) / max(1.0, min(s1, TOTAL) - s0))
    k = 1 + 0.035 * ease(u)
    if k <= 1.0005: return
    fx = 0.5 + 0.012 * math.sin(t * 0.21); fy = 0.5 + 0.01 * math.cos(t * 0.17)
    for attr in ("im", "g"):
        im = getattr(cv, attr); w, h = im.size
        cw, ch = w / k, h / k
        l = clamp(fx * w - cw / 2, 0, w - cw); tp = clamp(fy * h - ch / 2, 0, h - ch)
        setattr(cv, attr, im.transform((w, h), Image.EXTENT, (l, tp, l + cw, tp + ch), Image.BILINEAR))
    cv.d = ImageDraw.Draw(cv.im); cv.gd = ImageDraw.Draw(cv.g)

def master(t):
    m = ease(t / 0.3) * (1 - ease((t - (DUR - 0.8)) / 0.8))
    for c in CUTS:
        d = abs(t - c)
        if d < 0.18: m *= lerp(0.2, 1.0, ease(d / 0.18))
    return m

def alarm(t):
    tl = T("B01", "亏了")
    return 0.5 * clamp((t - tl) / 0.3) * clamp((T("B01", "今天就把") - t) / 0.3)

def _lab(i0, i1, big_, sub, en=None, cn=None):
    return (_start(i0) + 0.3, (_start(i1) if i1 else TOTAL) - 0.1, [(big_, GOLD, 40, 'song')], sub, en, cn)
LABELS = [
    _lab("B02", "B04", "策略一", "倍投", "Casanova, Histoire de ma vie", "卡萨诺瓦《我的一生》"),
    _lab("B04", "B05", "策略二", "斐波那契", "Liber Abaci, 1202", "《计算之书》"),
    _lab("B05", "B07", "策略三", "达朗贝尔", "Wizard of Odds", "达朗贝尔系统"),
    _lab("B07", "B08", "策略四", "反马丁格尔", "Paroli", "反马丁格尔"),
    _lab("B08", "B10", "同台", "模拟赌局", "Simulation", "本片模拟"),
    _lab("B10", "B11", "揭底", "三十七", "European roulette", "欧洲单零轮盘"),
    _lab("B11", "B12", "例外", "索普", "Thorp, Beat the Dealer, 1962", "《击败庄家》"),
    _lab("B12", "B13", "网上", "被改的胜率", "Xinhua, 2023-05-17", "新华社"),
    _lab("B13", None, "尾声", "不下注"),
]

# ---------- 字幕 ----------
KEY = ["输了就加倍", "亏了", "倍投", "钻石", "一万零二百四", "千分之一点三", "二十六把黑", "我没有记忆", "斐波那契", "一百四十三注",
       "达朗贝尔", "赚一注", "bug", "反马丁格尔", "百分之十二", "全是负数", "九次的甜头", "三十七", "绿色的零", "过路费", "一定会收",
       "索普", "改胜率", "假胡子", "百分之五", "研究你", "不下注", "按计算器"]
SUB_MAX = 20

def _subs():
    out = []
    for bid in IDS:
        txt, times = BT[bid]["text"], BT[bid]["chars"]
        parts = re.findall(r"[^，。：；？！、]+[，。：；？！、]?", txt)
        chunks, cur = [], ""
        for p in parts:
            if cur and len(cur) + len(p.rstrip("，。：；、")) <= SUB_MAX and not cur.endswith(("。", "？", "！", "：")):
                cur += p
            else:
                if cur: chunks.append(cur)
                cur = p
        if cur: chunks.append(cur)
        pos = 0
        for c in chunks:
            i = txt.find(c, pos); j = i + len(c) - 1; pos = j + 1
            show = c.rstrip("，。：；、").replace("！", "")
            show = show.replace("一九一三年", "1913 年").replace("一九六二年", "1962 年").replace("二零二三年", "2023 年")
            for kw in KEY:
                if kw in show and "【" not in show: show = show.replace(kw, f"【{kw}】")
            out.append([times[i], (times[j + 1] if j + 1 < len(times) else BT[bid]["t1"]) + 0.15, show])
    for k in range(len(out) - 1):
        nxt = out[k + 1][0]
        if nxt - out[k][1] < 0.6: out[k][1] = nxt - 0.03
        out[k][1] = min(out[k][1], nxt - 0.03)
    return [tuple(x) for x in out]
SUBS = _subs()

def draw_subs(cv, t, subs):
    for t0, t1, s in subs:
        a = window(t, t0, t1, 0.1, 0.1)
        if a > 0:
            segs = [(txt, c, 46, 'song', c == GOLD) for txt, c in parse(s)]
            w = sum(Fp('song', 46 * SS).getlength(x[0]) for x in segs) / SS
            rect(cv, CX - w / 2 - 40, 962, CX + w / 2 + 40, 1024, fill=(6, 7, 10), a=a * 0.6, r=30)
            rich(cv, segs, CX, 1008, 'm', a)

if __name__ == "__main__":
    vkit.main(__file__)

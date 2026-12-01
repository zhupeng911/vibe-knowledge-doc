"""混音：人声 + 代码音效 + 默认 BGM → build/audio.wav
BGM 跟着人声自动压：说话时比人声低 10 dB，停顿处抬起约 3 dB；音效走 sfx.Mixer。"""
import importlib.util, os, subprocess, wave
import numpy as np
import sfx

HERE = os.path.dirname(os.path.abspath(__file__))
SR = sfx.SR
spec = importlib.util.spec_from_file_location("v", os.path.join(HERE, "video.py"))
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
T, B0 = V.T, V.B0
N = int(V.DUR * SR)

def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
    out = np.zeros((N, 2)); out[:min(N, len(x))] = x[:N]
    return out

voice = load(os.path.join(HERE, "build/narration.wav"))
bgm = load(os.path.join(HERE, "assets/audio/bgm.wav"))

# ---- 音效 ----
m = sfx.Mixer(V.DUR)
# B01
m.boom(0.3, 0.35); m.shimmer(0.4, 0.05)
m.blip(T("B01", "只赢不输"), 880, 0.07)
for k in range(4): m.paper(T("B01", "四种") + 0.15 * k, 0.25)
m.grains(T("B01", "我让电脑") + 0.2, 2.4, 0.2)
m.shimmer(T("B01", "赢了快九成"), 0.05); m.blip(T("B01", "赢了快九成"), 880, 0.07)
m.boom(T("B01", "亏了"), 0.5); m.thud(T("B01", "亏了"), 0.45)
# B02
m.riser(B0("B02") - 0.4, B0("B02") + 0.3, 0.12)
for c in ("倍投", "斐波那契", "达朗贝尔", "反马丁格尔"): m.paper(T("B02", c) - 0.3, 0.28)
for k in range(4): m.tick(T("B02", "倍投") + 0.4 + 0.3 * k, 0.1)
m.blip(T("B02", "全回本"), 880, 0.07)
for k in range(6): m.blip(T("B02", "一、一") + 0.18 * k, 520 + 60 * k, 0.05)
for k in range(6): m.tick(T("B02", "达朗贝尔") + 0.4 + 0.22 * k, 0.06)
m.shimmer(T("B02", "赢了才加码"), 0.04); m.thud(T("B02", "输了只亏"), 0.3)
# B03
m.riser(B0("B03") - 0.5, B0("B03") + 0.4, 0.14)
for k in range(4): m.paper(B0("B03") + 0.15 * k, 0.22)
m.paper(T("B03", "老实人"), 0.25); m.thud(T("B03", "五个一起"), 0.35)
for c in ("每人带", "单注", "赚到一百", "输光"): m.blip(T("B03", c), 660, 0.07)
m.grains(T("B03", "各赌"), 1.6, 0.2); m.boom(T("B03", "四十万场"), 0.35)
# B04
m.blip(B0("B04") + 0.3, 990, 0.08)
m.grains(B0("B04") + 0.4, 6.0, 0.18)
m.blip(T("B04", "倍投最快") + 0.6, 880, 0.07); m.blip(T("B04", "一千三百多把"), 660, 0.07)
m.shimmer(T("B04", "碰到金线"), 0.05); m.boom(T("B04", "栽到零"), 0.45); m.thud(T("B04", "栽到零"), 0.4)
# B05
for c in ("倍投", "斐波那契", "达朗贝尔", "反马丁格尔", "老实人"): m.tick(T("B05", c), 0.1)
m.shimmer(T("B05", "第一"), 0.05); m.blip(T("B05", "第一"), 1040, 0.08)
m.thud(T("B05", "垫底"), 0.25); m.blip(T("B05", "赢麻了"), 990, 0.08)
# B06
m.riser(T("B06", "翻开账本") - 0.3, T("B06", "翻开账本") + 0.8, 0.15); m.boom(T("B06", "全是负数"), 0.45)
m.blip(T("B06", "倍投平均"), 660, 0.06); m.thud(T("B06", "三百六"), 0.35)
m.riser(T("B06", "一千块全部") - 0.2, T("B06", "一千块全部") + 1.0, 0.14)
for k in range(5): m.thud(T("B06", "一千块全部") + 1.0 + 0.1 * k, 0.25)
m.boom(T("B06", "一分不剩"), 0.4)
# B07
m.paper(B0("B07"), 0.3)
for k in range(9): m.blip(T("B07", "十次里") + 0.15 * k, 700 + 30 * k, 0.05)
m.shimmer(T("B07", "攒了九百"), 0.04)
m.boom(T("B07", "全没了") - 0.05, 0.6); m.thud(T("B07", "全没了") - 0.05, 0.5)
m.thud(T("B07", "填不上"), 0.35)
# B08
m.paper(B0("B08"), 0.3); m.blip(T("B08", "每把十块"), 660, 0.07)
for k in range(24): m.tick(T("B08", "每把十块") + 0.2 + k * 0.17, 0.05 + 0.002 * k)
m.thud(T("B08", "一万三千多"), 0.4); m.shimmer(T("B08", "一万三千多"), 0.05)
for k in range(5): m.blip(T("B08", "押得越多") + 0.12 * k, 440 + 60 * k, 0.06)
m.thud(T("B08", "亏得越多"), 0.35)
# B09
for k in range(5): m.blip(T("B09", "每个人") + 0.3 * k, 520 + 80 * k, 0.07)
m.riser(T("B09", "除以") - 0.5, T("B09", "除以") + 0.4, 0.14); m.shimmer(T("B09", "三十七"), 0.06)
m.boom(T("B09", "为什么"), 0.4)
# B10
for k in range(18): m.tick(B0("B10") + 0.4 + k * 2.2 / 18, 0.05)
m.blip(T("B10", "绿色的零"), 1040, 0.09); m.shimmer(T("B10", "绿色的零"), 0.05)
m.paper(T("B10", "押红"), 0.3); m.thud(T("B10", "那个零归"), 0.35)
m.blip(T("B10", "过路费") - 0.3, 880, 0.08)
m.grains(T("B10", "一次次"), 2.0, 0.2)
m.boom(T("B10", "一定会收"), 0.55); m.thud(T("B10", "一定会收"), 0.45)
# B11
m.riser(B0("B11") - 0.3, T("B11", "有。") + 0.1, 0.14); m.shimmer(T("B11", "有。"), 0.06)
m.paper(T("B11", "一九六二年"), 0.3)
for k in range(8): m.paper(T("B11", "用掉的牌") + 0.1 * k, 0.15)
m.blip(T("B11", "好坏算得"), 880, 0.07)
m.grains(T("B11", "赢了一万一") - 0.2, 1.0, 0.2); m.shimmer(T("B11", "赢了一万一"), 0.05)
m.paper(T("B11", "几副牌"), 0.3); m.blip(T("B11", "假胡子") - 0.5, 660, 0.08); m.blip(T("B11", "假胡子"), 990, 0.1)
# B12
m.riser(B0("B12") + 0.6, B0("B12") + 1.8, 0.12)
m.blip(T("B12", "改的人"), 300, 0.09)
m.paper(T("B12", "二零二三年"), 0.3); m.thud(T("B12", "百分之五"), 0.45)
m.blip(T("B12", "你在研究"), 520, 0.07); m.thud(T("B12", "人家在"), 0.35)
# B13
m.blip(T("B13", "有，就一个"), 660, 0.07); m.boom(T("B13", "不下注"), 0.45); m.shimmer(T("B13", "不下注"), 0.06)
for k in range(8): m.tick(T("B13", "毕竟") + 0.25 * k, 0.08)
m.blip(T("B13", "你身边"), 880, 0.08)
m.boom(V.TOTAL + 0.15, 0.35); m.shimmer(V.TOTAL + 0.2, 0.05)

fx = m.fx * 0.55
t = np.arange(N) / SR
ir_t = np.arange(int(1.2 * SR)) / SR
ir = m.rng.normal(0, 1, len(ir_t)) * np.exp(-ir_t / 0.35); ir /= np.sqrt(np.sum(ir ** 2))
L = 1 << int(np.ceil(np.log2(N + len(ir))))
fx = fx + np.fft.irfft(np.fft.rfft(fx, L) * np.fft.rfft(ir, L), L)[:N] * 0.25
fxs = np.stack([fx, fx], 1)

# ---- BGM 按人声包络压 ----
def rms_env(x, win=0.05):
    n = int(win * SR); e = np.sqrt(np.convolve((x ** 2).mean(1), np.ones(n) / n, "same"))
    return e
ve = rms_env(voice)
speech = (ve > 10 ** (-40 / 20)).astype(float)
k_att, k_rel = 1 - np.exp(-1 / (0.08 * SR)), 1 - np.exp(-1 / (0.6 * SR))
sm = np.zeros(N); s = 0.0
for i in range(0, N, 64):
    tgt = speech[i]; s += (tgt - s) * (1 - (1 - (k_att if tgt > s else k_rel)) ** 64); sm[i:i + 64] = s
v_lvl = np.sqrt(np.mean(voice[speech > 0] ** 2))
b_lvl = np.sqrt(np.mean(bgm[:int(V.TOTAL * SR)] ** 2))
g_talk = v_lvl * 10 ** (-10 / 20) / b_lvl
g_gap = g_talk * 10 ** (3 / 20)
gain = g_gap + (g_talk - g_gap) * sm
fade = np.interp(t, [0, 0.3, V.DUR - 1.8, V.DUR], [0, 1, 1, 0])
mix = voice + bgm * (gain * fade)[:, None] + fxs
peak = np.max(np.abs(mix))
mix = mix / max(1.0, peak / 0.95)
out = os.path.join(HERE, "build/audio.wav")
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
print(f"audio → {out}  BGM 说话时 {20 * np.log10(g_talk):+.1f} dB 增益（相对人声 -10 dB），峰值 {peak:.2f}")

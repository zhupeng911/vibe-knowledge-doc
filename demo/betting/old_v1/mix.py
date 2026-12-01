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
m.thud(0.55, 0.4); m.blip(T("B01", "加倍"), 660, 0.08)
for k in range(3): m.tick(T("B01", "加倍") + 0.25 * (k + 1), 0.08)
m.grains(T("B01", "跑了"), 2.2, 0.2)
m.shimmer(T("B01", "赢了快九成"), 0.05); m.blip(T("B01", "赢了快九成"), 880, 0.07)
m.boom(T("B01", "亏了"), 0.5); m.thud(T("B01", "亏了"), 0.45)
for k in range(4): m.paper(T("B01", "一个个") + 0.18 * k, 0.25)
# B02
m.riser(B0("B02") - 0.4, B0("B02") + 0.3, 0.12)
for k in range(4): m.tick(T("B02", "输了就翻倍") + 0.32 * k, 0.12)
m.blip(T("B02", "只要赢一把"), 880, 0.08); m.shimmer(T("B02", "倒赚"), 0.05)
m.paper(T("B02", "大情圣"), 0.3); m.paper(T("B02", "回忆录"), 0.3)
m.blip(T("B02", "钻石"), 1200, 0.07); m.thud(T("B02", "卖了"), 0.3)
# B03
for k in range(11): m.tick(T("B03", "十块起押") + 0.3 * k, 0.06 + 0.012 * k)
m.boom(T("B03", "一万零二百四"), 0.45)
m.blip(T("B03", "你说千分之"), 520, 0.07)
m.riser(T("B03", "据说") - 0.6, T("B03", "据说") + 0.2, 0.12); m.paper(T("B03", "据说"), 0.3)
for k in range(26): m.tick(T("B03", "二十六把黑") - 0.4 + k * 1.6 / 26, 0.07)
m.thud(T("B03", "二十六把黑") + 1.3, 0.4)
m.grains(T("B03", "一屋子"), 1.6, 0.18)
m.blip(T("B03", "不好意思"), 400, 0.09); m.thud(T("B03", "我没有记忆"), 0.35)
# B04
m.paper(B0("B04") + 0.2, 0.3)
for k in range(6): m.blip(T("B04", "一、一") + 0.22 * k, 520 + 60 * k, 0.05)
m.tick(T("B04", "赢了"), 0.1)
for k in range(10): m.tick(T("B04", "涨得是慢") + 0.3 + 0.2 * k, 0.07)
m.thud(T("B04", "一百四十三"), 0.35); m.blip(T("B04", "只是死得"), 400, 0.08)
# B05
m.paper(B0("B05") + 0.1, 0.3)
for k in range(9): m.tick(T("B05", "输了加一注") + 0.22 * k, 0.06)
m.grains(T("B05", "输二十八把"), 2.6, 0.18)
m.shimmer(T("B05", "居然还能"), 0.06); m.blip(T("B05", "赚一注"), 1040, 0.09)
# B06
m.paper(B0("B06") + 0.1, 0.35)
for k in range(5): m.tick(T("B06", "他就坚信") + 0.24 * k, 0.09)
m.blip(T("B06", "下回越该"), 660, 0.07)
for k in range(4): m.blip(T("B06", "bug") + 0.08 * k, 300 - 40 * k, 0.05)
m.riser(T("B06", "输赢差距"), T("B06", "窟窿") + 0.3, 0.14); m.thud(T("B06", "越滚越大"), 0.35)
# B07
for k in range(3): m.paper(B0("B07") + 0.3 + 0.2 * k, 0.2)
m.blip(T("B07", "策略四"), 880, 0.08)
m.blip(T("B07", "输了只亏"), 400, 0.07); m.shimmer(T("B07", "最稳"), 0.04)
for k in range(3): m.blip(T("B07", "可它要") + 0.4 + 0.35 * k, 660 + 110 * k, 0.07)
m.thud(T("B07", "不到百分之"), 0.3)
# B08
m.riser(B0("B08") - 0.5, B0("B08") + 0.4, 0.14)
for k in range(5): m.paper(B0("B08") + 0.25 * k + (1.2 if k == 4 else 0), 0.22)
m.grains(T("B08", "每人带") + 0.3, 3.5, 0.2)
for k in range(5): m.tick(T("B08", "成功率") + 0.3 + 0.25 * k, 0.09)
m.shimmer(T("B08", "第一"), 0.05); m.blip(T("B08", "第一"), 1040, 0.08)
m.riser(T("B08", "翻开账本") - 0.3, T("B08", "翻开账本") + 0.6, 0.15); m.boom(T("B08", "全是负数"), 0.45)
for k in range(9): m.blip(T("B08", "十次里") + 0.15 * k, 700 + 30 * k, 0.05)
m.boom(T("B08", "全没了") - 0.05, 0.6); m.thud(T("B08", "全没了") - 0.05, 0.5)
m.thud(T("B08", "填不上"), 0.35)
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

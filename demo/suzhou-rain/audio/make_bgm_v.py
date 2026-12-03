# Seamless 32 s loop for the vertical Jinji Lake cut: the Zhengzhou reference's BGM (120 BPM, 4-bar phrase tiled x4),
# its high-speed-train whoosh laid where our train crosses (music ducked under it), and a circular rain bed.
import numpy as np, wave
SR, LOOP = 44100, 32.0; N = int(SR * LOOP); rng = np.random.default_rng(7)
def load(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, w.getnchannels()).astype(float) / 32768; return x.T
src = load('audio/zz_bgm.wav')
BEAT = .4994; a = int((2.752 - .012) * SR); L = int(16 * BEAT * SR)        # one 4-bar phrase, cut just before a downbeat
ph = src[:, a:a + L]; fade = int(.012 * SR); ramp = np.linspace(0, 1, fade)
music = np.zeros((2, N)); seg = N / 4                                    # 4 phrases, each stretched by a hair to land on 8.000 s
for k in range(4):
    i0 = int(round(k * seg)); n = int(round((k + 1) * seg)) - i0; t = np.linspace(0, L - 1, n)
    y = np.stack([np.interp(t, np.arange(L), ph[c]) for c in range(2)]); y[:, :fade] *= ramp; y[:, -fade:] *= ramp[::-1]
    music[:, i0:i0 + n] += y
# the train: the reference's whoosh (0.78-2.74 s), peaking as our train passes centre frame (7.04 s)
w0, w1 = int(.78 * SR), int(2.74 * SR); wh = src[:, w0:w1].copy(); fw = int(.15 * SR); wh[:, :fw] *= np.linspace(0, 1, fw); wh[:, -fw:] *= np.linspace(1, 0, fw)
T0 = 7.04 - (1.75 - .78); i = int(T0 * SR); train = np.zeros((2, N)); train[:, i:i + wh.shape[1]] = wh * 1.1
duck = np.ones(N); env = np.zeros(N); env[i:i + wh.shape[1]] = np.sin(np.linspace(0, np.pi, wh.shape[1])) ** .6; duck -= .5 * env
# rain: circular band-limited noise (loops by construction) plus scattered drops
def shaped(lo, hi, tilt=0.):
    X = np.fft.rfft(rng.standard_normal(N)); f = np.fft.rfftfreq(N, 1 / SR); m = ((f > lo) & (f < hi)) * (np.maximum(f, 20) / 1000) ** tilt
    y = np.fft.irfft(X * m, N); return y / np.abs(y).max()
rain = np.stack([.55 * shaped(400, 12000, -.5) + .35 * shaped(150, 2500, -.2) for _ in range(2)])
for _ in range(700):
    n_ = int(SR * .01); d = rng.standard_normal(n_) * np.exp(-np.arange(n_) / (SR * .002)); j = rng.integers(0, N); pan = rng.uniform(-.9, .9)
    idx = (np.arange(n_) + j) % N; rain[0, idx] += d * .12 * np.sqrt((1 - pan) / 2); rain[1, idx] += d * .12 * np.sqrt((1 + pan) / 2)
mix = music * duck * .9 + train + rain * .11
mix /= max(1, np.abs(mix).max() / .97)
out = (np.clip(mix, -1, 1).T * 32767).astype(np.int16)
w = wave.open('audio/bgm_v.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes()); w.close(); print('ok', N / SR)

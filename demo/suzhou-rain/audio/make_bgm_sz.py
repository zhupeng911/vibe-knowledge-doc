# Soundtrack for the 13.87 s vertical cut: the Suzhou reference's own music, used whole (the video loop is its length),
# with the Zhengzhou reference's high-speed-train whoosh where our train passes overhead (3.0 s) and a light rain bed.
import numpy as np, wave
def load(p):
    w = wave.open(p); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, w.getnchannels()).astype(float) / 32768; return x.T, sr
music, SR = load('audio/sz_bgm.wav'); N = music.shape[1]; rng = np.random.default_rng(7)
zz, sr2 = load('audio/zz_bgm.wav'); assert sr2 == SR
w0, w1 = int(.78 * SR), int(2.74 * SR); wh = zz[:, w0:w1].copy(); fw = int(.15 * SR); wh[:, :fw] *= np.linspace(0, 1, fw); wh[:, -fw:] *= np.linspace(1, 0, fw)
i = int((3.0 - (1.75 - .78)) * SR); train = np.zeros_like(music); train[:, i:i + wh.shape[1]] = wh * .7
def shaped(lo, hi, tilt=0.):
    X = np.fft.rfft(rng.standard_normal(N)); f = np.fft.rfftfreq(N, 1 / SR); m = ((f > lo) & (f < hi)) * (np.maximum(f, 20) / 1000) ** tilt
    y = np.fft.irfft(X * m, N); return y / np.abs(y).max()
rain = np.stack([.55 * shaped(400, 12000, -.5) + .35 * shaped(150, 2500, -.2) for _ in range(2)])
mix = music + train + rain * .06; mix /= max(1, np.abs(mix).max() / .97)
w = wave.open('audio/bgm_sz.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1).T * 32767).astype(np.int16).tobytes()); w.close(); print('ok', N / SR)

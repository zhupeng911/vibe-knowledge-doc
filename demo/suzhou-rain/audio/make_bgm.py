# Seamless 16 s loop (Suzhou): rain + water + city bed + a bus-stop chime + a slow lofi groove with a pipa-like pentatonic line.
# Everything is written into a circular buffer (tails wrap to the start), so the loop has no seam.
import numpy as np, wave, sys
SR, LOOP = 48000, 16.0
N = int(round(SR * LOOP)); rng = np.random.default_rng(7)
BEAT = LOOP / 20                      # 5 bars of 4/4 -> 75 BPM
def buf(): return np.zeros((2, N))
def add(dst, x, t, pan=0.0, gain=1.0):  # mix mono x at time t (s), wrapping round the loop
    i = int(t * SR) % N; idx = (np.arange(len(x)) + i) % N
    l, r = np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2)
    np.add.at(dst[0], idx, x * gain * l); np.add.at(dst[1], idx, x * gain * r)
def shaped_noise(f_lo, f_hi, tilt=0.0):   # circular band-limited noise via FFT (loops by construction)
    X = np.fft.rfft(rng.standard_normal(N)); f = np.fft.rfftfreq(N, 1 / SR)
    m = ((f > f_lo) & (f < f_hi)) * (np.maximum(f, 20) / 1000.0) ** tilt
    m *= np.clip((f - f_lo) / (f_lo * .5 + 1), 0, 1) * np.clip((f_hi - f) / (f_hi * .3), 0, 1)
    y = np.fft.irfft(X * m, N); return y / np.abs(y).max()
def lp(x, fc):                         # circular low-pass
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** 4), len(x))
t = np.arange(N) / SR
# ---- rain: a wide hiss, a softer mid patter, and individual drops on awnings and the shelter roof
rain = buf()
for ch in range(2): rain[ch] += .55 * shaped_noise(400, 14000, -.5) + .35 * shaped_noise(150, 2500, -.2)
rain *= 1 + .08 * np.sin(2 * np.pi * t / LOOP * 3)[None]           # slow gusts, whole cycles per loop
for _ in range(900):
    L = int(SR * .012); d = rng.standard_normal(L) * np.exp(-np.arange(L) / (SR * .0025))
    add(rain, lp(np.pad(d, (0, 400)), 2500 + rng.random() * 5000), rng.random() * LOOP, rng.uniform(-.9, .9), .25 * rng.random())
for _ in range(70):                                                     # heavier drips onto the shelter roof (hollow tock)
    L = int(SR * .08); k = np.arange(L) / SR; d = np.sin(2 * np.pi * (900 + rng.random() * 500) * k) * np.exp(-k / .012)
    add(rain, d, rng.random() * LOOP, rng.uniform(.1, .6), .12)
# ---- city bed: low traffic rumble, a far crowd murmur, one car hissing past on wet tarmac (around the whip)
city = buf()
for ch in range(2): city[ch] += .6 * shaped_noise(30, 220, -1) + .18 * shaped_noise(250, 1200, 0)
L = int(SR * 3.2); k = np.arange(L) / SR; env = np.exp(-((k - 1.6) / .7) ** 2)
hiss = lp(rng.standard_normal(L), 3000) * env
for ch, p in ((0, -1), (1, 1)): pass
add(city, hiss, 11.0, -.6, .9)
# ---- bus-stop chime: a soft two-tone "ding-dong" when the first corner view opens on the shelter (~4.0 s)
chime = buf()
def bell(f, dur=2.4):
    k = np.arange(int(SR * dur)) / SR
    return sum(a * np.sin(2 * np.pi * f * m * k) * np.exp(-k / (dur * .28 / m ** .5)) for m, a in ((1, 1), (2.01, .35), (3.03, .12)))
add(chime, bell(1046.5), 5.2, .4, .16); add(chime, bell(784.0), 5.7, .4, .16)
# ---- lofi: Fmaj7 Em7 Dm9 Cmaj7, Rhodes-ish chords, sine bass, brushed drums, a sparse melody, vinyl crackle
music = buf()
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def ep(f, dur, vel=1.0):              # electric piano: bell-ish attack, mellow decay, gentle tremolo
    k = np.arange(int(SR * (dur + 1.2))) / SR
    y = (np.sin(2 * np.pi * f * k + .6 * np.sin(2 * np.pi * f * 2 * k) * np.exp(-k / .25)) * np.exp(-k / 1.4)
         + .15 * np.sin(2 * np.pi * f * 4.01 * k) * np.exp(-k / .12))
    rel = np.clip((dur + 1.2 - k) / 1.0, 0, 1); att = np.clip(k / .006, 0, 1)
    return vel * y * att * rel * (1 + .12 * np.sin(2 * np.pi * 4.2 * k))
CH = [[48, 52, 55, 59, 62], [47, 50, 54, 57], [45, 48, 52, 55, 59], [50, 54, 57, 59, 64], [43, 47, 50, 54]]   # Cmaj9 Bm7 Am9 D6/9 Gmaj7
BASS = [36, 35, 33, 38, 31]
for bar, (ch, b) in enumerate(zip(CH, BASS)):
    t0 = bar * 4 * BEAT
    for j, n in enumerate(ch):                                            # lazily rolled chord on beat 1, a softer stab on the "and" of 3
        add(music, ep(hz(n + 12), 3.2 * BEAT, .22), t0 + j * .025 + .02, (j - 1.5) * .25)
        add(music, ep(hz(n + 12), .8 * BEAT, .1), t0 + 2.5 * BEAT + j * .015 + .03, (j - 1.5) * .25)
    k = np.arange(int(SR * 4 * BEAT)) / SR                                # bass: root on 1, fifth on the "and" of 2
    bs = np.sin(2 * np.pi * hz(b) * k) * np.clip(k / .01, 0, 1) * np.exp(-k / 1.2)
    add(music, bs[: int(SR * 1.5 * BEAT)] * np.linspace(1, .6, int(SR * 1.5 * BEAT)), t0, 0, .5)
    add(music, np.sin(2 * np.pi * hz(b + 7) * k[: int(SR * 1.4 * BEAT)]) * np.exp(-k[: int(SR * 1.4 * BEAT)] / .5), t0 + 1.5 * BEAT, 0, .3)
    add(music, bs[: int(SR * 1.8 * BEAT)] * np.exp(-k[: int(SR * 1.8 * BEAT)] / .8), t0 + 2 * BEAT, 0, .38)
# a pipa-like pluck: hard attack, fast decay, a tremolo roll on the long notes; G-major pentatonic (G A B D E)
def pipa(f, dur, roll=False):
    k = np.arange(int(SR * (dur + .6))) / SR; env = np.exp(-k / (.35 if not roll else .9)) * np.clip(k / .002, 0, 1)
    if roll: env *= .75 + .25 * np.sign(np.sin(2 * np.pi * 12 * k))
    y = sum(a * np.sin(2 * np.pi * f * m * k) * np.exp(-k * m * 1.5) for m, a in ((1, 1), (2, .5), (3, .28), (4, .12)))
    return y * env * np.clip((dur + .6 - k) / .3, 0, 1)
MEL = [(0, 79, .5), (.5, 76, .5), (1, 74, 1.5, 1), (3, 71, 1), (4, 74, .5), (4.5, 76, .5), (5, 79, 2, 1), (8, 81, .5), (8.5, 79, .5), (9, 76, 1), (10, 74, 2, 1),
       (12, 71, .5), (12.5, 69, .5), (13, 71, 1), (14, 74, 2, 1), (16, 76, .5), (16.5, 74, .5), (17, 71, 1), (18, 67, 2, 1)]
for m in MEL: b, n, d = m[:3]; add(music, pipa(hz(n), d * BEAT, len(m) > 3), b * BEAT + .03, -.25, .16)
def kick():
    k = np.arange(int(SR * .35)) / SR; return np.sin(2 * np.pi * (48 + 70 * np.exp(-k / .03)) * k) * np.exp(-k / .12)
def brush(dur=.18):
    L = int(SR * dur); return lp(rng.standard_normal(L) * np.exp(-np.arange(L) / (SR * dur / 4)), 3500)
def hat():
    L = int(SR * .05); x = rng.standard_normal(L) * np.exp(-np.arange(L) / (SR * .008)); return x - lp(x, 6000)
for beat in range(20):
    tb = beat * BEAT; sw = BEAT * .58                                     # lazy swing on the off-beats
    if beat % 4 in (0,) or (beat % 4 == 2 and beat % 8 == 6): add(music, kick(), tb, 0, .55)
    if beat % 4 == 2: add(music, kick(), tb + sw, 0, .3)
    if beat % 2 == 1: add(music, brush(), tb + .01, .1, .32)
    add(music, hat(), tb, .35, .10); add(music, hat(), tb + sw, .35, .07)
for ch in range(2):
    music[ch] = lp(music[ch], 4200)                                       # tape-dark top end
    music[ch] *= 1 + .02 * np.sin(2 * np.pi * t * 5 / LOOP)               # a breath of wow, whole cycles per loop
crack = buf()
for _ in range(220): add(crack, np.array([1, -.6, .3]) * rng.uniform(.2, 1), rng.random() * LOOP, rng.uniform(-.5, .5), .05)
# water: a soft lapping under everything (the canal and the lake), whole cycles per loop
water = buf()
for ch in range(2): water[ch] += shaped_noise(80, 900, -.6) * (1 + .35 * np.sin(2 * np.pi * t * 7 / LOOP + ch))
for _ in range(60):
    L = int(SR * .15); k = np.arange(L) / SR; d = np.sin(2 * np.pi * (300 + rng.random() * 300) * k * (1 - k * 2)) * np.exp(-k / .04)
    add(water, d, rng.random() * LOOP, rng.uniform(-.7, .7), .08)
mix = .28 * rain + .18 * city + .2 * water + chime + .62 * music + crack
mix = np.tanh(mix * 1.1) / 1.1
mix *= 10 ** (-1.5 / 20) / np.abs(mix).max()
out = (np.clip(mix.T, -1, 1) * 32767).astype(np.int16)
with wave.open(sys.argv[1], "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
print("wrote", sys.argv[1], N / SR, "s")

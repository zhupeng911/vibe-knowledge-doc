"""给 B08 赛跑画面准备示意轨迹：每个策略 30 条本金曲线（同 sim2.py 规则），降采样到 ≤120 点 → build/sim.json"""
import json, random
from sim2 import Mart, Fib, Dal, Par, Flat, p
out = {}
for C in [Mart, Fib, Dal, Par, Flat]:
    R = random.Random(11); paths = []
    while len(paths) < 30:
        b = 1000; st = C(); h = [b]
        while 0 < b < 1100:
            x = min(st.bet(), b, 500); w = R.random() < p
            b += x if w else -x; st.upd(w); h.append(b)
        step = max(1, len(h) // 120)
        hh = h[::step] + ([h[-1]] if (len(h) - 1) % step else [])
        paths.append({"ok": b >= 1100, "n": len(h), "pts": hh})
    out[C.__name__] = paths
json.dump(out, open("build/sim.json", "w"))
for k, v in out.items(): print(k, sum(x["ok"] for x in v), max(x["n"] for x in v))

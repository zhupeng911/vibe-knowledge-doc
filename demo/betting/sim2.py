# 模拟：本金1000，目标赚100就走，单注上限500，欧洲轮盘押红；统计达成率、平均盈亏、平均下注总额
import random
p=18/37
class Flat:
    def __init__(s):pass
    def bet(s):return 10
    def upd(s,w):pass
class Mart:
    def __init__(s):s.u=10
    def bet(s):return s.u
    def upd(s,w):s.u=10 if w else s.u*2
class Fib:
    F=[1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987]
    def __init__(s):s.i=0
    def bet(s):return 10*s.F[min(s.i,15)]
    def upd(s,w):s.i=max(0,s.i-2) if w else s.i+1
class Dal:
    def __init__(s):s.u=1
    def bet(s):return 10*s.u
    def upd(s,w):s.u=max(1,s.u-1) if w else s.u+1
class Par:
    def __init__(s):s.k=0
    def bet(s):return 10*2**s.k
    def upd(s,w):
        s.k=(s.k+1 if w else 0)
        if s.k==3:s.k=0
def run(C,N=400000,seed=7):
    R=random.Random(seed);ok=0;net=0;wag=0
    for _ in range(N):
        b=1000;st=C()
        while 0<b<1100:
            x=min(st.bet(),b,500);w=R.random()<p
            b+=x if w else -x;wag+=x;st.upd(w)
        ok+=b>=1100;net+=b-1000
    return ok/N,net/N,wag/N
if __name__ == "__main__":
  for C in [Mart,Fib,Dal,Par,Flat]:
    o,n,w=run(C);print(f"{C.__name__:5s} 达成{o*100:5.1f}% 平均盈亏{n:8.1f} 平均下注总额{w:8.0f} 总额/37={w/37:7.1f}")

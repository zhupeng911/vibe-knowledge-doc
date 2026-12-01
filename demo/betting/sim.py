import random
p=18/37;q=19/37
print("martingale 10 losses",q**10, "EV/cycle",(1-q**10)*1-q**10*1023)
print("fib 10 losses sum",sum([1,1,2,3,5,8,13,21,34,55]))
print("black26",(18/37)**26, 1/(18/37)**26)
r=19/18;print("ruin 25->50 win prob",(1-r**25)/(1-r**50))
# sim: bankroll 1000, goal +100, strategies, max bet 500
def run(strat,N=200000):
    R=random.Random(1);wins=0;tot=0
    for _ in range(N):
        b=1000;st=strat();
        while 0<b<1100:
            bet=min(st.bet(),b,500)
            w=R.random()<p
            b+= bet if w else -bet; st.upd(w,bet)
        wins+= b>=1100; tot+=b-1000
    return wins/N, tot/N
class Flat:
    def bet(s):return 10
    def upd(s,w,b):pass
class Mart:
    def __init__(s):s.u=10
    def bet(s):return s.u
    def upd(s,w,b):s.u=10 if w else s.u*2
class Fib:
    F=[1,1,2,3,5,8,13,21,34,55,89,144,233,377,610]
    def __init__(s):s.i=0
    def bet(s):return 10*s.F[min(s.i,14)]
    def upd(s,w,b):s.i=max(0,s.i-2) if w else s.i+1
class Dal:
    def __init__(s):s.u=1
    def bet(s):return 10*s.u
    def upd(s,w,b):s.u=max(1,s.u-1) if w else s.u+1
class Par:
    def __init__(s):s.k=0
    def bet(s):return 10*2**s.k
    def upd(s,w,b):
        s.k = (s.k+1 if w else 0)
        if s.k==3:s.k=0
for c in [Flat,Mart,Fib,Dal,Par]:print(c.__name__,run(c))

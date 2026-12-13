from pathlib import Path
import sys
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent))
from common import *
lo,hi=0.,1.
for _ in range(75):
    l=(2*lo+hi)/3
    r=(lo+2*hi)/3
    if cost(l)<cost(r): hi=r
    else: lo=l
t=F((lo+hi)/2).limit_denominator(10**8)
L=cost(t)-T/8
H=sub([(S-L)*v for v in D],mul(P,P))
def divide(p):
    q=[p[-1]]
    for v in reversed(p[1:-1]): q.append(v+t*q[-1])
    return q[::-1],p[0]+t*q[-1]
first,h=divide(H)
Q,m=divide(first)
finish(d,t,L,dict(Q=Q,m=m,h=h))

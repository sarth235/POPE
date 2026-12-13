from common import *
from math import comb
def coeff(p):
    return [sum(F(comb(k,j),comb(6,j))*p[j] for j in range(min(k+1,len(p)))) for k in range(7)]
def split(c):
    left,right=[],[]
    while c:
        left.append(c[0]);right.append(c[-1])
        c=[(x+y)/2 for x,y in zip(c,c[1:])]
    return left,right[::-1]
def box(chart,path):
    q=P[::-1] if chart else P
    n=coeff(sub([S*v for v in D],mul(q,q)))
    den=coeff(D)
    for ch in path:
        n=split(n)[int(ch)]
        den=split(den)[int(ch)]
    assert min(den)>0
    return min(x/y for x,y in zip(n,den))

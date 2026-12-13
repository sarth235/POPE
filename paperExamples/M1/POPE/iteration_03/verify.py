from pathlib import Path
import sys
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent))
from common import *
def check(p,t,L,U):
    Q=list(map(F,p['Q']))
    m,h=F(p['m']),F(p['h'])
    H=sub([(S-L)*v for v in D],mul(P,P))
    assert sub(H,mul(mul([-t,1],[-t,1]),Q))==[h-t*m,m]
    assert Q[0]>0 and min(Q[1:])>=0 and 4*Q[0]*h>=m*m
verify(d,check)

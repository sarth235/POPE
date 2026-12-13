from pathlib import Path
import sys
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent))
from common import *
def check(p,a,L,U):
    q=sub(mul(der(P),[2*c for c in D]),mul(der(D),P))
    signs=[v>0 for v in q if v]
    lo,hi=F(p['lo']),F(p['hi'])
    assert q==p['coefficients'] and sum(x!=y for x,y in zip(signs,signs[1:]))==1
    assert 0<=lo<=a<=hi and val(q,lo)>=0>=val(q,hi)
    assert all(v>=0 for v in P+D) and L==S-val(P,hi)**2/val(D,lo)
verify(d,check)

from pathlib import Path
import sys
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent))
from common import *
q=sub(mul([2*c for c in der(P)],D),mul(P,der(D)))
lo,hi=F(0),F(1)
while val(q,hi)>0: hi*=2
for _ in range(80):
    mid=(lo+hi)/2
    if val(q,mid)>0: lo=mid
    else: hi=mid
finish(d,(lo+hi)/2,S-val(P,hi)**2/val(D,lo),dict(lo=lo,hi=hi,coefficients=q))

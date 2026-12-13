from pathlib import Path
import sys
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent))
from common import *
from bernstein import box
def check(p,a,L,U):
    leaves=p['leaves']
    for chart in (0,1):
        intervals=[]
        for c,path in leaves:
            if c==chart:
                k=int(path or '0',2)
                intervals.append((F(k,2**len(path)),F(k+1,2**len(path))))
        v=0
        for lo,hi in sorted(intervals):
            assert lo==v
            v=hi
        assert v==1
    assert L==min(box(c,path) for c,path in leaves)
verify(d,check)

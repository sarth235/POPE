from pathlib import Path
import sys
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent))
from common import *
from bernstein import box
leaves={(c,''):box(c,'') for c in (0,1)}
a=F(1)
while cost(a)-min(leaves.values())>T/4:
    chart,path=min(leaves,key=leaves.get)
    del leaves[chart,path]
    for bit in '01':
        branch=path+bit
        leaves[chart,branch]=box(chart,branch)
        x=F(2*int(branch,2)+1,2**(1+len(branch)))
        trial=1/x if chart else x
        if cost(trial)<cost(a): a=trial
finish(d,a,min(leaves.values()),dict(leaves=list(leaves)))

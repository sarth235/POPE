from pathlib import Path
import sys,subprocess
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent))
from common import measurements,Q,save
y=measurements()
def poly(t):
    return y[0]*t**3+y[3]*t-y[4]
assert y[0]>0 and y[3]>0
radius=Q(1)
while poly(-radius)>0 or poly(radius)<0:
    radius*=2
lo,hi=-radius,radius
while hi-lo>Q(1,2**64):
    mid=(lo+hi)/2
    if poly(mid)==0:
        lo=hi=mid
    elif poly(mid)<0:
        lo=mid
    else:
        hi=mid
save(folder/'witness.json',dict(t_polynomial_ascending=list(map(str,[-y[4],y[3],0,y[0]])),interval=list(map(str,[lo,hi])),a_polynomials_ascending=[[0,1],[0],[0],[0,0,0,1]],z=list(map(str,y))))
subprocess.run([sys.executable,str(folder/'verify.py')],check=True)


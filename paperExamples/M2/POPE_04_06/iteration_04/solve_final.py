from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent))
from common import *
from scipy.optimize import least_squares
import sympy as sp
from fractions import Fraction as F
q=least_squares(lambda v:simulate(v)-y,[0,1,-1,.2,.8],jac='cs',ftol=1e-14,gtol=1e-14,xtol=1e-14).x
w=list(map(F,y))
A=sp.Matrix([[w[k],w[k+1],w[k]*w[k+1],w[k+2]] for k in range(8)])
G=A.T*A
C=2+2*max(map(abs,w))
def admissible(r):
    H=G-sp.eye(4)*(C*r+r*r)**2
    return all(H[:j,:j].det()>0 for j in range(1,5))
lo,hi=F(0),F(1)
for _ in range(43):
    m=(lo+hi)/2
    if admissible(m):lo=m
    else:hi=m
assert admissible(lo) and not admissible(hi)
save(folder/'bound.json',dict(radius_lower=str(lo),radius_upper=str(hi),C=str(C),best_lower_ceiling=float(np.nextafter(float(hi**2),np.inf))))
finish(folder,[q.tolist()],dict(secular=4,inverse=2,search_objective=218),float(np.nextafter(float(lo**2),-np.inf)))
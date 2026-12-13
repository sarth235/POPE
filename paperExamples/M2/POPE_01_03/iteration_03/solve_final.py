from pathlib import Path
import sys,itertools
from fractions import Fraction as F
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent))
from common import *
from scipy.optimize import minimize,least_squares
def matrix(z):
    return np.column_stack([z[1:-1],z[:-2],z[1:-1]*z[:-2],z[2:]])
def minors(z):
    m=matrix(z)
    return np.array([np.linalg.det(m[[0,1,2,j]]) for j in range(3,8)])
def dj(z):
    return np.column_stack([minors(z+1e-20j*unit).imag/1e-20 for unit in np.eye(10)])
rng=np.random.default_rng(79)
pool=[]
for k in range(18):
    out=minimize(lambda z:np.sum((z-y)**2),y+rng.normal(0,k/100,10),jac=lambda z:2*(z-y),method='SLSQP',constraints=[dict(type='eq',fun=minors,jac=dj)],options=dict(ftol=2e-14,maxiter=400))
    m=matrix(out.x)
    if np.linalg.cond(m[:3,:3])>1e7:continue
    q=np.r_[np.linalg.solve(m[:3,:3],m[:3,3]),out.x[:2]]
    with np.errstate(over='ignore',invalid='ignore'):
        c=np.sum((simulate(q)-y)**2)
    if np.isfinite(c):pool.append((float(c),q.tolist()))
    print(k,out.status,c,flush=True)
def mul(a,b):
    v=[x*t for x in a for t in b]
    return min(v),max(v)
def interval(radius):
    z=[(F(v)-radius,F(v)+radius) for v in y[:6]]
    m=[[z[k+1],z[k],mul(z[k],z[k+1]),z[k+2]] for k in range(4)]
    lo=hi=F(0)
    for p in itertools.permutations(range(4)):
        sign=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
        t=(sign,sign)
        for i,j in enumerate(p):t=mul(t,m[i][j])
        lo+=t[0];hi+=t[1]
    return lo,hi
lo,hi=F(0),F(1)
for k in range(35):
    mid=(lo+hi)/2
    a,b=interval(mid)
    if a>0 or b<0:lo=mid
    else:hi=mid
def prefix(q):
    a,b,d,x,w=q
    z=[x,w]
    for k in range(4):z.append(a*z[-1]+b*z[-2]+d*z[-1]*z[-2])
    return z
trial=least_squares(lambda q:np.array(prefix(q))-y[:6],min(pool)[1],max_nfev=2000)
relaxed=prefix(list(map(F,trial.x)))
cost=sum((a-F(b))**2 for a,b in zip(relaxed,y))
lower=float(np.nextafter(float(lo**2),-np.inf))
save(folder/'minor_bound.json',dict(radius=str(lo),determinant_interval=list(map(str,interval(lo))),lower=lower,relaxed_q=trial.x.tolist(),relaxed_full_sse_upper=float(np.nextafter(float(cost),np.inf))))
finish(folder,[min(pool)[1]],dict(equalities=[5]*5,objective=2,lower_bound_minor=5),lower)
from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent))
from common import *
from scipy.optimize import minimize
def design(z):
    return np.column_stack([z[1:-1],z[:-2],z[1:-1]*z[:-2]])
def constraints(v):
    return v[2:10]-design(v[:10])@v[10:]
def jac(v):
    z=v[:10]
    a,b,d=v[10:]
    k=np.arange(8)
    m=np.zeros((8,13))
    m[k,k]=-b-d*z[1:-1]
    m[k,k+1]=-a-d*z[:-2]
    m[k,k+2]=1
    m[:,10:]=-design(z)
    return m
rng=np.random.default_rng(73)
pool=[]
for k in range(20):
    z=y+rng.normal(0,k/70,10)
    initial=np.r_[z,np.linalg.lstsq(design(z),z[2:],rcond=None)[0]]
    fit=minimize(lambda v:np.sum((v[:10]-y)**2),initial,jac=lambda v:np.r_[2*(v[:10]-y),np.zeros(3)],constraints=[dict(type='eq',fun=constraints,jac=jac)],method='SLSQP',options=dict(ftol=1e-13,maxiter=600))
    q=np.r_[fit.x[10:],fit.x[:2]]
    with np.errstate(over='ignore',invalid='ignore'):
        cost=np.sum((simulate(q)-y)**2)
    if np.isfinite(cost):pool.append((float(cost),q.tolist()))
    print(k,fit.status,float(cost),flush=True)
finish(folder,[min(pool)[1]],dict(equalities=[3]*8,objective=2))
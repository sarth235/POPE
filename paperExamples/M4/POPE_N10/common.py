import json,sys,time,hashlib,itertools
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import scipy
from scipy.io import loadmat
from scipy.optimize import minimize, least_squares
ROOT=Path(__file__).resolve().parent
IN=ROOT/'input'
y=loadmat(IN/'datasets.mat',variable_names=['N10_snr0'])['N10_snr0'].ravel()
Y=list(map(F,y))
policy=json.loads((IN/'numerical_tolerances.json').read_text(encoding='utf8'))
T=F(str(policy['objective_gap_atol']))+F(str(policy['objective_gap_rtol']))*sum(v*v for v in Y)
def dump(path,obj):
    path.write_text(json.dumps(obj,indent=2,allow_nan=False),encoding='utf8')
def C(q):
    return np.array([np.pad(q,(i,5-i)) for i in range(6)])
def project(q):
    A=C(q)
    w=np.linalg.solve(A@A.T,A@y)
    e=A.T@w
    return e@e,2*np.correlate(y-e,w,'valid'),y-e,w
def candidate():
    rng=np.random.default_rng(231)
    best=None
    for j in range(5):
        idx=np.arange(5)!=j
        def obj(x):
            q=np.insert(x,j,1.)
            f,g,*_=project(q)
            return f,g[idx]
        for x in [np.zeros(4),*rng.normal(size=(5,4))]:
            opt=minimize(obj,x,jac=True,method='BFGS',options={'gtol':1e-11})
            q=np.insert(opt.x,j,1.)
            if abs(q[4])<1e-12:continue
            cost,_,z,_=project(q)
            if best is None or cost<best[0]:best=(cost,q,z)
    return -best[1][3::-1]/best[1][4],best[2][:4]
def witness(a,z0):
    a=list(map(F,a));z=list(map(F,z0))
    for i in range(6): z.append(sum(t*s for t,s in zip(a,z[i:i+4][::-1])))
    u=sum((v-m)**2 for v,m in zip(z,Y))
    return dict(a=list(map(str,a)),z=list(map(str,z)),U=str(u),half_SSE=float(u/2),full_SSE=float(u))
def data(i):
    return ROOT/f'iteration_{i:02}'


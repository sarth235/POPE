from pathlib import Path
import json, sys, itertools, math
from fractions import Fraction as F
import numpy as np
from scipy.io import loadmat
from scipy.optimize import minimize
ROOT=Path(__file__).resolve().parent
y=loadmat(ROOT/'datasets.mat')['N10_snr0'].ravel()
Y=list(map(F,y)); S=sum(t*t for t in Y)
policy=json.loads((ROOT/'numerical_tolerances.json').read_text())
T=F(str(policy['objective_gap_atol']))+F(str(policy['objective_gap_rtol']))*S
def save(p,x):
    Path(p).write_text(json.dumps(x,indent=2),encoding='utf-8')
def words():
    for w in itertools.product(range(2),repeat=8):
        yield (0,)+w
def powers(w):
    q=np.r_[0,np.cumsum(w)]
    return np.c_[np.arange(10)-q,q]
def signs(e,i,j):
    return i**e[:,0]*j**e[:,1]
def witness(w,r,s):
    r,s=F(r),F(s); v=[F(1)]
    for b in w:v.append(v[-1]*(s if b else r))
    c=sum(t*u for t,u in zip(Y,v))/sum(u*u for u in v)
    return dict(word=list(w),r=str(r),s=str(s),c=str(c))
def cost(w):
    r,s,c=map(F,[w['r'],w['s'],w['c']]);z=[c]
    for b in w['word']:z.append(z[-1]*(s if b else r))
    a,b=-r-s,r*s
    res=[v*v+a*u*v+b*u*u for u,v in zip(z,z[1:])]
    assert not any(res)
    return sum((u-v)**2 for u,v in zip(z,Y)),z,a,b
def grid_candidate():
    axis=np.array([-10,-4,-2,-1,-.4,0,.4,1,2,4,10])
    grid=np.array(list(itertools.product(axis,repeat=2))).T
    seeds=[]
    for w in words():
        e=powers(w); h=e@grid; v=np.exp(h-h.max(axis=0))
        for i,j in itertools.product([-1,1],repeat=2):
            sy=y*signs(e,i,j)
            gain=(sy@v)**2/(v*v).sum(axis=0)
            k=np.argmax(gain); seeds.append((-gain[k],w,i,j,grid[:,k]))
    best=None
    for _,w,i,j,x in sorted(seeds,key=lambda t:t[0])[:20]:
        e=powers(w); sy=y*signs(e,i,j)
        def fun(p):
            h=e@p;v=np.exp(h-h.max());return -(sy@v)**2/(v@v)
        opt=minimize(fun,x,method='Nelder-Mead',options={'xatol':1e-11,'fatol':1e-16})
        p=np.clip(opt.x,-350,350)
        w0=witness(w,float(i*np.exp(p[0])),float(j*np.exp(p[1])))
        J=cost(w0)[0]
        if best is None or J<best[0]:best=J,w0
    return best
def check(w,L):
    U,z,a,b=cost(w)
    return dict(candidate=w,trajectory=[float(t) for t in z],a=float(a),b=float(b),full_SSE=float(U),half_SSE=float(U/2),exact_U=str(U),exact_L=str(L),scale=float(S),gap=float(U-L),threshold=float(T),policy_id=policy['policy_id'],raw_residuals=[0]*9,residual_scales=[float(v*v+abs(a*u*v)+abs(b*u*u)) for u,v in zip(z,z[1:])],exact_feasible=True)


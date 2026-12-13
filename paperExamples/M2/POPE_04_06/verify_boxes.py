from pathlib import Path
import sys,itertools
from fractions import Fraction as F
from common import *
from dual import chart,SIGNS
folder=Path(sys.argv[1])
records=json.loads((folder/'boxes.json').read_text(encoding='utf-8'))
metadata=json.loads((folder/'bound.json').read_text(encoding='utf-8'))
target=metadata['lower']
def exact_basis(extra):
    z=np.eye(11,dtype=int).astype(object)[:10]
    z[:,-1]=list(map(F,y));one=np.array([0]*10+[1],dtype=object)
    def mul(a,b):return (np.outer(a,b)+np.outer(b,a))*F(1,2)
    def lin(a):return mul(a,one)
    zero=mul(one,one)*0
    mats=[]
    for k in range(8):
        x,w,t=z[k:k+3];mats.append([lin(t),-lin(w),-lin(x),-mul(x,w)])
    if extra:
        for k in range(7):
            x,w,t,u=z[k:k+4]
            mats.append([mul(t,t)-mul(x,u),mul(x,t)-mul(t,w),mul(x,w)-mul(t,x),zero])
    return np.array(mats,dtype=object)
A=exact_basis(len(records[0][3])>8);mat=np.array(A,dtype=float)
err=max(abs(F(float(t))-s) for t,s in zip(mat.flat,A.flat))
assert err<F(1,10**14)
I=np.eye(11);I[-1,-1]=-target
from exact_psd import ExactPencil
exact=ExactPencil(A,target)
leaves={}; slow=0
for j,loc,w,lam in records:
    key=(j,*loc,w)
    assert key not in leaves
    leaves[key]=True
    v=np.array(lam); ps=np.stack([chart(j,np.array(loc)+w*s) for s in SIGNS])
    coeff=np.einsum('i,ipab->pab',v,mat)
    allM=I+np.einsum('vp,pab->vab',ps,coeff)
    # Absolute element error: at most 15-term dot, 4-term dot and one addition.
    # Factor 100u exceeds the rounded product/add accumulation bound; include basis error.
    scale=1+4*np.sum(abs(v))*(1+np.max(abs(mat)))
    elemerr=100*np.finfo(float).eps*scale+4*np.sum(abs(v))*1e-14
    shift=30*elemerr+1e-13
    prepared=None
    for p,M in zip(ps,allM):
        try:
            C=np.linalg.cholesky(M-shift*np.eye(11))
            delta=np.max(abs(M-C@C.T-shift*np.eye(11)))
            rr=delta+30*np.finfo(float).eps*(1+np.max(abs(M))+11*np.max(abs(C))**2)
            assert 11*(rr+elemerr)<shift
        except (np.linalg.LinAlgError,AssertionError):
            slow+=1
            if prepared is None:prepared=exact.prepare(v)
            assert exact.check(prepared,p)
    if len(leaves)%10000==0:print("verified leaves",len(leaves),"exact fallbacks",slow,flush=True)
def visit(j,c,w):
    k=(j,*c,w)
    if k in leaves:del leaves[k];return
    assert w>=minwidth
    for s in SIGNS:visit(j,c+w*s/2,w/2)
minwidth=min(row[2] for row in records)
for j in range(4):visit(j,np.zeros(3),1.)
assert not leaves
print('Certified boxes',len(records),'exact matrix fallbacks',slow,flush=True)
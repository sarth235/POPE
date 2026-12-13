import numpy as np,itertools
from common import y
def coefficients(extra=False):
    # Homogeneous quadratic matrices act on [e0,...,e9,1], with z=y+e.
    I=np.eye(11)
    z=I[:10].copy(); z[:,-1]=y
    one=I[-1]
    def mul(a,b):return (np.outer(a,b)+np.outer(b,a))/2
    def linear(a):return mul(one,a)
    mats=[]
    for k in range(8):
        x,w,t=z[k:k+3]
        mats.append([linear(t),-linear(w),-linear(x),-mul(x,w)])
    return np.array(mats)
def eigen_bound(pencil,lam):
    A=np.eye(11);A[-1,-1]=0
    A+=np.einsum('i,ijk->jk',lam,pencil)
    return A
def cheap(pencil):
    c=pencil[:,-1,-1];B=2*pencil[:,:10,-1]
    return np.linalg.solve(B@B.T+.06*np.eye(len(c)),2*c)
def lower(M):
    try:
        L=np.linalg.cholesky(M[:10,:10])
        s=np.linalg.solve(L,M[:10,-1])
        return M[-1,-1]-s@s
    except np.linalg.LinAlgError:return -np.inf
def chart(j,vec):
    p=np.ones(4);p[np.arange(4)!=j]=vec
    return p
SIGNS=np.array(list(itertools.product([-1.,1.],repeat=3)))
def cover_weak(target, mats):
    # Exact confirmation runs independently on a dyadic subdivision record.
    leaves=[]
    def rec(j,loc,w):
        p=chart(j,loc)
        pencil=np.einsum('ipab,p->iab',mats,p)
        v=cheap(pencil)
        corners=[np.einsum('ipab,p->iab',mats,chart(j,loc+w*s)) for s in SIGNS]
        for fac in [1,.5,.25,.125,.0625,.03125]:
            lam=fac*v
            if all(lower(eigen_bound(c,lam))>target+1e-8 for c in corners):
                leaves.append([j,loc.tolist(),w,lam.tolist()]);return
        if w<=2**-12:raise RuntimeError('center relaxation or separating multiplier failed',j,loc)
        for s in SIGNS:rec(j,loc+w*s/2,w/2)
    for j in range(4):rec(j,np.zeros(3),1.)
    return leaves
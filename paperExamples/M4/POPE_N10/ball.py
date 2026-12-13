from common import *
from math import lcm
def exclude(d,L):
    denom=lcm(*(t.denominator for t in Y))
    yy=np.array([int(t*denom) for t in Y],dtype=object)
    R=L.numerator*denom**2;D=L.denominator
    signs=list(itertools.product([-1,1],repeat=4))
    stack=np.array([np.diag(s+(1,)) for s in signs],dtype=np.int64)*(2**46)
    levels=[]
    while len(stack):
        next_level=[]
        for n in range(0,len(stack),1024):
            V=stack[n:n+1024]
            q=V.mean(axis=1)*2**-46
            A=np.zeros((len(q),6,10))
            for i in range(6):A[:,i,i:i+5]=q
            w=np.linalg.solve(A@A.transpose(0,2,1),(A@y)[...,None])[...,0]
            w=np.rint(w/np.max(abs(w),axis=1)[:,None]*2**44).astype(np.int64).astype(object)
            # Each column group tests all five vertices, arbitrary scaling cancels.
            E=np.zeros((len(q),5,10),dtype=object);Vobj=V.astype(object)
            for t in range(5):E[:,:,t:t+6]+=Vobj[:,:,t,None]*w[:,None,:]
            dot=E@yy
            ok=(dot>0)&(D*dot**2>=R*np.sum(E*E,axis=2))
            bad=V[~ok.all(axis=1)]
            if not len(bad):continue
            nr=np.arange(len(bad))
            dif=bad[:,:,None,:].astype(float)-bad[:,None,:,:]
            edge=np.argmax((dif**2).sum(axis=3).reshape(-1,25),axis=1)
            i,j=np.divmod(edge,5)
            sums=bad[nr,i]+bad[nr,j]
            assert not np.any(sums%2)
            mid=sums//2
            for k in [i,j]:
                child=bad.copy();child[nr,k]=mid;next_level.append(child)
        levels.append(len(stack))
        if not next_level:break
        stack=np.concatenate(next_level)
    dump(d/'ball_cover.json',levels)

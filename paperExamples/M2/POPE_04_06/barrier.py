from strong import *
def barrier(pen,seed,goal):
    lam=seed.copy()
    if not np.isfinite(lower(eigen_bound(pen,lam))):lam*=0
    best=lam.copy(); bv=lower(eigen_bound(pen,lam))
    for mu in [.025,.003,3e-4,2e-5,1e-6,3e-8,1e-9,1e-11,1e-13]:
        for k in range(35):
            M=eigen_bound(pen,lam);H=M[:10,:10]
            inv=np.linalg.inv(H);x=np.r_[-inv@M[:10,-1],1.]
            vx=pen@x;J=vx[:,:10];v=x@M@x
            if v>bv:bv=v;best=lam.copy()
            if bv>goal:return best,bv
            W=inv@pen[:,:10,:10]
            reg=mu*1e-5
            g=vx@x+mu*np.trace(W,axis1=1,axis2=2)-reg*lam
            cur=2*J@inv@J.T+mu*np.einsum('iab,jba->ij',W,W)+reg*np.eye(len(lam))
            try:d=np.linalg.solve(cur,g)
            except np.linalg.LinAlgError:break
            slope=d@g
            if slope<max(1e-16,mu*2e-4):break
            obj=v+mu*np.linalg.slogdet(H)[1]-.5*reg*(lam@lam)
            for s in range(48):
                alpha=2.**(-s);trial=lam+alpha*d
                T=eigen_bound(pen,trial);lb=lower(T)
                tv=lb+mu*np.linalg.slogdet(T[:10,:10])[1]-.5*reg*(trial@trial)
                if tv>=obj+.025*alpha*slope:break
            else:break
            lam=trial
    return best,bv
if __name__=='__main__':
    A=basis(); p=[1,-.337252164,.75517988,-1.65694157];pen=np.einsum('ipab,p->iab',A,p)
    l,v=barrier(pen,np.zeros(15),.55);print(v,np.linalg.eigvalsh(eigen_bound(pen,l)[:10,:10]),l)
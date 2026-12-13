from strong import *
def separate(P,goal,seed=None):
    n=len(P); T=np.eye(11);T[-1,-1]=-goal
    D=np.concatenate([P,[-np.eye(11)]])
    v=np.zeros(n+1)
    if seed is not None:v[:n]=seed
    def mat(v):return T+np.einsum('i,ijk->jk',v,D)
    v[-1]=np.linalg.eigvalsh(mat(v))[0]-.2
    best=v[:n].copy();margin=v[-1]
    for mu in [.055,.008,.001,1e-4,1e-5,1e-6,1e-8,1e-10,1e-12,1e-14]:
        reg=max(mu*1e-5,1e-15)
        for k in range(28):
            H=mat(v);W=np.linalg.solve(H[None,:,:],D)
            g=mu*np.trace(W,axis1=1,axis2=2)-reg*v
            g[-1]+=1
            C=mu*np.einsum('iab,jba->ij',W,W)+reg*np.eye(n+1)
            try:d=np.linalg.solve(C,g)
            except np.linalg.LinAlgError:break
            slope=d@g
            if slope<max(mu*.001,1e-17):break
            obj=v[-1]+mu*np.linalg.slogdet(H)[1]-.5*reg*(v@v)
            for j in range(50):
                alpha=2.**(-j);u=v+alpha*d;h=mat(u)
                try:np.linalg.cholesky(h)
                except np.linalg.LinAlgError:continue
                val=u[-1]+mu*np.linalg.slogdet(h)[1]-.5*reg*(u@u)
                if val>=obj+.02*alpha*slope:break
            else:break
            v=u
        m=np.linalg.eigvalsh(mat(v))[0]+v[-1]
        if m>margin:margin=m;best=v[:n].copy()
        if margin>.015 or (0<margin and 11*mu<.025*margin):break
    return best,margin
if __name__=='__main__':
    for p in [[-.0916748,-.390652,-.31302,1],[-.603521,.2035,-.45577,1],[1,-.964,-.987,-.982]]:
        P=np.einsum('ipab,p->iab',basis(),p);l,v=separate(P,.545948078);print(p,v,np.linalg.norm(l),flush=True)
from dual import *
from scipy.linalg import solve
def basis():
    mats=list(coefficients())
    Z=np.eye(11)[:10].copy();Z[:,-1]=y
    def mul(u,v):return (np.outer(u,v)+np.outer(v,u))/2
    for k in range(7):
        x,w,t,u=Z[k:k+4]
        mats.append([mul(t,t)-mul(x,u),mul(x,t)-mul(t,w),mul(x,w)-mul(t,x),np.zeros((11,11))])
    return np.array(mats)
def optimize(pen,seed,goal):
    # Maximize a concave quadratic Lagrangian lower bound, retaining PD curvature.
    lam=seed.copy()
    mat=eigen_bound(pen,lam)
    if lower(mat)==-np.inf:lam*=0
    best=-np.inf
    for step in range(65):
        mat=eigen_bound(pen,lam)
        H=mat[:10,:10]
        x=np.r_[np.linalg.solve(H,-mat[:10,-1]),1.]
        val=x@mat@x
        if val>goal:break
        g=(pen@x)@x
        J=(pen@x)[:,:10]
        curvature=2*J@np.linalg.solve(H,J.T)
        # Redundancy is common; regularize the Newton system, reduce as converged.
        reg=max(1e-10,min(.025,np.linalg.norm(g)*.012))
        direction=np.linalg.solve(curvature+np.eye(len(lam))*reg,g)
        slope=g@direction
        alpha=1.
        for k in range(45):
            trial=lam+alpha*direction
            new=lower(eigen_bound(pen,trial))
            if new>val+.02*alpha*slope:break
            alpha*=.5
        else:break
        lam=trial
        if new-val<1e-15:break
    return lam,lower(eigen_bound(pen,lam))
if __name__=='__main__':
    A=basis()
    for p in [[1,-.337252164,.75517988,-1.65694157],[0,0,0,1],[0,1,1,0],[0,1,0,0],[1,0,1,0]]:
        pen=np.einsum('ipab,p->iab',A,p)
        l,v=optimize(pen,np.zeros(15),1.5);print(p,v,flush=True)
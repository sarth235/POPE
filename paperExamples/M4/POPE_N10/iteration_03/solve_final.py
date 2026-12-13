import sys
from pathlib import Path
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent))
from common import *
from verify import verify
from scipy.linalg import qr
def hankel(z):return np.lib.stride_tricks.sliding_window_view(z,5)
def search():
    rng=np.random.default_rng(857)
    best=None
    for start in [y,*[y+rng.normal(scale=.4,size=10) for _ in range(12)]]:
        pivot=qr(hankel(start)[:,:4].T,pivoting=True)[2][:4].tolist()
        rows=[pivot+[k] for k in range(6) if k not in pivot]
        def constraints(z):return np.linalg.det(hankel(z)[rows])
        sol=minimize(lambda z:np.sum((z-y)**2),start,jac=lambda z:2*(z-y),constraints=[dict(type='eq',fun=constraints)],method='SLSQP',options={'ftol':1e-14,'maxiter':600})
        H=hankel(sol.x)
        coef=np.linalg.lstsq(H[:,:4],H[:,4],rcond=None)[0]
        obj=witness(coef[::-1],sol.x[:4])
        if best is None or F(obj['U'])<F(best['U']):best=obj
    return best
obj=search()
L=((F(obj['U'])-T*F(95,100))*2**48)//1
obj.update(L=str(F(L,2**48)),proof='ball')
dump(d/'candidate.json',obj)
verify(d)

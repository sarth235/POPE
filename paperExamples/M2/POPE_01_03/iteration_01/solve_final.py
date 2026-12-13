from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent))
from common import *
from scipy.optimize import least_squares
rng=np.random.default_rng(71)
pool=[]
for i in range(24):
    start=np.r_[rng.uniform(-1,1,3),y[:2]+rng.normal(0,.18,2)]
    fit=least_squares(lambda q:simulate(q)-y,start,jac='cs',max_nfev=450,ftol=1e-13,xtol=1e-13,gtol=1e-12)
    pool.append((float(fit.fun@fit.fun),fit.x.tolist()))
    print(i,fit.status,pool[-1][0],flush=True)
finish(folder,[min(pool)[1]],dict(objective=218,trajectory=[1,1,3,5,9,15,25,41,67,109]))

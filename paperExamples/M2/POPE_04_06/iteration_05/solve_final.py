from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent))
from common import *
from dual import *
from scipy.optimize import least_squares
from fractions import Fraction as F
q=least_squares(lambda v:simulate(v)-y,[-.2,.8,-1.5,.2,.8],jac='cs',xtol=1e-14,gtol=1e-14,ftol=1e-14).x
a,b,d=q[:3];z=simulate(q);G=np.zeros((8,10));k=np.arange(8)
G[k,k+2]=1;G[k,k+1]=-a-d*z[:-2];G[k,k]=-b-d*z[1:-1]
lam=np.linalg.lstsq(G.T,2*(y-z),rcond=None)[0]
H=np.eye(10);H[k,k+1]=-d*lam/2;H[k+1,k]=H[k,k+1]
v=np.linalg.eigh(H)[1][:,0]
def relaxed(t):
    A,B,D,X,W=map(F,q)
    means=[X,W]
    V=list(map(F,v))
    for k in range(8):
        x,w=means[-2:]
        means.append(A*w+B*x+D*(x*w+t*V[k]*V[k+1]))
    return sum((m-F(yi))**2+t*vi**2 for m,yi,vi in zip(means,y,V))
value,t=min((relaxed(F(1,2**j)),j) for j in range(6,26))
target=.0625
leaves=cover_weak(target,coefficients())
save(folder/'boxes.json',leaves)
save(folder/'bound.json',dict(lower=target,leaves=len(leaves),relaxation_upper=float(np.nextafter(float(value),np.inf)),covariance_direction=v.tolist(),weight_power=t,q=q.tolist()))
subprocess.run([sys.executable,str(ROOT/'verify_boxes.py'),str(folder)],check=True)
finish(folder,[q.tolist()],dict(recurrences=[1]*8,normalization=1,objective=1,matrix_order=11,joint_chart_degree=2),target)
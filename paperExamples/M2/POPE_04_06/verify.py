from fractions import Fraction as F
from common import *
folder=Path(sys.argv[1])
rows=[]
policy=json.loads((ROOT/'numerical_tolerances.json').read_text(encoding='utf-8'))
for q in json.loads((folder/'candidates.json').read_text(encoding='utf-8')):
    a,b,d,x,w=map(F,q)
    z=[x,w]
    for k in range(8):
        z.append(a*z[-1]+b*z[-2]+d*z[-2]*z[-1])
    residual=[z[k+2]-a*z[k+1]-b*z[k]-d*z[k]*z[k+1] for k in range(8)]
    assert all(v==0 for v in residual)
    scales=[float(abs(z[k+2])+abs(a*z[k+1])+abs(b*z[k])+abs(d*z[k]*z[k+1])) for k in range(8)]
    cost=sum((v-F(float(obs)))**2 for v,obs in zip(z,y))
    upper=float(cost)
    if F(upper)<cost:
        upper=float(np.nextafter(upper,np.inf))
    rows.append(dict(q=q,trajectory=list(map(float,z)),sse=float(cost),half_sse=float(cost/2),upper=upper,exact_feasible=True,residuals=[0]*8,scales=scales))
save(folder/'candidate_costs.json',rows)

from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent))
from common import *
w=json.loads((folder/'witness.json').read_text(encoding='utf-8'))
y=measurements()
z=list(map(Q,w['z']))
p=list(map(Q,w['t_polynomial_ascending']))
lo,hi=map(Q,w['interval'])
def ev(t):
    return sum(c*t**i for i,c in enumerate(p))
assert len(p)==4 and p[3]>0 and p[2]==0 and p[1]>0
assert lo<=hi and ev(lo)<=0<=ev(hi)
a=w['a_polynomials_ascending']
assert len(a)==4 and all(1<=len(v)<=4 for v in a)
# Coefficients of sum_i a_i(t) z_(4-i) - z5, equated exactly to P(t).
res=[-z[4],Q(0),Q(0),Q(0)]
for coefs,history in zip(a,reversed(z[:4])):
    for k,c in enumerate(coefs):
        res[k]+=Q(c)*history
assert res==p and z==y
policy=json.loads((ROOT/'numerical_tolerances.json').read_text(encoding='utf-8'),parse_float=Q)
energy=sum(x*x for x in y)
rad=max(abs(lo),abs(hi))
bound=abs(z[4])+sum(abs(hist)*sum(abs(Q(c))*rad**k for k,c in enumerate(row)) for row,hist in zip(a,reversed(z[:4])))
save(folder/'candidate_costs.json',dict(full_SSE=0,half_SSE=0,residual=0,feasible=True,scale=energy,constraint_scale_upper=bound,feasibility_threshold_lower=policy['feasibility_atol'],L=0,U=0,gap=0,objective_threshold=policy['objective_gap_atol']+energy*policy['objective_gap_rtol'],policy=policy,uncertainty=0,exact_zero_proof=True,complete_system_proof=False,interval_signs=[str(ev(lo)),str(ev(hi))]))
print('Unique real root isolated; original residual polynomial vanishes there, z=y exactly.')


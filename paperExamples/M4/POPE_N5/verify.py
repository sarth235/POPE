from common import *
import sys
folder=Path(sys.argv[1])
w=json.loads((folder/'witness.json').read_text(encoding='utf-8'))
y=measurements()
a=list(map(Q,w['a']))
z=list(map(Q,w['z']))
assert len(a)==4 and len(z)==5
terms=[a[i]*z[3-i] for i in range(4)]
g=z[4]-sum(terms)
sse=sum((u-v)**2 for u,v in zip(y,z))
scale=sum(t*t for t in y)
policy=json.loads((ROOT/'numerical_tolerances.json').read_text(encoding='utf-8'),parse_float=Q)
threshold=policy['objective_gap_atol']+policy['objective_gap_rtol']*scale
b=abs(z[4])+sum(map(abs,terms))
assert g==0 and sse==0
save(folder/'candidate_costs.json',dict(full_SSE=sse,half_SSE=sse/2,residual=g,feasible=True,scale=scale,constraint_scale=b,feasibility_threshold=policy['feasibility_atol']+policy['feasibility_rtol']*b,L=0,U=0,gap=0,objective_threshold=threshold,policy=policy,uncertainty=0,exact_zero_proof=True,complete_system_proof=False))
print('Exact original recurrence and zero full SSE verified.')


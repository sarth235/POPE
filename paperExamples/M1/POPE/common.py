from fractions import Fraction as F
from pathlib import Path
import json, sys, subprocess
ROOT=Path(__file__).resolve().parent
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def save(p,obj): p.write_text(json.dumps(obj,default=str,indent=2),encoding='utf-8')
P=read(ROOT/'model.json')['y']
D=[1,0,1,0,1,0,1]
S=sum(v*v for v in P)
policy=read(ROOT/'numerical_tolerances.json')
T=F(str(policy['objective_gap_atol']))+S*F(str(policy['objective_gap_rtol']))
def val(p,x):
    v=0
    for c in reversed(p): v=v*x+c
    return v
def mul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return r
def sub(p,q):
    r=[(p[i] if i<len(p) else 0)-(q[i] if i<len(q) else 0) for i in range(max(len(p),len(q)))]
    while len(r)>1 and r[-1]==0: r.pop()
    return r
def der(p): return [i*c for i,c in enumerate(p) if i]
def cost(a): return S-val(P,a)**2/val(D,a)
def finish(d,a,L,proof):
    b=val(P,a)/val(D,a)
    save(d/'certificate.json',dict(a=a,b=b,z=[b*a**i for i in range(4)],L=L,U=cost(a),proof=proof))
    subprocess.run([sys.executable,str(d/'verify.py')],check=True)
    print(float(a),float(b),float(cost(a)),float(cost(a)/2),float(cost(a)-L))
def verify(d,check):
    c=read(d/'certificate.json')
    a,b,L,U=[F(c[k]) for k in ('a','b','L','U')]
    z=list(map(F,c['z']))
    residual=[z[i+1]-a*z[i] for i in range(3)]
    assert z[0]==b and not any(residual) and sum((v-w)**2 for v,w in zip(z,P))==U
    check(c['proof'],a,L,U)
    assert 0<=U-L<=T
    save(d/'candidate_costs.json',dict(a=a,b=b,trajectory=z,feasible=True,residual=residual,scales=[abs(z[i+1])+abs(a*z[i]) for i in range(3)],S=S,full_SSE=U,half_SSE=U/2,L=L,U=U,gap=U-L,threshold=T,policy=policy))

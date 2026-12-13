import json, sys, time, subprocess, hashlib
from pathlib import Path
import numpy as np
import scipy
from scipy.io import loadmat
ROOT = Path(__file__).resolve().parent
y = loadmat(ROOT/'datasets.mat')['N10_snr0'].ravel()
def save(path, value):
    path.write_text(json.dumps(value,indent=2,allow_nan=False),encoding='utf-8')
def simulate(q):
    a,b,d,x,w = q
    z = [x,w]
    for k in range(8):
        z.append(a*z[-1]+b*z[-2]+d*z[-1]*z[-2])
    return np.asarray(z)
def finish(folder, candidates, degree, lower=0.0):
    save(folder/'candidates.json',candidates)
    subprocess.run([sys.executable,str(ROOT/'verify.py'),str(folder)],check=True)
    costs=json.loads((folder/'candidate_costs.json').read_text(encoding='utf-8'))
    best=min(costs,key=lambda c:c['upper'])
    policy=json.loads((ROOT/'numerical_tolerances.json').read_text(encoding='utf-8'))
    threshold=policy['objective_gap_atol']+policy['objective_gap_rtol']*float(y@y)
    result=dict(best=best,lower=lower,gap=best['upper']-lower,threshold=threshold,scale=float(y@y),policy=policy,status='Not certain',degree=degree,real_witnesses=len(costs),complex_roots_found=0,total_stationary='unknown',versions=[sys.version,np.__version__,scipy.__version__])
    save(folder/'result.json',result)
    print('best half-SSE',best['half_sse'],'lower bound',lower,flush=True)
if __name__=='__main__':
    folder=ROOT/sys.argv[1]
    cmd=[sys.executable,str(folder/'solve_final.py')]
    start=time.perf_counter()
    with (folder/'stdout.log').open('w',encoding='utf-8') as out,(folder/'stderr.log').open('w',encoding='utf-8') as err:
        run=subprocess.run(cmd,stdout=out,stderr=err)
    save(folder/'execution.json',dict(command=cmd,exit_status=run.returncode,solve_final_seconds=time.perf_counter()-start))
    sys.exit(run.returncode)

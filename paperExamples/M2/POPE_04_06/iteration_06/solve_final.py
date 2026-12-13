from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent))
from common import *
from barrier import *
from margin import separate
from scipy.optimize import least_squares
A=basis()
q=least_squares(lambda q:simulate(q)-y,[-.4,.9,-1.8,.1,.85],jac='cs',ftol=1e-14,gtol=1e-14,xtol=1e-14).x
save(folder/'candidates.json',[q.tolist()])
subprocess.run([sys.executable,str(ROOT/'verify.py'),str(folder)],check=True)
U=json.loads((folder/'candidate_costs.json').read_text(encoding='utf-8'))[0]['upper']
target=U-4.95e-10
I=np.eye(11);I[-1,-1]=-target
eye=np.eye(11)
def valid(j,loc,w,lam):
    C=np.einsum('i,ipab->pab',lam,A)
    pars=np.ones((8,4))
    pars[:,np.arange(4)!=j]=loc+w*SIGNS
    mats=np.einsum('vp,pab->vab',pars,C)+I-2e-14*eye
    try:np.linalg.cholesky(mats);return True
    except np.linalg.LinAlgError:return False
storefile=folder/'margin_tree.jsonl'
def walk():
    saved={}
    leaves=[];count=0
    with storefile.open('w',encoding='utf-8',buffering=1) as log:
        def rec(j,c,w,past):
            nonlocal count
            key=(j,*c,w)
            if key in saved:
                leaves.append(saved[key]);return
            pen=np.einsum('ipab,p->iab',A,chart(j,c))
            lam=past
            if not valid(j,c,w,lam):
                lam,v=barrier(pen,np.zeros(15),target+max(1e-7,min(1.,4*w)))
                for scale in [.75,.5,.9,.97,.99,.999,.99999]:
                    if valid(j,c,w,scale*lam):
                        lam=scale*lam;break
                if not valid(j,c,w,lam):
                    if w<=.5:
                        robust,margin=separate(pen,target)
                        if valid(j,c,w,robust):
                            row=[j,c.tolist(),w,robust.tolist()]
                            leaves.append(row);log.write(json.dumps(row)+chr(10));count+=1
                            return
                        if margin>0:lam=robust
                    if v<target-5e-8 and w<.001 and margin < -1e-8:
                        save(folder/'uncovered.json',dict(chart=j,center=c.tolist(),w=w,v=v,lam=lam.tolist()))
                        raise RuntimeError('Fixed-center relaxation below target; investigate',j,c,v)
                    if w<2**-35:raise RuntimeError('Precision obstacle')
                    for s in SIGNS:rec(j,c+w*s/2,w/2,lam)
                    return
            row=[j,c.tolist(),w,lam.tolist()]
            leaves.append(row);log.write(json.dumps(row)+'\n');count+=1
            if count%1000==0:print('covered',count,'chart',j,'width',w,flush=True)
        for j in range(4):
            rec(j,np.zeros(3),1.,np.zeros(15));print('finished chart',j,len(leaves),flush=True)
    return leaves
leaves=walk()
save(folder/'boxes.json',leaves)
save(folder/'bound.json',dict(lower=target,leaves=len(leaves)))
subprocess.run([sys.executable,str(ROOT/'verify_boxes.py'),str(folder)],check=True)
finish(folder,[q.tolist()],dict(recurrences=[1]*15,normalization=1,objective=1,matrix_order=11,joint_chart_degree=2),target)
res=json.loads((folder/'result.json').read_text(encoding='utf-8'));assert res['gap']<=res['threshold']
res['status']='Global within numerical tolerance';save(folder/'result.json',res)
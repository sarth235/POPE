import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import *
from functools import lru_cache
K=1<<60
def up(n,d):return -((-n)//d)
@lru_cache(150000)
def power(x,i):
    if i==0:return K,K
    q=x**i;den=K**(i-1)
    return q//den,up(q,den)
def mono(x,t,i,j):
    if i<0 or j<0:return 0,0
    a,b=power(x,i);c,d=power(t,j)
    return a*c//K,up(b*d,K)
def ranges(e,x,t):
    return [mono(x,t,i,j) for i,j in e]
def dots(d,lo,hi):
    return (sum(a*(l if a>=0 else h) for a,l,h in zip(d,lo,hi)),sum(a*(h if a>=0 else l) for a,l,h in zip(d,lo,hi)))
def cover(e,sg,yint,lower,box,stats):
    x,X,t,H=box;m=(x+X)//2;n=(t+H)//2
    low=[u for u,v in ranges(e,x,t)]
    high=[v for u,v in ranges(e,X,H)]
    center=ranges(e,m,n)
    v=np.array([s*(u/K) for s,(u,_) in zip(sg,center)])
    c=(y@v)/(v@v)
    d=[round(float(a)*K) for a in y-c*v]
    dual=sum(2*a*b-a*a for a,b in zip(d,yint))
    ds=[a*s for a,s in zip(d,sg)]
    def maxabs(bounds):return max(map(abs,bounds))
    raw=maxabs(dots(ds,low,high))
    def ok(err):return dual-4*err>=lower
    if ok(raw):stats[0]+=1;return
    err=maxabs(dots(ds,[a for a,b in center],[b for a,b in center]))
    dx=X-m;dt=H-n
    for di,dj,step in ((1,0,dx),(0,1,dt)):
        rc=[mono(m,n,i-di,j-dj) for i,j in e]
        coef=[a*(i if di else j) for a,(i,j) in zip(ds,e)]
        err+=up(maxabs(dots(coef,[u for u,v in rc],[v for u,v in rc]))*step,K)
    for di,dj,step in ((2,0,dx*dx),(1,1,2*dx*dt),(0,2,dt*dt)):
        hess=0
        for a,(i,j) in zip(ds,e):
            fac=i*(i-1) if di==2 else j*(j-1) if dj==2 else i*j
            if fac:hess+=abs(a)*fac*mono(X,H,i-di,j-dj)[1]
        err+=up(hess*step,2*K*K)
    if ok(err):stats[1]+=1;return
    if dx>=dt and any(i for i,j in e) or not any(j for i,j in e):
        assert x<m<X
        sides=((x,m,t,H),(m,X,t,H))
    else:
        assert t<n<H
        sides=((x,X,t,n),(x,X,n,H))
    for side in sides:cover(e,sg,yint,lower,side,stats)
def charts(e):
    e=e-e.min(axis=0)
    if np.any(np.all(e==0,axis=1)):
        yield [tuple(map(int,p)) for p in e]
    else:
        i,j=e.T
        yield from charts(np.c_[i+j,j]);yield from charts(np.c_[i,i+j])
def verify(w,L):
    J=cost(w)[0];assert 0<=J-L<=T and all((2-abs(v))**2>J and abs(v)<2 for v in Y)
    assert all((v*K).denominator==1 for v in Y)
    yi=[int(v*K) for v in Y];lower=math.ceil(L*K*K)
    stats=[0,0];degree={}
    for idx,word in enumerate(words()):
        e=powers(word);degs=[]
        for ax in itertools.product([-1,1],repeat=2):
            for E in charts(e*ax):
                degs.append(2+2*max(i+j for i,j in E))
                for i,j in itertools.product([-1,1],repeat=2):
                    cover(E,list(map(int,signs(e,i,j))),yi,lower,(0,K,0,K),stats)
        degree[str(idx)]=degs
        if idx%32==0:print(idx,stats,flush=True)
    save('degrees.json',degree)
    return dict(**check(w,L),certified=True,direct_and_Taylor_leaves=stats,max_degree=max(max(v) for v in degree.values()))
if __name__=='__main__':
    o=json.loads(Path('candidate.json').read_text());save('certificate.json',verify(o['candidate'],F(o['L'])))


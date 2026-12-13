import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import *
from functools import lru_cache
from math import comb,lcm
def charts(e):
    e=e-e.min(axis=0)
    if np.any(np.all(e==0,axis=1)):yield e
    else:
        i,j=e.T
        yield from charts(np.c_[i+j,j]);yield from charts(np.c_[i,i+j])
@lru_cache(None)
def shift(n,side):
    return np.array([[comb(k,i)*side**(k-i)*2**(n-k) if k>=i else 0 for k in range(n+1)] for i in range(n+1)],dtype=object)
def criterion(C):
    return abs(C[0,0])*2>sum(abs(C).flat)
def trim(C):
    ij=np.argwhere(C!=0)
    if not len(ij):return C[:1,:1]
    m,n=ij.max(axis=0);return C[:m+1,:n+1]
def degree(C):
    ij=np.argwhere(C!=0)
    return int(ij.sum(axis=1).max()) if len(ij) else None
def exclude(C,stats,level=0):
    if 2*C[0,0]>=sum(abs(C).flat):stats[0]+=1;return
    if C.size==1:raise ValueError('Negative corner or constant face')
    for A in (C,C.T):
        if len(A)>1:
            derivative=A[1:]*np.arange(1,len(A),dtype=object)[:,None]
            if criterion(derivative):stats[1]+=1;return
    flip=(C.shape[0]==1 or level%2==1 and C.shape[1]>1)
    A=C.T if flip else C
    for side in (-1,1):
        sub=shift(len(A)-1,side)@A
        exclude(sub.T if flip else sub,stats,level+1)
def info(C):
    return dict(objective=degree(C),derivatives=[degree(A[1:]*np.arange(1,len(A),dtype=object)[:,None]) for A in (C,C.T) if len(A)>1])
def faces(C,stats):
    C=trim(C);m,n=np.array(C.shape)-1
    # x=(u+1)/2, t=(v+1)/2; common positive scaling.
    B=shift(int(m),1)@C@shift(int(n),1).T
    detail={'interior':info(B),'edges':[],'corner_objective_degrees':[0]*4}
    for A in (B,B.T):
        for side in (-1,1):
            edge=trim(np.array([sum((side**i)*row for i,row in enumerate(A))],dtype=object))
            detail['edges'].append(info(edge))
            for v in (-1,1):
                assert sum(c*v**i for i,c in enumerate(edge[0]))>=0
            exclude(edge,stats)
    if m and n:exclude(B,stats)
    return detail
def verify(w,L):
    assert 0<=cost(w)[0]-L<=T
    D=lcm(*(v.denominator for v in Y),(S-L).denominator);h=int((S-L)*D*D)
    deg={};stats=[0,0];maxdeg=0
    for num,word in enumerate(words()):
        e=powers(word);details=[]
        for ax in itertools.product([-1,1],repeat=2):
            for E in charts(e*ax):
                m,n=2*E.max(axis=0)
                for i,j in itertools.product([-1,1],repeat=2):
                    yi=[int(v*D)*int(s) for v,s in zip(Y,signs(e,i,j))]
                    C=np.zeros((m+1,n+1),dtype=object)
                    for k,(a,b) in enumerate(E):
                        C[2*a,2*b]+=h
                        for l,(u,v) in enumerate(E):C[a+u,b+v]-=yi[k]*yi[l]
                    detail=faces(C,stats)
                    maxdeg=max(maxdeg,detail['interior']['objective']);details.append(detail)
        deg[str(num)]=details
        if num%32==0:print(num,stats,flush=True)
    save('degrees.json',deg)
    return dict(**check(w,L),certified=True,value_and_derivative_exclusions=stats,max_degree=maxdeg)
if __name__=='__main__':
    o=json.loads(Path('candidate.json').read_text());save('certificate.json',verify(o['candidate'],F(o['L'])))


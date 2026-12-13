import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import *
from math import comb,lcm
def positive(B,depth=0):
    if B.min()>=0:return 1
    if min(B[0,0],B[-1,0],B[0,-1],B[-1,-1])<0:raise ValueError('lower bound exceeds attainable cost')
    trans=(depth%2==1)
    if trans:B=B.T
    n=len(B)-1
    if n==0:return positive(B.T,depth+2)
    left=[];right=[]
    for k in range(n+1):
        left.append(B[0]*2**(n-k));right.append(B[-1]*2**(n-k))
        B=B[1:]+B[:-1]
    l,r=np.array(left),np.array(right[::-1])
    if trans:l,r=l.T,r.T
    return positive(l,depth+1)+positive(r,depth+1)
def matrix(n):
    D=lcm(*(comb(n,k) for k in range(n+1)))
    return np.array([[comb(i,k)*(D//comb(n,k)) if i>=k else 0 for k in range(n+1)] for i in range(n+1)],dtype=object)
from functools import lru_cache
matrix=lru_cache(None)(matrix)
def chart(e,Yi,h):
    e=e-e.min(axis=0)
    m,n=2*e.max(axis=0); C=np.zeros((m+1,n+1),dtype=object)
    for a,(i,j) in enumerate(e):
        C[2*i,2*j]+=h
        for b,(k,l) in enumerate(e):C[i+k,j+l]-=Yi[a]*Yi[b]
    B=matrix(int(m))@C@matrix(int(n)).T
    if B.min()>=0:return 1
    if not np.any(np.all(e==0,axis=1)):
        i,j=e.T
        return chart(np.c_[i+j,j],Yi,h)+chart(np.c_[i,i+j],Yi,h)
    return positive(B)
def verify(w,L):
    record=check(w,L)
    assert 0<=cost(w)[0]-L<=T
    D=lcm(*(v.denominator for v in Y),(S-L).denominator)
    h=int((S-L)*D*D);leaves=0
    for word in words():
        e=powers(word)
        for i,j in itertools.product([-1,1],repeat=2):
            Yi=[int(t*D)*int(a) for t,a in zip(Y,signs(e,i,j))]
            for a,b in itertools.product([-1,1],repeat=2):
                try:leaves+=chart(e*[a,b],Yi,h)
                except Exception:
                    print('failed chart',word,i,j,a,b,flush=True);raise
    record.update(certified=True,terminal_patches=leaves,ratio_words=256)
    return record
if __name__=='__main__':
    rec=json.loads(Path('candidate.json').read_text());save('certificate.json',verify(rec['candidate'],F(rec['L'])))


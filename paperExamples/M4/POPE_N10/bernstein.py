from common import *
from math import factorial as fac,comb,gcd,lcm
from functools import lru_cache
D=12
def parts(n,k):
    if k==1:
        yield (n,);return
    for j in range(n+1):
        for tail in parts(n-j,k-1):yield (j,)+tail
indices=list(parts(D,5))
idx={a:i for i,a in enumerate(indices)}
def determinant(A):
    A=[list(row) for row in A];p=1
    for k in range(len(A)-1):
        v=A[k][k]
        assert v # Gram leading principal minors positive
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                A[i][j]=(v*A[i][j]-A[i][k]*A[k][j])//p
        p=v
    return A[-1][-1]
def coefficients(L):
    scale=lcm(*(v.denominator for v in Y))
    yy=[int(v*scale) for v in Y]
    # Multiply by scale^2 * denominator(L) to keep every coefficient integer.
    den=L.denominator
    samples={}
    for a in indices:
        x=a[:4];q=x+(1,)
        g=[sum(q[k]*q[k+s] for k in range(5-s)) for s in range(6)]
        G=[[g[abs(i-j)] for j in range(6)] for i in range(6)]
        b=[sum(q[t]*yy[i+t] for t in range(5)) for i in range(6)]
        samples[x]=-determinant([row+[v] for row,v in zip(G,b)]+[[den*v for v in b]+[L.numerator*scale**2]])
    # Convert each tensor axis from grid values to forward differences and
    # then to power coefficients. The lower simplex is downward closed.
    falling=[[1]]
    for i in range(D):
        v=falling[-1]
        falling.append([s-i*t for s,t in zip([0]+v,v+[0])])
    for k in range(4):
        new={}
        for x in samples:
            if x[k]:continue
            count=D-sum(x)+1
            keys=[x[:k]+(i,)+x[k+1:] for i in range(count)]
            vals=[samples[key] for key in keys]
            for i,key in enumerate(keys):
                coef,rem=divmod(vals[0],fac(i));assert rem==0
                new[key]=coef
                vals=[v-u for u,v in zip(vals,vals[1:])]
        samples=new
    for k in range(4):
        new={x:0 for x in samples}
        for x,c in samples.items():
            for j,h in enumerate(falling[x[k]]):
                new[x[:k]+(j,)+x[k+1:]]+=c*h
        samples=new
    # Positive common factor D! times Bernstein coefficients.
    return [samples[a[:4]]*np.prod([fac(v) for v in a],dtype=object) for a in indices]
@lru_cache(None)
def tables(i,j):
    src=[];dst=[];weights=[]
    for n,a in enumerate(indices):
        for b in range(a[i]+1):
            t=list(a);t[i]-=b;t[j]+=b
            src.append(idx[tuple(t)]);dst.append(n)
            weights.append(comb(a[i],b)<<(D-a[i]))
    starts=np.flatnonzero(np.r_[True,np.diff(dst)!=0])
    return np.array(src),np.array(weights,dtype=object),starts
def split(c,i,j):
    src,w,start=tables(i,j)
    return np.add.reduceat(c[src]*w,start)
def certify(d,L):
    c=coefficients(L); nodes=[]
    for signs in itertools.product([-1,1],repeat=4):
        v=np.array([int(t)*int(np.prod([s**k for s,k in zip(signs,a)])) for a,t in zip(indices,c)],dtype=object)
        stack=[(np.eye(5),v)];count=0
        while stack:
            vertices,b=stack.pop();count+=1
            if min(b)>=0:continue
            dist=((vertices[:,None,:]-vertices[None,:,:])**2).sum(axis=2)
            i,j=np.unravel_index(np.argmax(dist),(5,5));assert i!=j
            for p,q in [(i,j),(j,i)]:
                verts=vertices.copy();verts[p]=(verts[p]+verts[q])/2
                stack.append((verts,split(b,p,q)))
        nodes.append(count)
    dump(d/'bernstein_counts.json',nodes)

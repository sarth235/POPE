from common import *
# Batched center and radius are exactly representable dyadics. w may be any binary64 vector.
def test(q,r,j,target):
    A=np.zeros((len(q),6,10))
    for i in range(6): A[:,i,i:i+5]=q
    w=np.linalg.solve(A@A.transpose(0,2,1),(A@y)[...,None])[...,0]
    e=(A.transpose(0,2,1)@w[...,None])[...,0]
    h=np.sum(e*(2*y-e),axis=1)
    g=2*np.array([np.sum(w*(y-e)[:,k:k+6],axis=1) for k in range(5)]).T
    g[:,j]=0
    lb=h-r*np.sum(abs(g),axis=1)-16*r*r*np.sum(w*w,axis=1)
    # eps=2^-52; each convolution dot has <=6 products, each gradient dot <=6.
    # For M=1+max|w| and |y|<=2: |e|<=5M, its error <=30 eps M.
    # h error <6000 eps M²; gradient l1 error <4000 eps M²,
    # remainder and final sums <2000 eps M². Reserve 16384 eps M².
    error=(2.0**-38)*(1+np.max(abs(w),axis=1))**2
    return lb-error>target
def cover(target):
    assert max(abs(y))<=2
    limit=np.nextafter(float(target),np.inf)
    counts=[]
    signs=np.array(list(itertools.product([-1,1],repeat=4)))
    for j in range(5):
        points=np.zeros((1,4));r=1.;levels=[]
        while len(points):
            assert r>2**-49
            pending=[]
            for start in range(0,len(points),2048):
                p=points[start:start+2048]
                q=np.insert(p,j,1.,axis=1)
                pending.append(p[~test(q,r,j,limit)])
            left=np.concatenate(pending)
            levels.append([len(points),len(left)])
            r*=.5
            points=(left[:,None,:]+r*signs).reshape(-1,4)
        counts.append(levels)
    return counts

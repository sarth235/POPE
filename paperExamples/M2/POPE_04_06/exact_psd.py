from fractions import Fraction as F
import numpy as np
mpz=int
def integerize(values):
    q=[F(v) for v in values]
    scale=max(t.denominator for t in q)
    assert scale & (scale-1)==0
    return scale,np.array([mpz(t.numerator)*(scale//t.denominator) for t in q],dtype=object)
class ExactPencil:
    def __init__(self,A,target):
        self.den,self.A=integerize(A.flat)
        self.A=self.A.reshape(A.shape)
        self.target=F(target)
    def prepare(self,lam):
        scale,v=integerize(lam)
        coeff=np.tensordot(v,self.A,axes=(0,0))
        return scale*self.den,coeff
    def check(self,prepared,p):
        scale,coeff=prepared
        d,v=integerize(p)
        den=scale*d
        m=np.tensordot(v,coeff,axes=(0,0))*self.target.denominator
        for i in range(10):m[i,i]+=den*self.target.denominator
        m[10,10]-=den*self.target.numerator
        # Fraction-free symmetric elimination; diagonal pivots are leading minors.
        prev=mpz(1)
        for k in range(11):
            pivot=m[k,k]
            if pivot<=0:return False
            for i in range(k+1,11):
                for j in range(i,11):
                    m[i,j]=(pivot*m[i,j]-m[k,i]*m[k,j])//prev
            prev=pivot
        return True
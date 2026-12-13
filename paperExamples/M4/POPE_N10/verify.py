from common import *
def verify(d):
    obj=json.loads((d/'candidate.json').read_text(encoding='utf8'))
    a=list(map(F,obj['a']));z=list(map(F,obj['z']))
    assert len(z)==10 and len(a)==4
    residual=[z[i+4]-sum(u*v for u,v in zip(a,z[i:i+4][::-1])) for i in range(6)]
    assert not any(residual)
    U=sum((u-v)**2 for u,v in zip(z,Y));assert U==F(obj['U'])
    L=F(obj['L'])
    if obj['proof']=='box':
        from bound import cover
        levels=cover(L)
        dump(d/'cover.json',levels)
    elif obj['proof']=='bernstein':
        from bernstein import certify
        certify(d,L)
    else:
        from ball import exclude
        assert obj['proof']=='ball' and L>0; exclude(d,L)
    result=dict(obj,policy=policy,scale=float(sum(v*v for v in Y)),threshold=float(T),gap=float(U-L),residuals=[0]*6,trajectory=list(map(float,z)),parameters=list(map(float,a)),feasible=True,global_guaranteed=0<=U-L<=T,isolated_complex_roots_found=0,real_feasible_candidates_reported=1,total_stationary_solutions='unknown',python=sys.version,numpy=np.__version__,scipy=scipy.__version__)
    dump(d/'result.json',result)
if __name__=='__main__':verify(Path(sys.argv[1]).resolve())


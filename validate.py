"""Independent feasibility and witness check. Generated with OpenAI Codex."""
from continuous import F, SCALE, bounds

def witness(t,v,n):
    r=F(n,SCALE)
    # Write every reading as A + D*x with D=S-A. Intersect the
    # implied D intervals from every pair, then reconstruct an interior A.
    obs=[(1,157,163),(r*r,107,113),(r**t,2*v-3,2*v+3),(0,20,70)]
    constraints=[(F(a-d,x-y),F(b-c,x-y)) for i,(x,a,b) in enumerate(obs) for y,c,d in obs[i+1:]]
    low=max(a for a,b in constraints)
    high=min(b for a,b in constraints)
    if low>=high:return None
    D=(low+high)/2
    A=(max(a-D*x for x,a,b in obs)+min(b-D*x for x,a,b in obs))/2
    assert all(a<A+D*x<b for x,a,b in obs)
    return [float((A+D)/2),float(A/2),float(r)]

def table():
    rows=[]
    for t in range(3,21):
        cases={}
        for v in range(7,99):
            limits=bounds(t,v)
            if not limits:
                assert not any(witness(t,v,i*SCALE//100) for i in (65,70,75,80,85,90,95,98))
                continue
            l,u=limits
            assert witness(t,v,l) and witness(t,v,u)
            if l>65*SCALE//100:assert not witness(t,v,l-1)
            if u<98*SCALE//100:assert not witness(t,v,u+1)
            cases[v]=limits
        v=max(cases,key=lambda i:cases[i][1]-cases[i][0])
        l,u=cases[v]
        rows.append([t,v,(u-l)*100/SCALE,witness(t,v,l),witness(t,v,u)])
    assert all(x[2]>rows[-1][2]+2e-7 for x in rows[:-1])
    return rows
if __name__=='__main__':
    import json
    print(json.dumps(table()))

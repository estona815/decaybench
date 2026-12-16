"""Synthetic readings 80, 55 at minutes 0 and 2. Generated with OpenAI Codex.
Python 3.9+. All temperatures below use half-degree ticks.
"""
from fractions import Fraction as F

def bounds(t,v):
    # Positive means slack. Each expression is monotone in r.
    lo,hi=2*v-3,2*v+3
    increasing=[
        lambda r: 70+93*r*r-107,
        lambda r: 70+93*r**t-lo,
        lambda r: 70+43*r**(t-2)-lo,
        lambda r: hi-163+56*(1-r**t)/(1-r*r)]
    decreasing=[
        lambda r: 113-20-137*r*r,
        lambda r: hi-20-137*r**t,
        lambda r: hi-20-87*r**(t-2),
        lambda r: 157-44*(1-r**t)/(1-r*r)-lo]
    def edge(tests,left,right):
        # First side fails, second passes, unless clipped to a domain endpoint.
        good=lambda n: all(fn(F(n,SCALE))>0 for fn in tests)
        if not good(right):return None
        if good(left):return left
        while abs(left-right)>1:
            m=(left+right)//2
            if good(m):right=m
            else:left=m
        return right
    a,b=65*SCALE//100,98*SCALE//100
    low=edge(increasing,a,b)
    high=edge(decreasing,b,a)
    if low is None or high is None or high+1<low:return None
    assert low<=high
    return low,high

SCALE=10**9
if __name__=='__main__':
    for t in range(3,21):
        candidates={v:pair for v in range(7,99) if (pair:=bounds(t,v))}
        width=lambda v:candidates[v][1]-candidates[v][0]
        v=max(candidates,key=width)
        print(t,v,width(v)*100/SCALE,candidates[v])

"""Check DecayBench's default example with continuous retention. Python 3.9+.

Only retention varies continuously. Start and air temperatures stay on the
original integer grid. Offset is independently -1, 0 or +1 after rounding.
Each endpoint (p,q,t) denotes the nonnegative t-th root of p/q.
"""
from functools import lru_cache

SCALE = 10**12
LOW, HIGH = (65,100,1), (98,100,1)

def less(a, b):
    """Compare algebraic endpoints exactly by raising to a common power."""
    p,q,t = a
    x,y,u = b
    return p**u * y**t < x**t * q**u

def interval(start, air, minute, reading):
    # A reported v requires raw temperature in [v-1.5, v+1.5).
    # Invert air + (start-air)*r**minute, clipping negative bases at 0.
    def edge(delta):
        return max(0, 2*(reading-air)+delta), 2*(start-air), minute
    return edge(-3), edge(3)

@lru_cache(None)
def units(endpoint):
    """Lower bound in steps of 1/SCALE, error strictly below one step."""
    lo,hi = 0,SCALE+1
    while hi-lo > 1:
        mid = (lo+hi)//2
        if less(endpoint,(mid,SCALE,1)):
            hi = mid
        else:
            lo = mid
    assert not less(endpoint,(lo,SCALE,1)) and less(endpoint,(hi,SCALE,1))
    return lo

def prior():
    # For 80 at time zero only 79,80,81 can fit. The 55 reading at
    # minute two already puts every upper endpoint strictly below 98%.
    for start in (79,80,81):
        for air in range(10,36):
            a,b = interval(start,air,2,55)
            assert less(b,HIGH)
            if less(a,LOW):
                a = LOW
            if less(a,b):
                yield start,air,a,b

def groups(t):
    """Outer endpoints per outcome. Gaps inside a union remain possible."""
    result = {}
    for start,air,a,b in prior():
        for v in range(7,99):
            l,h = interval(start,air,t,v)
            if less(l,a):
                l = a
            if less(b,h):
                h = b
            if not less(l,h):
                continue
            x,y = result.get(v,(HIGH,LOW))
            result[v] = (l if less(l,x) else x, h if less(y,h) else y)
    return result

def width(pair):
    return units(pair[1])-units(pair[0])

def verify():
    # Width error is below one step. Leave two steps between comparisons.
    target = ((41,96,2),(51,96,2))
    for t in range(3,21):
        g = groups(t)
        v = max(g,key=lambda k:width(g[k]))
        w = width(g[v])
        if t < 16:
            assert w > width(target)+2
        else:
            assert g[32] == target
            assert all(width(pair)+2 < width(target) for k,pair in g.items() if k!=32)
        print(f'{t:2d} min | {100*w/SCALE:.8f} percentage points | example {v} C')
    print('Minutes 16 through 20 tie exactly on worst spread. Earliest is 16.')

if __name__ == '__main__':
    verify()

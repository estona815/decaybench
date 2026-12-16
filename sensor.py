"""Compare air vs sample on the same thermometer. Synthetic. OpenAI Codex assisted."""
from air import models,evaluate
import json
from collections import Counter

def compare(first,e):
    pool=list(models(first,e))
    for v in range(7,99):
        possible=[(a,r,y) for a,r,y in pool if abs(y[2]-v)<=e]
        if not possible: continue
        stable=[(a+first-y[0],r,[z+first-y[0] for z in y]) for a,r,y in possible if y[2]+first-y[0]==v]
        def result(rows,bound):
            if not rows:return None
            out=evaluate(rows,bound,2)
            s,_,t=out['best']
            p=out['span']
            return dict(air=p,sample=s,minute=t,choice='tie' if s==p else 'air' if p<s else 'sample')
        yield dict(second=v,varying=result(possible,e),fixed=result(stable,0))
if __name__=='__main__':
    print(json.dumps([list(compare(80,e)) for e in range(4)]))

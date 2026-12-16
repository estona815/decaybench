"""Does measuring ambient air instead of the cooling sample reduce worst-case rate spread?
Python 3.9+, standard library. Whole-percent synthetic grid. Independent of engine.js.
Run python3 air.py --json for all compatible air outcomes. Created with OpenAI Codex.
"""
import sys,json
from fractions import Fraction
from collections import defaultdict,Counter
from itertools import product

def models(first,e):
    for t0,a,r in product(range(max(first-e,60),min(first+e,95)+1),range(10,36),range(65,99)):
        x=Fraction(t0-a)
        y=[]
        for _ in range(21):
            y.append(a+int(x+Fraction(1,2)))
            x*=Fraction(r,100)
        yield a,r,y

def outcomes(rows,e,t):
    bins=defaultdict(list)
    for a,r,y in rows:
        pred=a if t is None else y[t]
        for display in range(pred-e,pred+e+1):
            bins[display].append(r)
    return {v:[max(rr)-min(rr),len(rr),sorted(set(rr))] for v,rr in sorted(bins.items())}

def evaluate(rows,e,last):
    air=outcomes(rows,e,None)
    def score(b):
        return max(row[0] for row in b.values()),max(row[1] for row in b.values())
    best=min((*score(outcomes(rows,e,t)),t) for t in range(last+1,21))
    return dict(air=air,span=score(air)[0],best=best)

def sweep(e):
    groups=defaultdict(list)
    for a,r,y in models(80,e):
        for display in range(y[2]-e,y[2]+e+1):
            groups[display].append((a,r,y))
    return {v:evaluate(rows,e,2) for v,rows in sorted(groups.items())}

if __name__=='__main__':
    all_rows={e:sweep(e) for e in range(4)}
    if '--json' in sys.argv:
        print(json.dumps(all_rows))
    else:
        for e,group in all_rows.items():
            tally=Counter()
            for v,x in group.items():
                a=x['span'];s,_,t=x['best']
                winner='tie' if a==s else 'air' if a<s else 'sample'
                tally[winner]+=1
                if e==1:print(f'Second reading {v} C | air {a} pp | sample {s} pp at minute {t} | {winner}')
            print('Offset',e,'feasible second readings',len(group),dict(tally))

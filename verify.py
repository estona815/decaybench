"""Run with Python 3 and Node.js. Integer oracle checks every possible reading independently."""
from subprocess import check_output
from pathlib import Path
import itertools,json
cases=[([[0,80],[2,55]],1),([[0,80],[2,55],[15,29]],1),([[0,80],[2,70]],1),([[0,80],[2,75]],0),([[0,75],[2,60]],3),([[0,60],[2,98]],1),([[0,60],[2,40],[20,10]],2)]
js="""
const {design,buildGrid}=require('./engine.js'),g=buildGrid();
console.log(JSON.stringify([g,JSON.parse(process.argv[1]).map(([o,e])=>{
 const {rows,best,options}=design(g,o,e);
 return [rows.length,best?.t??null,options]
})]))
"""
grid,actual=json.loads(check_output(['node','-e',js,json.dumps(cases)],cwd=Path(__file__).resolve().parent))
assert len(grid)==31824
def predict(a,b,r,t):
    # Round by comparing remainder to half of denominator.
    q,rem=divmod((b-a)*r**t,100**t)
    return a+q+int(rem*2>=100**t)
models=[]
for rec,(r,a,b) in zip(grid,itertools.product(range(65,99),range(10,36),range(60,96))):
    y=[predict(a,b,r,t) for t in range(21)]
    assert rec==dict(initial=b,ambient=a,r=r,y=y)
    models.append((r,y))
checked=0
for (obs,e),(n,best,opts) in zip(cases,actual):
    left=[(r,y) for r,y in models if all(abs(y[t]-v)<=e for t,v in obs)]
    assert len(left)==n
    scores=[]
    for t in range(obs[-1][0]+1,21) if n else []:
        groups={}
        for v in range(7,99):
            rates=[r for r,y in left if abs(y[t]-v)<=e]
            if rates:groups[v]=(min(rates),max(rates),len(rates))
        opt=opts[len(scores)]
        assert opt['t']==t and groups=={b['v']:(b['lo'],b['hi'],b['n']) for b in opt['outcomes']}
        span=max(h-l for l,h,k in groups.values())
        worst=max(k for l,h,k in groups.values())
        assert (span,worst)==(opt['span'],opt['maxN'])
        scores.append((span,worst,t))
        checked+=len(groups)
    assert len(scores)==len(opts) and best==(min(scores)[2] if scores else None)
    print(obs,'offset',e,'models',n,'best (spread, max count, minute)',min(scores,default=None))
print(len(grid)*21,'rounded predictions and',checked,'nonempty reading groups verified')

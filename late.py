"""Whole-minute delays in the continuous-temperature experiment. OpenAI Codex.
Run python3 -B late.py. Standard library only. Synthetic observations.
"""
import json
from pathlib import Path
from continuous import bounds, SCALE
from validate import witness
from deadline import room

def build():
    table = {t: {v:pair for v in range(7,99) if (pair:=bounds(t,v))}
             for t in range(3,21)}
    air = [room(e) for e in range(4)]
    rows = []
    for lag in range(1,4):
        for start in range(3,21-lag):
            minutes = range(start,start+lag+1)
            widths = {}
            for v in set().union(*(table[t] for t in minutes)):
                fits = [(t,*table[t][v]) for t in minutes if v in table[t]]
                small = min(fits,key=lambda p:p[1])
                large = max(fits,key=lambda p:p[2])
                known = max(fits,key=lambda p:p[2]-p[1])
                widths[v] = [known[2]-known[1],large[2]-small[1],known[0],
                             small[0],small[1],large[0],large[2]]
                # Independently scan every pair of compatible timestamp endpoints.
                assert widths[v][1] == max(h-l for _,l,_ in fits for _,_,h in fits)
                assert widths[v][0] <= widths[v][1]
            a,b = [max(sorted(widths),key=lambda v:widths[v][j]) for j in (0,1)]
            known,_,minute,*_ = widths[a]
            _,lost,_,t0,l,t1,h = widths[b]
            assert witness(t0,b,l) and witness(t1,b,h)
            assert known <= lost
            rows.append(dict(start=start,lag=lag,known=known,lost=lost,
                       minute=minute,v=a,shared=b,low=[t0,l],high=[t1,h]))
    flips=[]
    for r in rows:
        for e,(width,_) in enumerate(air):
            pool=[p for p in rows if p['lag']==r['lag'] and p['start']<=r['start']]
            best=[min(p[key] for p in pool)*100/SCALE for key in ('known','lost')]
            assert all(abs(x-width)>2e-7 for x in best)
            if best[0] < width < best[1]:
                flips.append([r['start']+r['lag'],r['lag'],e])
    return dict(air=air,rows=rows,flips=flips)

if __name__=='__main__':
    data=build()
    page=Path(__file__).with_name('late.html')
    if page.exists():
        assert data==json.loads(page.read_text().split('id="numbers">')[1].split('</script>')[0])
    print(json.dumps(data,separators=(',',':')))

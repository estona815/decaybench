'use strict';
// Synthetic instrument: nearest integer (ties up), then an integer offset.
// Evaluate the finite grid with rational arithmetic, including half-degree ties.
function buildGrid() {
  const rows=[];
  for(let r=65;r<=98;r++) {
    const pow=Array.from({length:21},(_,t)=>[BigInt(r)**BigInt(t),100n**BigInt(t)]);
    const decay=[];
    for(let delta=25;delta<=85;delta++)
      decay[delta]=pow.map(([num,den])=>Number((2n*BigInt(delta)*num+den)/(2n*den)));
    for(let ambient=10;ambient<=35;ambient++)
      for(let initial=60;initial<=95;initial++)
        rows.push({r,initial,ambient,y:decay[initial-ambient].map(z=>ambient+z)});
  }
  return rows;
}
function design(grid,obs,error) {
  if(!Number.isInteger(error)||error<0||error>3||obs.length<2||
     obs.some(([t,v],i)=>!Number.isInteger(t)||t<0||t>20||!Number.isInteger(v)||v<7||v>98||(i&&t<=obs[i-1][0])))
    throw Error('Use increasing integer minutes and whole readings from 7 to 98.');
  const rows=grid.filter(h=>obs.every(([t,v])=>Math.abs(h.y[t]-v)<=error));
  if(!rows.length)return {rows,options:[]};
  const options=[];
  for(let t=obs.at(-1)[0]+1;t<=20;t++) {
    const bins=new Map();
    for(const h of rows)for(let v=h.y[t]-error;v<=h.y[t]+error;v++){
      if(!bins.has(v))bins.set(v,{v,lo:h.r,hi:h.r,n:0});
      const b=bins.get(v);
      b.n++;b.lo=Math.min(b.lo,h.r);b.hi=Math.max(b.hi,h.r);
    }
    const outcomes=[...bins.values()].sort((a,b)=>(b.hi-b.lo)-(a.hi-a.lo)||b.n-a.n||a.v-b.v);
    options.push({t,span:outcomes[0].hi-outcomes[0].lo,maxN:Math.max(...outcomes.map(b=>b.n)),outcomes});
  }
  const best=options.slice().sort((a,b)=>a.span-b.span||a.maxN-b.maxN||a.t-b.t)[0];
  const rates=rows.map(h=>h.r);
  return {rows,options,best,lo:Math.min(...rates),hi:Math.max(...rates)};
}
if(typeof module!=='undefined')module.exports={buildGrid,design};

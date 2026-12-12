const {buildGrid,design}=require('./engine.js');
const g=buildGrid();
const stats={feasible:0,beatsFirst:0,beatsLast:0,beatsBoth:0,noGain:0};
for(let v=7;v<=98;v++){
 const d=design(g,[[0,80],[2,v]],1);
 if(!d.rows.length)continue;
 const a=d.best.span<d.options[0].span,b=d.best.span<d.options.at(-1).span;
 stats.feasible++; stats.beatsFirst+=a; stats.beatsLast+=b;
 stats.beatsBoth+=a&&b;stats.noGain+=d.best.span===d.hi-d.lo;
 if([55,70].includes(v))console.log(v,d.options.filter(o=>[3,10,15,20,d.best.t].includes(o.t)).map(o=>[o.t,o.span,o.maxN]));
}
console.log(stats);

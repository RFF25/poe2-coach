'use strict';
const assert=require('node:assert/strict');
const S=require('./web/sells.js');
const html=S.html();
for(const i of S.items){
  assert.ok(i.two.length>=2,i.name+' needs two stats to choose from');
  assert.ok(html.includes('<h2>'+i.name+'</h2>'),i.name);
}
assert.equal(new Set(S.items.map(i=>i.name)).size,S.items.length);
assert.match(html,/<h2>Belt<\/h2>.*?List it with two of these/);
assert.doesNotMatch(html,/undefined|NaN/);
assert.equal(new Set(S.priced.list.map(r=>r[0])).size,S.priced.list.length);
for(const [name,value] of S.priced.list)assert.ok(name&&value>0,name);
assert.deepEqual(S.rows('3x Regal Orb').find(r=>r.name==='3x Regal Orb').value.toFixed(2),(3*S.priced.list.find(r=>r[0]==='Regal Orb')[1]).toFixed(2));
assert.equal(S.rows('rune of liberation')[0].name,'Rune of Liberation');
assert.equal(S.rows('')[0].value,Math.max(...S.priced.list.map(r=>r[1])));
assert.equal((S.runeList('').match(/<li>/g)||[]).length,S.priced.list.length,'every reward lands in one band');
assert.match(S.runeList('zzz'),/Nothing by that name/);
const day=Date.parse(S.priced.date);
assert.doesNotMatch(S.runes(day+7*864e5),/days old/);
assert.match(S.runes(day+8*864e5),/8 days old/);
console.log('What sells tab passed.');

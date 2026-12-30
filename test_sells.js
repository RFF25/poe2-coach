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
assert.equal(new Set(S.priced.list.map(r=>r.name)).size,S.priced.list.length);
for(const {name,each} of S.priced.list)assert.ok(name&&each>0,name);
assert.deepEqual(S.rows('3x Regal Orb').find(r=>r.name==='3x Regal Orb').value.toFixed(2),(3*S.priced.list.find(r=>r.name==='Regal Orb').each).toFixed(2));
assert.equal(S.rows('rune of liberation')[0].name,'Rune of Liberation');
assert.equal(S.rows('')[0].value,Math.max(...S.priced.list.map(r=>r.each)));
assert.equal((S.runeList('').match(/<li>/g)||[]).length,S.priced.list.length,'every reward lands in one band');
assert.equal(S.rows('spirit 16')[0].name,'Uncut Spirit Gem (Level 16)');
assert.ok(S.rows('','Essences').length>50&&S.rows('','Essences').every(r=>r.name.includes('Essence')));
assert.equal(S.rows('regal','Essences').length,0);
assert.match(S.runeList('','Uncut gems'),/Next unlock/);
assert.equal(S.rows('','Tablets').length,7);
assert.match(S.runeList('','Tablets'),/Merchant’s Tab/);
assert.equal(S.rows('waystone tier 1')[0].name,'White Waystone (Tier 1)');
assert.match(S.runeList('zzz'),/Nothing by that name/);
const day=Date.parse(S.priced.date);
assert.doesNotMatch(S.runes(day+7*864e5),/days old/);
assert.match(S.runes(day+8*864e5),/8 days old/);
console.log('What sells tab passed.');

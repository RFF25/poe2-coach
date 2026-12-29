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
console.log('What sells tab passed.');

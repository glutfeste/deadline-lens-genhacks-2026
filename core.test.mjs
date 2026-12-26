import {test} from 'node:test';import assert from 'node:assert/strict';import {resolve,parseDate,calendar} from './core.mjs';
const R=(date,time,zone,precision='exact')=>resolve({date,time,zone,precision});
test('New York to Seoul date rollover',()=>assert.deepEqual(R('2027-01-15','17:00','America/New_York').instants,[Date.parse('2027-01-15T22:00Z')]));
test('DST gap rejected',()=>assert.equal(R('2027-03-14','02:30','America/New_York').kind,'gap'));
test('DST overlap produces two ordered instants',()=>assert.deepEqual(R('2027-11-07','01:30','America/New_York').instants,[Date.parse('2027-11-07T05:30Z'),Date.parse('2027-11-07T06:30Z')]));
test('half-hour zone',()=>assert.deepEqual(R('2027-01-15','09:00','Asia/Kolkata').instants,[Date.parse('2027-01-15T03:30Z')]));
test('date only no zone or fabricated instant',()=>assert.deepEqual(R('2027-01-15','','','date'),{kind:'date',date:'2027-01-15'}));
test('unknown time no export',()=>assert.throws(()=>calendar({title:'x',result:R('2027-01-15','','','unknown')})));
test('invalid date rejected',()=>assert.throws(()=>parseDate('2027-02-29')));
test('leap date accepted',()=>assert.deepEqual(parseDate('2028-02-29'),{y:2028,mo:2,d:29}));
test('abbreviated invalid zone rejected',()=>assert.throws(()=>R('2027-01-15','17:00','not-a-zone')));
test('gap export rejected',()=>assert.throws(()=>calendar({title:'x',result:R('2027-03-14','02:30','America/New_York')})));
test('date calendar preserves DATE type',()=>assert.match(calendar({title:'x',result:R('2027-01-15','','','date'),uid:'test',now:0}),/DUE;VALUE=DATE:20270115\r\n/));
test('exact due UTC',()=>{let result=R('2027-01-15','17:00','America/New_York');assert.match(calendar({title:'Test',result,chosen:result.instants[0],uid:'test',now:0}),/DUE:20270115T220000Z/);});
test('overlap requires exact candidate',()=>{let result=R('2027-11-07','01:30','America/New_York');assert.throws(()=>calendar({title:'x',result}));assert.match(calendar({title:'x',result,chosen:result.instants[1],uid:'x',now:0}),/DUE:20271107T063000Z/);});
test('calendar escape and UTF8 line folding',()=>{const s=calendar({title:'a,;\\\n'+'가'.repeat(80),result:R('2027-01-15','','','date'),uid:'test',now:0});assert.match(s,/SUMMARY:a\\,\\;\\\\\\n/);assert.ok(s.split('\r\n').every(l=>Buffer.byteLength(l)<=75));});
test('Lord Howe non-hour overlap',()=>assert.equal(R('2027-04-04','01:45','Australia/Lord_Howe').instants[1]-R('2027-04-04','01:45','Australia/Lord_Howe').instants[0],1800000));

test('CST abbreviation is deliberately rejected',()=>assert.throws(()=>R('2027-01-15','17:00','CST')));

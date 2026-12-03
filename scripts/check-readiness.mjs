// Run: node scripts/check-readiness.mjs
import assert from 'node:assert/strict';
import { readiness } from '../src/lib/format.ts';

assert.equal(readiness({ hrv: null, restingHr: null, sleepMinutes: null }, {}), null);
assert.equal(readiness({ hrv: 40, restingHr: 60, sleepMinutes: 480 }, { hrv: 40, restingHr: 60 }), 83); // (75+75+100)/3
assert.equal(readiness({ hrv: null, restingHr: null, sleepMinutes: 240 }, {}), 50);
assert.equal(readiness({ hrv: 200, restingHr: 20, sleepMinutes: 2000 }, { hrv: 40, restingHr: 60 }), 100); // capped
console.log('readiness ok');

import { t12, num } from '../src/lib/format.ts';
assert.equal(t12('07:10'), '7:10 am');
assert.equal(t12('00:05'), '12:05 am');
assert.equal(t12('12:00', true), '12 pm');
assert.equal(t12('23:59'), '11:59 pm');
assert.equal(num(123456.4), '1,23,456');
console.log('formats ok');

// Tests for the down-payment maths in report-template.html (the <script id="calc"> block).
// Run: node --test tests/*.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const html = readFileSync(new URL('../skills/catalonia-house-cost/report-template.html', import.meta.url), 'utf8');
const src = html.match(/<script id="calc">([\s\S]*?)<\/script>/)?.[1];
assert.ok(src, 'calc script block not found in report-template.html');
const { payment, scenario } = new Function(`${src}; return { payment, scenario };`)();

const near = (actual, expected, tol = 0.01) =>
  assert.ok(Math.abs(actual - expected) <= tol, `${actual} not within ${tol} of ${expected}`);

const base = {
  price: 300000, tax: 30000, buffer: 3000, rate: 3.4,
  fees: [
    { label: 'Notary', amount: 1000 },
    { label: 'Appraisal', amount: 400, lenderOnly: true },
  ],
  recurring: [
    { label: 'IBI', annual: 600 },
    { label: 'Pending', annual: null },
  ],
};

test('payment matches the standard annuity formula', () => {
  // 240,000 at 2.5% — the SKILL.md sanity anchor says ≈ €948/mo over 30y, ≈ €1,272 over 20y
  near(payment(240000, 2.5, 30), 948.29, 0.5);
  near(payment(240000, 2.5, 20), 1271.77, 0.5);
  // and at 3.4%, an independent check of the formula
  near(payment(240000, 3.4, 20), 1379.73, 0.5);
  near(payment(240000, 3.4, 30), 1064.37, 0.5);
});

test('payment handles 0% rate and zero loan', () => {
  near(payment(240000, 0, 20), 1000);
  assert.equal(payment(0, 3.4, 20), 0);
});

test('scenario splits deposit and loan and sums cash to close', () => {
  const s = scenario(base, 20, 20);
  assert.equal(s.deposit, 60000);
  assert.equal(s.loan, 240000);
  assert.equal(s.cash, 60000 + 30000 + 1000 + 400 + 3000);
});

test('appraisal (lenderOnly) drops out at 100% down', () => {
  const s = scenario(base, 100, 20);
  assert.equal(s.loan, 0);
  assert.equal(s.cash, 300000 + 30000 + 1000 + 3000);
  assert.equal(s.M, 0);
});

test('total interest = payments minus principal', () => {
  const s = scenario(base, 20, 20);
  near(s.interest, s.M * 240 - 240000, 1);
});

test('allIn adds fixed recurring costs monthly, ignoring pending (null) lines', () => {
  const s = scenario(base, 20, 20);
  near(s.allIn, s.M + 600 / 12);
});

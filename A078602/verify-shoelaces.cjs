const assert = require('node:assert/strict');
const { createHash } = require('node:crypto');
const { writeFileSync } = require('node:fs');

const limit = 100;
const factorial = [1n];
for (let m = 1; m <= 2 * limit - 2; m++) {
  factorial[m] = BigInt(m) * factorial[m - 1];
}

// Coefficients of u(z - z^3)/(1 - z^3 - u(z - 2z^3 + z^4)).
const c = Array.from({ length: limit + 1 }, () => Array(limit + 1).fill(0n));
const coefficient = (n, k) => (n < 0 ? 0n : c[n][k]);
for (let n = 1; n <= limit; n++) {
  for (let k = 1; k <= n; k++) {
    const numerator = k === 1 ? BigInt(Number(n === 1) - Number(n === 3)) : 0n;
    c[n][k] = numerator + coefficient(n - 3, k) + coefficient(n - 1, k - 1)
      - 2n * coefficient(n - 3, k - 1) + coefficient(n - 4, k - 1);
  }
}

function countFromCoefficients(row) {
  let count = 0n;
  for (let i = 1; i < row.length; i++) {
    for (let j = 1; j < row.length; j++) {
      count += row[i] * row[j] * factorial[i + j - 2];
    }
  }
  return count;
}

function edgeCoefficients(n) {
  const zeros = () => Array(n + 1).fill(0n);
  let [absent, inT, inSOnly] = [zeros(), zeros(), zeros()];
  absent[n] = 1n;
  for (let edge = 1; edge < n; edge++) {
    const next = [zeros(), zeros(), zeros()];
    for (let k = 1; k <= n; k++) {
      next[0][k] = absent[k] + inT[k] + inSOnly[k];
      const start = (edge === 1 ? 1n : 2n) * absent[k];
      next[1][k - 1] = start + inSOnly[k];
      next[2][k - 1] = -(start + inT[k] + inSOnly[k]);
    }
    [absent, inT, inSOnly] = next;
  }
  return absent.map((weight, k) => weight + inT[k] + inSOnly[k]);
}

// Called through n = 8, where even the unrestricted count 14! is exact as a Number.
function directCount(n) {
  const end = n;
  const size = 2 * n;
  const interior = ((1 << size) - 1) ^ 1 ^ (1 << end);
  const memo = new Map();

  function step(from, to) {
    return (from < n) === (to < n) && Math.abs(to - from) === 1 ? to - from : 0;
  }

  function visit(remaining, last, previousStep) {
    if (remaining === 0) {
      const finalStep = step(last, end);
      return Number(finalStep === 0 || finalStep !== previousStep);
    }
    const key = 3 * (size * remaining + last) + previousStep + 1;
    if (memo.has(key)) return memo.get(key);
    let count = 0;
    for (let bits = remaining; bits; bits &= bits - 1) {
      const bit = bits & -bits;
      const next = 31 - Math.clz32(bit);
      const nextStep = step(last, next);
      if (nextStep === 0 || nextStep !== previousStep) {
        count += visit(remaining ^ bit, next, nextStep);
      }
    }
    memo.set(key, count);
    return count;
  }

  return BigInt(visit(interior, 0, 0));
}

const oeis = [1n, 2n, 21n, 601n, 34278n, 3144357n, 421928841n, 77832868334n];
const lines = [];
for (let n = 1; n <= limit; n++) {
  const row = c[n].slice(0, n + 1);
  const count = countFromCoefficients(row);
  assert.deepEqual(edgeCoefficients(n), row, `edge coefficients at n=${n}`);
  if (n <= oeis.length) {
    assert.equal(count, oeis[n - 1], `OEIS value at n=${n}`);
    assert.equal(directCount(n), count, `direct count at n=${n}`);
  }
  lines.push(`${n} ${count}\n`);
}

const data = lines.join('');
const hash = createHash('sha256').update(data).digest('hex');
writeFileSync('a078602-terms.txt', data);
console.error(`SHA-256 ${hash}`);

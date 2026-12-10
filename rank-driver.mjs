import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const { default: ranks } = await import(pathToFileURL(process.argv[2]));
function word(decimal) {
  const bits = BigInt(decimal).toString(2).padStart(253, '0');
  let tail = { $: 'WNil' };
  for (const bit of bits) tail = { $: 'WCon', head: bit === '1', tail };
  return tail;
}

const rows = JSON.parse(readFileSync(0, 'utf8'));
const scores = rows.map(values => ranks.eligible(...values.map(v => v !== '0'))
  ? ranks.score(...values.map(word)) : null);
let population = { $: 'Nil' };
for (const score of scores) {
  if (score) population = { $: 'Con', head: score, tail: population };
}
const positions = scores.map(score => score && ranks.rank(score, population));
function integer(word) {
  let value = 0n;
  let place = 1n;
  while (word.$ === 'WCon') {
    if (word.head) value += place;
    place <<= 1n;
    word = word.tail;
  }
  return value;
}

function percentage(fraction) {
  if (!fraction) return 'unavailable';
  const denominator = integer(fraction.denominator);
  if (!denominator) return 'unavailable';
  const scaled = integer(fraction.numerator) * 100000000n;
  let units = scaled / denominator;
  const twiceRemainder = 2n * (scaled % denominator);
  if (twiceRemainder > denominator || (twiceRemainder === denominator && units % 2n)) units++;
  return `${units / 1000000n}.${String(units % 1000000n).padStart(6, '0')}%`;
}

const output = process.argv[3] === '--details'
  ? rows.map(([a, u], i) => [positions[i], percentage(scores[i]), percentage(ranks.observed(word(a), word(u)))])
  : positions;
console.log(JSON.stringify(output));

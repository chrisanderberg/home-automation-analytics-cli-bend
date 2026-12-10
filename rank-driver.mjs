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
console.log(JSON.stringify(scores.map(score => score && ranks.rank(score, population))));

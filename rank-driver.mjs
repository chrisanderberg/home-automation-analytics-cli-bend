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
function score(values) {
  return values && ranks.eligible(...values.map(v => v !== '0'))
    ? ranks.score(...values.map(word)) : null;
}

function integer(word) {
  let n = 0n, place = 1n;
  while (word.$ === 'WCon') {
    if (word.head) n += place;
    place <<= 1n;
    word = word.tail;
  }
  return n;
}

if (process.argv[3] === 'compare') {
  const pairs = rows.map(pair => pair.map(score));
  const populations = [0, 1].map(side => pairs.reduce((rest, [before, after]) =>
    ranks.include_shared(!!before, !!after, side === 0 ? before : after, rest), { $: 'Nil' }));
  const results = pairs.map(([before, after]) => {
    if (!before || !after) return { eligible: [!!before, !!after] };
    const delta = integer(ranks.change_term(after, before)) - integer(ranks.change_term(before, after));
    const denominator = integer(after.denominator) * integer(before.denominator);
    return { ranks: [ranks.rank(before, populations[0]), ranks.rank(after, populations[1])],
             numerator: String(delta), denominator: String(denominator) };
  });
  console.log(JSON.stringify(results));
} else {
  const scores = rows.map(score);
  let population = { $: 'Nil' };
  for (const score of scores) {
    if (score) population = { $: 'Con', head: score, tail: population };
  }
  console.log(JSON.stringify(scores.map(score => score && ranks.rank(score, population))));
}

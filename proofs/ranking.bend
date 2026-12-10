import Base
import ../ranks.bend as R

def rankability(a: Bool, u: Bool, au: Bool, ua: Bool) ->
  {R.eligible(a, u, au, ua) == Bool.and(Bool.and(a, u), Bool.or(au, ua)) : Bool}:
  {==}

def stationary(+a: Word(253n), +u: Word(253n), +au: Word(253n), +ua: Word(253n)) ->
  {R.score(a, u, au, ua) == R.Fraction{Word.mul(253n, ua, a), Word.add(253n, Word.mul(253n, ua, a), Word.mul(253n, au, u))} : R.Score}:
  {==}

def competition(+target: R.Score, population: List<R.Score>) ->
  {R.rank(target, population) == 1n+R.count_higher(target, population) : Nat}:
  {==}

def strict_comparison(+ln: Word(253n), +ld: Word(253n), +rn: Word(253n), +rd: Word(253n)) ->
  {R.higher(R.Fraction{ln, ld}, R.Fraction{rn, rd}) == Cmp.is_gt(Word.cmp(253n, Word.mul(253n, ln, rd), Word.mul(253n, rn, ld))) : Bool}:
  {==}

def empty_population(target: R.Score) -> {R.rank(target, Nil{}) == 1n : Nat}:
  {==}

def count_end(target: R.Score, n: Nat) -> {R.count_higher_from(target, Nil{}, n) == n : Nat}:
  {==}

def count_step(+target: R.Score, h: R.Score, t: List<R.Score>, n: Nat) ->
  {R.count_higher_from(target, h <> t, n) == R.count_higher_from(target, t, R.increment(R.higher(h, target), n)) : Nat}:
  {==}

# Each counter is less than 2^63, so each product is less than
# 2^(63+63). Adding two products costs at most one additional bit.
# Multiplying by a numerator for comparison consumes both widths.
def comparison_width() ->
  {U32.add(U32.add(63, 63), U32.add(1, U32.add(63, 63))) == 253 : U32}:
  {==}

def count_strictly_better(n: Nat) -> {R.increment(True{}, n) == 1n+n : Nat}:
  {==}

def skip_ties_and_lower(n: Nat) -> {R.increment(False{}, n) == n : Nat}:
  {==}

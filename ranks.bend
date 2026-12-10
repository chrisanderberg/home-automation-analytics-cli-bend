import Base

# Counters have 63 bits. The denominator needs at most 127 bits.
# Cross products of a numerator and denominator need at most 253.
type Score is Data:
  Fraction{numerator: Word(253n), denominator: Word(253n)}

def product(x: Word(253n), y: Word(253n)) -> Word(253n):
  Word.mul(253n, x, y)

def score(a: Word(253n), u: Word(253n), au: Word(253n), ua: Word(253n)) -> Score:
  +good = product(ua, a)
  Fraction{good, Word.add(253n, good, product(au, u))}

def higher(left: Score, right: Score) -> Bool:
  match left right:
    case Fraction{ln, ld} Fraction{rn, rd}:
      Cmp.is_gt(Word.cmp(253n, product(ln, rd), product(rn, ld)))

def increment(b: Bool, n: Nat) -> Nat:
  match b:
    case True{}:
      1n+n
    case False{}:
      n

def count_higher_from(+target: Score, xs: List<Score>, total: Nat) -> Nat:
  match xs:
    case Nil{}:
      total
    case h <> t:
      count_higher_from(target, t, increment(higher(h, target), total))

def count_higher(target: Score, xs: List<Score>) -> Nat:
  count_higher_from(target, xs, 0n)

def rank(target: Score, xs: List<Score>) -> Nat:
  1n+count_higher(target, xs)

def eligible(a: Bool, u: Bool, au: Bool, ua: Bool) -> Bool:
  Bool.and(Bool.and(a, u), Bool.or(au, ua))

def include_shared(before: Bool, after: Bool, candidate: Score, rest: List<Score>) -> List<Score>:
  match before after:
    case True{} True{}:
      candidate <> rest
    case x y:
      rest

def change_term(after: Score, before: Score) -> Word(253n):
  match after before:
    case Fraction{an, ad} Fraction{bn, bd}:
      product(an, bd)

def observed(+a: Word(253n), u: Word(253n)) -> Score:
  Fraction{a, Word.add(253n, a, u)}

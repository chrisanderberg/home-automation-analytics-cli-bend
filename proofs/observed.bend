import Base
import ../ranks.bend as R

# A zero denominator encodes unavailable. For export counters the sum
# needs at most 64 bits, so it fits the production 253-bit word.
def holding_fraction(+a: Word(253n), u: Word(253n)) ->
  {R.observed(a, u) == R.Fraction{a, Word.add(253n, a, u)} : R.Score}:
  {==}

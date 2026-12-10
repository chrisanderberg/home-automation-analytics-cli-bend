import Base
import ../ranks.bend as R

def both(+x: R.Score, xs: List<R.Score>) ->
  {R.include_shared(True{}, True{}, x, xs) == x <> xs : List<R.Score>}:
  {==}

def before_only(x: R.Score, xs: List<R.Score>) ->
  {R.include_shared(True{}, False{}, x, xs) == xs : List<R.Score>}:
  {==}

def after_only(x: R.Score, xs: List<R.Score>) ->
  {R.include_shared(False{}, True{}, x, xs) == xs : List<R.Score>}:
  {==}

def neither(x: R.Score, xs: List<R.Score>) ->
  {R.include_shared(False{}, False{}, x, xs) == xs : List<R.Score>}:
  {==}

def signed_term(+an: Word(253n), ad: Word(253n), bn: Word(253n), +bd: Word(253n)) ->
  {R.change_term(R.Fraction{an, ad}, R.Fraction{bn, bd}) == Word.mul(253n, an, bd) : Word(253n)}:
  {==}

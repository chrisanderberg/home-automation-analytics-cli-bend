import Std

-- proofs/ranking.bend checks the production expressions against Word.mul,
-- Word.add and Word.cmp. Model those unsigned operations at the same width.
namespace GlobalRanks

abbrev W := BitVec 253

structure Evidence where
  a : Fin (2^63)
  u : Fin (2^63)
  au : Fin (2^63)
  ua : Fin (2^63)

def good (e : Evidence) := e.ua.val * e.a.val
def bad (e : Evidence) := e.au.val * e.u.val
def total (e : Evidence) := good e + bad e

def encode (x : Fin (2^63)) : W := BitVec.ofNat 253 x.val
def numerator (e : Evidence) := encode e.ua * encode e.a
def denominator (e : Evidence) := numerator e + encode e.au * encode e.u
def cross (x y : Evidence) := numerator x * denominator y

private theorem product_bound (x y : Fin (2^63)) : x.val * y.val < 2^126 := by
  change x.val * y.val < 2^63 * 2^63
  exact Nat.mul_lt_mul_of_lt_of_le (c := 2^63) (d := 2^63) x.isLt (Nat.le_of_lt y.isLt) (by decide : 0 < 2^63)

private theorem total_bound (e : Evidence) : total e < 2^127 := by
  have := product_bound e.ua e.a
  have := product_bound e.au e.u
  unfold total good bad
  omega

private theorem encode_exact (x : Fin (2^63)) : (encode x).toNat = x.val := by
  apply Nat.mod_eq_of_lt
  exact Nat.lt_trans x.isLt (by decide)

private theorem product_exact (x y : Fin (2^63)) :
    (encode x * encode y).toNat = x.val * y.val := by
  rw [BitVec.toNat_mul, encode_exact, encode_exact, Nat.mod_eq_of_lt]
  exact Nat.lt_trans (product_bound x y) (by decide)

theorem denominator_exact (e : Evidence) : (denominator e).toNat = total e := by
  change ((encode e.ua * encode e.a) + (encode e.au * encode e.u)).toNat = total e
  rw [BitVec.toNat_add, product_exact, product_exact, Nat.mod_eq_of_lt]
  · rfl
  exact Nat.lt_trans (total_bound e) (by decide : 2^127 < 2^253)

theorem cross_exact (x y : Evidence) :
    (cross x y).toNat = good x * total y := by
  unfold cross numerator
  rw [BitVec.toNat_mul, product_exact, denominator_exact, Nat.mod_eq_of_lt]
  · rfl
  exact Nat.mul_lt_mul_of_lt_of_le (c := 2^126) (d := 2^127)
    (product_bound x.ua x.a) (Nat.le_of_lt (total_bound y)) (by decide : 0 < 2^127)

def Eligible (e : Evidence) := e.a.val > 0 ∧ e.u.val > 0 ∧ (e.au.val > 0 ∨ e.ua.val > 0)

private theorem total_positive {e : Evidence} (h : Eligible e) : 0 < total e := by
  obtain ⟨ha, hu, hau | hua⟩ := h
  · exact Nat.add_pos_right _ (Nat.mul_pos hau hu)
  · exact Nat.add_pos_left (Nat.mul_pos hua ha) _

def stationary (e : Evidence) : Rat := (good e : Rat) / (total e : Rat)

theorem higher_exact {x y : Evidence} (hx : Eligible x) (hy : Eligible y) :
    cross y x < cross x y ↔ stationary y < stationary x := by
  have px : (0 : Rat) < (total x : Rat) := Rat.natCast_lt_natCast.mpr (total_positive hx)
  have py : (0 : Rat) < (total y : Rat) := Rat.natCast_lt_natCast.mpr (total_positive hy)
  rw [BitVec.lt_def, cross_exact, cross_exact]
  unfold stationary
  have rearrange (a b c : Rat) : a / b * c = (a * c) / b := by
    rw [Rat.div_def, Rat.div_def, Rat.mul_assoc, Rat.mul_comm b⁻¹ c, ← Rat.mul_assoc]
  rw [Rat.div_lt_iff py, rearrange, Rat.lt_div_iff px]
  simp [← Rat.natCast_mul, Rat.natCast_lt_natCast]

-- The driver widens cross products before signed subtraction and multiplies
-- denominators with unbounded integers. Interpret that fraction in Rat.
def change (before after : Evidence) : Rat :=
  ((cross after before).toNat - ((cross before after).toNat : Rat)) /
    ((denominator after).toNat * ((denominator before).toNat : Rat))

theorem change_exact {x y : Evidence} (hx : Eligible x) (hy : Eligible y) :
    change x y = stationary y - stationary x := by
  have px : (0 : Rat) < (total x : Rat) := Rat.natCast_lt_natCast.mpr (total_positive hx)
  have py : (0 : Rat) < (total y : Rat) := Rat.natCast_lt_natCast.mpr (total_positive hy)
  unfold change stationary
  simp only [cross_exact, denominator_exact, Rat.natCast_mul]
  have az := Rat.div_mul_cancel (a := (good y : Rat) * total x - (good x : Rat) * total y) (Rat.ne_of_gt (Rat.mul_pos py px))
  have ax := Rat.div_mul_cancel (a := (good x : Rat)) (Rat.ne_of_gt px)
  have ay := Rat.div_mul_cancel (a := (good y : Rat)) (Rat.ne_of_gt py)
  grind

theorem reverse_change {x y : Evidence} (hx : Eligible x) (hy : Eligible y) :
    change y x = -(change x y) := by
  rw [change_exact hy hx, change_exact hx hy, Rat.neg_sub]

theorem reverse_movement (before after : Nat) :
    (after : Int) - before = -((before : Int) - after) := by omega

-- proofs/observed.bend identifies these two words in R.observed.
theorem observed_sum (e : Evidence) :
    (encode e.a + encode e.u).toNat = e.a.val + e.u.val := by
  rw [BitVec.toNat_add, encode_exact, encode_exact, Nat.mod_eq_of_lt]
  have := e.a.isLt
  have := e.u.isLt
  omega

theorem observed_unavailable (e : Evidence) :
    (encode e.a + encode e.u).toNat = 0 ↔ e.a.val = 0 ∧ e.u.val = 0 := by
  rw [observed_sum]
  omega

theorem observed_value (e : Evidence) :
    ((encode e.a).toNat : Rat) / (encode e.a + encode e.u).toNat =
      (e.a.val : Rat) / (e.a.val + e.u.val : Nat) := by
  rw [encode_exact, observed_sum]

-- proofs/ranking.bend identifies these words in R.score.
def wordScore (e : Evidence) : Rat :=
  ((numerator e).toNat : Rat) / (denominator e).toNat

theorem no_recovery (e : Evidence) (_ : Eligible e) (h : e.ua.val = 0) :
    wordScore e = 0 := by
  unfold wordScore numerator
  rw [product_exact, h]
  simp [Rat.div_def, Rat.zero_mul]

theorem no_loss (e : Evidence) (ok : Eligible e) (h : e.au.val = 0) :
    wordScore e = 1 := by
  have pos := total_positive ok
  simp [total, bad, h] at pos
  have nz := Rat.ne_of_gt (Rat.natCast_lt_natCast.mpr pos)
  unfold wordScore numerator
  rw [product_exact, denominator_exact]
  simp only [total, bad, h, Nat.zero_mul, Nat.add_zero]
  exact Rat.mul_inv_cancel _ nz

end GlobalRanks

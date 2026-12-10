import Std

-- Each candidate has an optional eligible score on each selected side.
-- This fold models the driver's left fold using the four include_shared
-- equations checked by proofs/comparison.bend.
abbrev Candidate := Option Rat × Option Rat

def step (rest : List Rat) (row : Candidate) : List Rat :=
  match row with
  | (some x, some _) => x :: rest
  | _ => rest

def projection (row : Candidate) : Option Rat :=
  if row.2.isSome then row.1 else none

theorem shared_exact (rows : List Candidate) (rest : List Rat) :
    rows.foldl step rest = (rows.filterMap projection).reverse ++ rest := by
  induction rows generalizing rest with
  | nil => simp
  | cons row tail ih =>
    obtain ⟨l,r⟩ := row
    cases l <;> cases r <;> simp [List.foldl, ih, projection, step, List.reverse_cons]

def pairedRanks (rank : Rat → List Rat → Nat) (rows : List Candidate) (l r : Rat) :=
  (rank l (rows.foldl step []), rank r ((rows.map Prod.swap).foldl step []))

theorem reverse_ranks (rank) (rows : List Candidate) (l r : Rat) :
    pairedRanks rank (rows.map Prod.swap) r l = (pairedRanks rank rows l r).swap := by
  simp [pairedRanks, List.map_map, Function.comp_def]

theorem unilateral (rank) (rows : List Candidate) (l r x : Rat) :
    pairedRanks rank ((some x, none) :: rows) l r = pairedRanks rank rows l r ∧
    pairedRanks rank ((none, some x) :: rows) l r = pairedRanks rank rows l r := by
  constructor <;> rfl

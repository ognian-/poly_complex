import Mathlib

set_option linter.style.header false

/-! # Stable extremal and response-complete kernels extracted from Theory 234 -/

namespace EnvLean.ExtremalResponse234

section CompleteOrder

variable {X Y Z L : Type*} [CompleteLattice L]

/-- Lower envelope of an observer along a map. Empty fibres receive `top`. -/
def infPush (q : X → Y) (c : X → L) (y : Y) : L :=
  sInf {a | ∃ x, q x = y ∧ a = c x}

/-- Upper envelope of an observer along a map. Empty fibres receive `bot`. -/
def supPush (q : X → Y) (c : X → L) (y : Y) : L :=
  sSup {a | ∃ x, q x = y ∧ a = c x}

theorem infPush_le (q : X → Y) (c : X → L) (x : X) :
    infPush q c (q x) ≤ c x := by
  apply sInf_le
  exact ⟨x, rfl, rfl⟩

theorem le_infPush (q : X → Y) (c : X → L) (y : Y) (a : L)
    (h : ∀ x, q x = y → a ≤ c x) : a ≤ infPush q c y := by
  apply le_sInf
  intro b hb
  rcases hb with ⟨x, hx, rfl⟩
  exact h x hx

theorem supPush_le (q : X → Y) (c : X → L) (y : Y) (a : L)
    (h : ∀ x, q x = y → c x ≤ a) : supPush q c y ≤ a := by
  apply sSup_le
  intro b hb
  rcases hb with ⟨x, hx, rfl⟩
  exact h x hx

theorem le_supPush (q : X → Y) (c : X → L) (x : X) :
    c x ≤ supPush q c (q x) := by
  apply le_sSup
  exact ⟨x, rfl, rfl⟩

/-- Infimal folds compose exactly, even though the original observer need not descend. -/
theorem infPush_comp (q : X → Y) (r : Y → Z) (c : X → L) :
    infPush (r ∘ q) c = infPush r (infPush q c) := by
  funext z
  apply le_antisymm
  · apply le_infPush
    intro y hy
    apply le_infPush
    intro x hx
    apply sInf_le
    exact ⟨x, by simp [Function.comp_def, hx, hy], rfl⟩
  · apply le_infPush
    intro x hx
    change r (q x) = z at hx
    rw [← hx]
    calc
      infPush r (infPush q c) (r (q x)) ≤ infPush q c (q x) := infPush_le r (infPush q c) (q x)
      _ ≤ c x := infPush_le q c x

/-- Supremal folds compose exactly. -/
theorem supPush_comp (q : X → Y) (r : Y → Z) (c : X → L) :
    supPush (r ∘ q) c = supPush r (supPush q c) := by
  funext z
  apply le_antisymm
  · apply supPush_le
    intro x hx
    change r (q x) = z at hx
    rw [← hx]
    calc
      c x ≤ supPush q c (q x) := le_supPush q c x
      _ ≤ supPush r (supPush q c) (r (q x)) := le_supPush r (supPush q c) (q x)
  · apply supPush_le
    intro y hy
    apply supPush_le
    intro x hx
    apply le_sSup
    exact ⟨x, by simp [Function.comp_def, hx, hy], rfl⟩

end CompleteOrder

section Quadratic

theorem Schur_completion (x y : ℚ) :
    5 * x^2 + 4*x*y + 3*y^2 = 3*(y + 2*x/3)^2 + 11*x^2/3 := by ring

theorem Schur_lower_bound (x y : ℚ) :
    11*x^2/3 ≤ 5*x^2 + 4*x*y + 3*y^2 := by
  rw [Schur_completion]
  nlinarith [sq_nonneg (y + 2*x/3)]

theorem Schur_minimizer (x : ℚ) :
    5*x^2 + 4*x*(-2*x/3) + 3*(-2*x/3)^2 = 11*x^2/3 := by ring

end Quadratic

/-- Collision evaluation clones root zero with root one. -/
def collisionEval (j r : Fin 8) : ℤ :=
  let r' : Fin 8 := if r = 0 then 1 else r
  if j = r' then 7 else -1

def collisionAug (j : Fin 8) (i : Fin 7) : ℤ :=
  collisionEval j (Fin.castSucc i) - collisionEval j 7

theorem collision_loses_first_difference : ∀ j : Fin 8,
    collisionAug j 0 - collisionAug j 1 = 0 := by decide

def firstJet (i : Fin 7) : ℤ := if i = 0 then 1 else if i = 1 then -1 else 0

theorem firstJet_detects_lost_direction : firstJet 0 - firstJet 1 = 2 := by decide

section Response

/-- Conditional expectation onto the first Boolean coordinate. -/
def projectFirst (f : Bool → Bool → Bool → ℚ) : Bool → Bool → Bool → ℚ :=
  fun x _ _ => (f x false false + f x false true + f x true false + f x true true) / 4

theorem projectFirst_idempotent (f : Bool → Bool → Bool → ℚ) :
    projectFirst (projectFirst f) = projectFirst f := by
  funext x y z
  simp [projectFirst]
  ring

theorem projectFirst_linear (f g : Bool → Bool → Bool → ℚ) :
    projectFirst (fun x y z => f x y z + g x y z) =
      fun x y z => projectFirst f x y z + projectFirst g x y z := by
  funext x y z
  simp [projectFirst]
  ring

end Response

section Periodic

abbrev Z24 := ZMod 24

def twist24 (x : Z24 × Z24) : Z24 × Z24 := (x.1, x.2 + x.1)
def duality24 (x : Z24 × Z24) : Z24 × Z24 := (x.1, -x.2)
def twistPow24 (n : ℕ) (x : Z24 × Z24) : Z24 × Z24 := (x.1, x.2 + n * x.1)

theorem twistPow24_period (x : Z24 × Z24) : twistPow24 24 x = x := by
  rcases x with ⟨r, d⟩
  simp [twistPow24, show (24 : Z24) = 0 by decide]

theorem twistPow24_not_twelve : twistPow24 12 (1, 0) ≠ (1, 0) := by
  decide

theorem duality_twist24_duality (x : Z24 × Z24) :
    duality24 (twist24 (duality24 x)) = (x.1, x.2 - x.1) := by
  rcases x with ⟨r, d⟩
  simp [duality24, twist24]
  abel

end Periodic

end EnvLean.ExtremalResponse234

#print axioms EnvLean.ExtremalResponse234.infPush_comp
#print axioms EnvLean.ExtremalResponse234.supPush_comp
#print axioms EnvLean.ExtremalResponse234.Schur_lower_bound
#print axioms EnvLean.ExtremalResponse234.collision_loses_first_difference
#print axioms EnvLean.ExtremalResponse234.projectFirst_idempotent
#print axioms EnvLean.ExtremalResponse234.twistPow24_period

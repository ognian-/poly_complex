import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Tactic

/-!
Selective Theory264 kernel. Ordinary relator moves preserve the normal
closure, and supplied typed paths compose with additive atomic length.
This does not prove AC, implement word reduction, formalize stable deletion,
or instantiate the Python certificates. No sibling Lean source is imported.
-/
namespace EnvLean.Theory264AC

universe u

variable {G ι : Type*} [Group G] [DecidableEq ι]

inductive OrdinaryStep : (ι → G) → (ι → G) → Prop where
  | invert (r : ι → G) (i : ι) :
      OrdinaryStep r (Function.update r i (r i)⁻¹)
  | multiply (r : ι → G) (i j : ι) (hne : i ≠ j) :
      OrdinaryStep r (Function.update r i (r i * r j))
  | conjugate (r : ι → G) (i : ι) (w : G) :
      OrdinaryStep r (Function.update r i (w * r i * w⁻¹))

theorem step_all_mem_iff {r s : ι → G} (h : OrdinaryStep r s)
    (N : Subgroup G) [N.Normal] :
    (∀ i, r i ∈ N) ↔ (∀ i, s i ∈ N) := by
  cases h with
  | invert i =>
      constructor
      · intro hr k
        by_cases hk : k = i
        · subst k
          simpa using N.inv_mem (hr i)
        · simpa [Function.update, hk] using hr k
      · intro hs k
        by_cases hk : k = i
        · subst k
          have hi : (r i)⁻¹ ∈ N := by simpa using hs i
          simpa using N.inv_mem hi
        · simpa [Function.update, hk] using hs k
  | multiply i j hne =>
      constructor
      · intro hr k
        by_cases hk : k = i
        · subst k
          simpa using N.mul_mem (hr i) (hr j)
        · simpa [Function.update, hk] using hr k
      · intro hs k
        by_cases hk : k = i
        · subst k
          have hi : r i * r j ∈ N := by simpa using hs i
          have hj : r j ∈ N := by simpa [Function.update, Ne.symm hne] using hs j
          simpa [mul_assoc] using N.mul_mem hi (N.inv_mem hj)
        · simpa [Function.update, hk] using hs k
  | conjugate i w =>
      constructor
      · intro hr k
        by_cases hk : k = i
        · subst k
          simpa using (inferInstance : N.Normal).conj_mem (r i) (hr i) w
        · simpa [Function.update, hk] using hr k
      · intro hs k
        by_cases hk : k = i
        · subst k
          have hi : w * r i * w⁻¹ ∈ N := by simpa using hs i
          simpa [mul_assoc] using
            (inferInstance : N.Normal).conj_mem (w * r i * w⁻¹) hi w⁻¹
        · simpa [Function.update, hk] using hs k

theorem normalClosure_preserved {r s : ι → G} (h : OrdinaryStep r s) :
    Subgroup.normalClosure (Set.range r) = Subgroup.normalClosure (Set.range s) := by
  apply le_antisymm
  · apply Subgroup.normalClosure_le_normal
    rintro _ ⟨i, rfl⟩
    apply ((step_all_mem_iff h _).mpr ?_) i
    intro j
    exact Subgroup.subset_normalClosure ⟨j, rfl⟩
  · apply Subgroup.normalClosure_le_normal
    rintro _ ⟨i, rfl⟩
    apply ((step_all_mem_iff h _).mp ?_) i
    intro j
    exact Subgroup.subset_normalClosure ⟨j, rfl⟩

inductive NativePath {α : Type u} (step : α → α → Prop) : α → α → Type u where
  | nil (a : α) : NativePath step a a
  | cons {a b c : α} (edge : step a b) (tail : NativePath step b c) : NativePath step a c

namespace NativePath
variable {α : Type*} {step : α → α → Prop} {a b c : α}

def length : {a b : α} → NativePath step a b → Nat
  | _, _, .nil _ => 0
  | _, _, .cons _ tail => 1 + length tail

def append : {a b c : α} → NativePath step a b → NativePath step b c → NativePath step a c
  | _, _, _, .nil _, q => q
  | _, _, _, .cons edge tail, q => .cons edge (append tail q)

theorem length_append (p : NativePath step a b) (q : NativePath step b c) :
    length (append p q) = length p + length q := by
  induction p with
  | nil => simp [append, length]
  | cons edge tail ih => simp [append, length, ih, Nat.add_assoc]

theorem preserves {β : Type*} (observer : α → β)
    (each : ∀ {x y}, step x y → observer x = observer y)
    (p : NativePath step a b) : observer a = observer b := by
  induction p with
  | nil => rfl
  | cons edge tail ih => exact (each edge).trans ih

end NativePath

theorem path_normalClosure_preserved {r s : ι → G} (p : NativePath OrdinaryStep r s) :
    Subgroup.normalClosure (Set.range r) = Subgroup.normalClosure (Set.range s) :=
  p.preserves (fun r => Subgroup.normalClosure (Set.range r)) normalClosure_preserved

#print axioms normalClosure_preserved
#print axioms NativePath.length_append
#print axioms path_normalClosure_preserved
end EnvLean.Theory264AC

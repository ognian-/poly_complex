import Mathlib

/- Finite kernel-incidence and literal group-word kernels only. This does not
formalize Haar convergence, solid categories, Hodge classes or the full AC compiler. -/
namespace Theory279
open Finset

theorem three_kernel_card {A : Type*} [DecidableEq A]
    (s t u k : Finset A) (h1 : s ∩ t = k) (h2 : s ∩ u = k)
    (h3 : t ∩ u = k) :
    (s ∪ t ∪ u).card + 2 * k.card = s.card + t.card + u.card := by
  have h4 : (s ∪ t) ∩ u = k := by
    rw [union_inter_distrib_right, h2, h3, union_self]
  have a := card_union_add_card_inter s t
  have b := card_union_add_card_inter (s ∪ t) u
  rw [h1] at a
  rw [h4] at b
  omega

theorem three_kernel_complement {A : Type*} [Fintype A] [DecidableEq A]
    (s t u k : Finset A) (h1 : s ∩ t = k) (h2 : s ∩ u = k)
    (h3 : t ∩ u = k) :
    (univ \ (s ∪ t ∪ u)).card + s.card + t.card + u.card =
      Fintype.card A + 2 * k.card := by
  have a := three_kernel_card s t u k h1 h2 h3
  have b := card_sdiff_add_card_eq_card (show s ∪ t ∪ u ⊆ univ from subset_univ _)
  simp only [card_univ] at b
  omega

theorem terminal_relator_substitution {G : Type*} [Group G] (w a b : G) :
    (w * a) * (b * a)⁻¹ = w * b⁻¹ := by
  group

#print axioms three_kernel_card
#print axioms three_kernel_complement
#print axioms terminal_relator_substitution
end Theory279

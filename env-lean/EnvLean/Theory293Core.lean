import Mathlib

namespace Theory293

def RelComp {A : Type*} (R S : A → A → Prop) (x z : A) : Prop :=
  ∃ y, R x y ∧ S y z

theorem relation_composition_assoc {A : Type*} (R S T : A → A → Prop)
    (x z : A) : RelComp (RelComp R S) T x z ↔ RelComp R (RelComp S T) x z := by
  simp only [RelComp]
  aesop

def Follows {B : Type*} (Q : B → B → Prop) (b : B) : List B → Prop
  | [] => True
  | c :: cs => Q b c ∧ Follows Q c cs

def Lifts {A B : Type*} (p : A → B) (P : A → A → Prop) (x : A) : List B → Prop
  | [] => True
  | b :: bs => ∃ y, p y = b ∧ P x y ∧ Lifts p P y bs

theorem local_lifting_global {A B : Type*} (p : A → B)
    (P : A → A → Prop) (Q : B → B → Prop)
    (h : ∀ x b, Q (p x) b → ∃ y, p y = b ∧ P x y)
    (bs : List B) : ∀ x, Follows Q (p x) bs → Lifts p P x bs := by
  induction bs with
  | nil => simp [Follows, Lifts]
  | cons b bs ih =>
      intro x hx
      obtain ⟨hab, hbs⟩ := hx
      obtain ⟨y, hy, hxy⟩ := h x b hab
      exact ⟨y, hy, hxy, ih y (by simpa [hy] using hbs)⟩

theorem doubled_filler {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    (d : A →+ B) (b k : A) (z c : B)
    (hb : d b = z + c) (hk : d k = -(c + c)) :
    d (b + b + k) = z + z := by
  simp only [map_add, hb, hk]
  abel

#print axioms relation_composition_assoc
#print axioms local_lifting_global
#print axioms doubled_filler
end Theory293

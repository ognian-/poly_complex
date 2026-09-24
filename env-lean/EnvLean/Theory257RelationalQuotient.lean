import Mathlib

/-!
# Theory 257: relational quotient, with the missing saturation made explicit

The direct image of a binary-operation graph is always a relation. It need not
make the square with the original (functional) quotient map commute. The square
is lax; equality is equivalent to constancy of the quotient output on input
fibres. No surjectivity is needed for these statements on represented inputs.

This is a new append-only correction kernel, not a rewrite of the historical
relational-residual-transfer theorem. No geometric realization is asserted.
-/

namespace EnvLean.Theory257RelationalQuotient

universe u v w

def Graph {A : Type u} {B : Type v} (f : A → B) : A → B → Prop :=
  fun a b => f a = b

def Converse {A : Type u} {B : Type v} (r : A → B → Prop) : B → A → Prop :=
  fun b a => r a b

def Compose {A : Type u} {B : Type v} {C : Type w}
    (s : B → C → Prop) (r : A → B → Prop) : A → C → Prop :=
  fun a c => ∃ b, r a b ∧ s b c

variable {X : Type u} {Y : Type v}

def QuotientOperation (q : X → Y) (m : X → X → X)
    (input : Y × Y) (output : Y) : Prop :=
  ∃ a b, q a = input.1 ∧ q b = input.2 ∧ q (m a b) = output

def SourceOutput (q : X → Y) (m : X → X → X)
    (input : X × X) (output : Y) : Prop :=
  q (m input.1 input.2) = output

def PulledOutput (q : X → Y) (m : X → X → X)
    (input : X × X) (output : Y) : Prop :=
  QuotientOperation q m (q input.1, q input.2) output

def FibreConstant (q : X → Y) (m : X → X → X) : Prop :=
  ∀ a b c d, q a = q c → q b = q d → q (m a b) = q (m c d)

/-- RT.1 is the direct image: the input legs must be converse relations. -/
theorem direct_image_identity (q : X → Y) (m : X → X → X)
    (input : Y × Y) (output : Y) :
    QuotientOperation q m input output ↔
      Compose (Graph q)
        (Compose (Graph (fun p : X × X => m p.1 p.2))
          (Converse (Graph (fun p : X × X => (q p.1, q p.2)))))
        input output := by
  constructor
  · rintro ⟨a, b, ha, hb, hm⟩
    refine ⟨m a b, ⟨(a, b), ?_, rfl⟩, hm⟩
    exact Prod.ext ha hb
  · rintro ⟨x, ⟨⟨a, b⟩, hab, hmx⟩, hqx⟩
    change (q a, q b) = input at hab
    change m a b = x at hmx
    change q x = output at hqx
    exact ⟨a, b, congrArg Prod.fst hab, congrArg Prod.snd hab, hmx ▸ hqx⟩

/-- The ordinary functional square always gives inclusion, not equality. -/
theorem lax_inclusion (q : X → Y) (m : X → X → X)
    (input : X × X) (output : Y) :
    SourceOutput q m input output → PulledOutput q m input output := by
  intro h
  exact ⟨input.1, input.2, rfl, rfl, h⟩

/-- Saturating input representatives is exactly what the pulled relation does. -/
theorem input_saturation_identity (q : X → Y) (m : X → X → X)
    (input : X × X) (output : Y) :
    PulledOutput q m input output ↔
      ∃ a b, q a = q input.1 ∧ q b = q input.2 ∧
        SourceOutput q m (a, b) output := by
  rfl

/-- Equality of the original square is precisely the descent/congruence guard. -/
theorem square_equality_iff_fibre_constant (q : X → Y) (m : X → X → X) :
    (∀ input output, SourceOutput q m input output ↔
      PulledOutput q m input output) ↔ FibreConstant q m := by
  constructor
  · intro h a b c d hac hbd
    have hp : PulledOutput q m (c, d) (q (m a b)) :=
      ⟨a, b, hac, hbd, rfl⟩
    exact ((h (c, d) (q (m a b))).mpr hp).symm
  · intro h input output
    constructor
    · exact lax_inclusion q m input output
    · rintro ⟨a, b, ha, hb, hm⟩
      exact (h a b input.1 input.2 ha hb).symm.trans hm

/-- Surjectivity is needed only if nonempty output is claimed for all Y-inputs. -/
theorem nonempty_of_surjective (q : X → Y) (m : X → X → X)
    (hq : Function.Surjective q) (input : Y × Y) :
    ∃ output, QuotientOperation q m input output := by
  obtain ⟨a, ha⟩ := hq input.1
  obtain ⟨b, hb⟩ := hq input.2
  exact ⟨q (m a b), a, b, ha, hb, rfl⟩

/-! A kernel-reduced hostile: additive F7 modulo multiplication by ±1.
Fin 7 addition is addition modulo seven. The canonical sign-orbit labels
0,1,2,3 represent {0}, {1,6}, {2,5}, {3,4}. -/

def signClass (a : Fin 7) : Fin 4 :=
  if h : a.val ≤ 3 then ⟨a.val, by omega⟩ else ⟨7 - a.val, by omega⟩

def add7 (a b : Fin 7) : Fin 7 := a + b

theorem signClass_surjective : Function.Surjective signClass := by decide

theorem signClass_fibre_one (a : Fin 7) :
    signClass a = 1 ↔ a = 1 ∨ a = 6 := by
  revert a
  decide

theorem signClass_same_fibre_iff (a b : Fin 7) :
    signClass a = signClass b ↔ a = b ∨ a = -b := by
  revert a b
  decide

theorem f7_fixed_input_output :
    SourceOutput signClass add7 (1, 1) 2 := by
  unfold SourceOutput
  decide

theorem f7_fixed_input_not_zero :
    ¬ SourceOutput signClass add7 (1, 1) 0 := by
  unfold SourceOutput
  decide

theorem f7_quotient_outputs (z : Fin 4) :
    QuotientOperation signClass add7 (1, 1) z ↔ z = 0 ∨ z = 2 := by
  revert z
  unfold QuotientOperation
  decide

theorem f7_strict_lax_witness :
    PulledOutput signClass add7 (1, 1) 0 ∧
      ¬ SourceOutput signClass add7 (1, 1) 0 := by
  unfold PulledOutput QuotientOperation SourceOutput
  decide

theorem f7_not_fibre_constant : ¬ FibreConstant signClass add7 := by
  intro h
  have bad := h 1 1 1 6 (by decide) (by decide)
  have unequal : signClass (add7 1 1) ≠ signClass (add7 1 6) := by decide
  exact unequal bad

theorem f7_square_not_equal :
    ¬ (∀ input output, SourceOutput signClass add7 input output ↔
      PulledOutput signClass add7 input output) := by
  intro h
  exact f7_not_fibre_constant
    ((square_equality_iff_fibre_constant signClass add7).mp h)

#print axioms direct_image_identity
#print axioms lax_inclusion
#print axioms square_equality_iff_fibre_constant
#print axioms f7_strict_lax_witness
#print axioms f7_square_not_equal

end EnvLean.Theory257RelationalQuotient

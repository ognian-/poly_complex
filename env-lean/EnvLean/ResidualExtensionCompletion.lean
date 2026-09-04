import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 1109: residual extension completion

This is a clean formalization of the leading anonymous Work 1108 request.
It proves the section normal form, its action/factor multiplication laws,
section gauge, and a nonsplit finite counterexample.  It does not import any
campaign implementation.
-/

namespace EnvLean.ResidualExtensionCompletion

variable {E Q : Type*} [Group E] [Group Q]

def kernelPart (p : E →* Q) (s : Q → E) (e : E) : E :=
  e * (s (p e))⁻¹

def sectionAction (s : Q → E) (q : Q) (k : E) : E :=
  s q * k * (s q)⁻¹

def sectionFactor (s : Q → E) (q r : Q) : E :=
  s q * s r * (s (q * r))⁻¹

theorem kernelPart_mem (p : E →* Q) (s : Q → E)
    (hs : ∀ q, p (s q) = q) (e : E) :
    p (kernelPart p s e) = 1 := by
  simp [kernelPart, hs]

theorem normalForm (p : E →* Q) (s : Q → E) (e : E) :
    kernelPart p s e * s (p e) = e := by
  simp [kernelPart, mul_assoc]

theorem normalForm_unique (p : E →* Q) (s : Q → E)
    (hs : ∀ q, p (s q) = q) (e k : E) (q : Q)
    (hk : p k = 1) (hform : k * s q = e) :
    q = p e ∧ k = kernelPart p s e := by
  have hp : q = p e := by
    have h := congrArg p hform
    simpa [map_mul, hk, hs] using h
  constructor
  · exact hp
  · calc
      k = e * (s q)⁻¹ := by rw [← hform]; simp [mul_assoc]
      _ = e * (s (p e))⁻¹ := by rw [← hp]
      _ = kernelPart p s e := rfl

theorem sectionAction_mem (p : E →* Q) (s : Q → E)
    (hs : ∀ q, p (s q) = q) (q : Q) (k : E) (hk : p k = 1) :
    p (sectionAction s q k) = 1 := by
  simp [sectionAction, hs, hk]

theorem sectionFactor_mem (p : E →* Q) (s : Q → E)
    (hs : ∀ q, p (s q) = q) (q r : Q) :
    p (sectionFactor s q r) = 1 := by
  simp [sectionFactor, hs]

theorem normalForm_mul (s : Q → E) (k l : E) (q r : Q) :
    (k * s q) * (l * s r) =
      (k * sectionAction s q l * sectionFactor s q r) * s (q * r) := by
  simp only [sectionAction, sectionFactor]
  group

theorem weakAction_identity (s : Q → E) (q r : Q) (k : E) :
    sectionAction s q (sectionAction s r k) =
      sectionFactor s q r * sectionAction s (q * r) k *
        (sectionFactor s q r)⁻¹ := by
  simp only [sectionAction, sectionFactor]
  group

theorem factor_identity (s : Q → E) (q r t : Q) :
    sectionFactor s q r * sectionFactor s (q * r) t =
      sectionAction s q (sectionFactor s r t) *
        sectionFactor s q (r * t) := by
  simp only [sectionAction, sectionFactor]
  simp only [mul_assoc]
  group

def changedSection (u s : Q → E) (q : Q) : E := u q * s q

theorem changedSection_is_section (p : E →* Q) (s u : Q → E)
    (hs : ∀ q, p (s q) = q) (hu : ∀ q, p (u q) = 1) (q : Q) :
    p (changedSection u s q) = q := by
  simp [changedSection, hs, hu]

omit [Group Q] in theorem changedAction (s u : Q → E) (q : Q) (k : E) :
    sectionAction (changedSection u s) q k =
      u q * sectionAction s q k * (u q)⁻¹ := by
  simp only [sectionAction, changedSection]
  group

theorem changedFactor (s u : Q → E) (q r : Q) :
    sectionFactor (changedSection u s) q r =
      u q * sectionAction s q (u r) * sectionFactor s q r *
        (u (q * r))⁻¹ := by
  simp only [sectionFactor, sectionAction, changedSection]
  group

def coordinateGauge (u : Q → E) (pair : E × Q) : E × Q :=
  (pair.1 * (u pair.2)⁻¹, pair.2)

omit [Group Q] in theorem coordinateGauge_intertwines (s u : Q → E) (k : E) (q : Q) :
    (coordinateGauge u (k, q)).1 *
      changedSection u s (coordinateGauge u (k, q)).2 = k * s q := by
  simp only [coordinateGauge, changedSection]
  group

theorem normalized_action (s : Q → E) (hs : s 1 = 1) (k : E) :
    sectionAction s 1 k = k := by
  simp [sectionAction, hs]

theorem normalized_factor_left (s : Q → E) (hs : s 1 = 1) (q : Q) :
    sectionFactor s 1 q = 1 := by
  simp [sectionFactor, hs]

theorem normalized_factor_right (s : Q → E) (hs : s 1 = 1) (q : Q) :
    sectionFactor s q 1 = 1 := by
  simp [sectionFactor, hs]

theorem zmod4_not_direct_product :
    ¬ Nonempty (ZMod 4 ≃+ (ZMod 2 × ZMod 2)) := by
  rintro ⟨equiv⟩
  have hchar (x : ZMod 2) : x + x = 0 := by
    have htwo : (2 : ZMod 2) = 0 := by decide
    calc
      x + x = 2 * x := by ring
      _ = 0 := by rw [htwo]; simp
  have hprod (x : ZMod 2 × ZMod 2) : x + x = 0 := by
    ext <;> apply hchar
  have h := hprod (equiv 1)
  have heq : equiv ((1 : ZMod 4) + 1) = equiv 0 := by
    rw [equiv.map_add]
    simpa using h
  have hz : (1 : ZMod 4) + 1 = 0 := equiv.injective heq
  exact (by decide : (1 : ZMod 4) + 1 ≠ 0) hz

end EnvLean.ResidualExtensionCompletion

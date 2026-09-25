import Mathlib.Tactic

/-!
Theory265 reusable group-algebra kernel. These equations justify the exact
right corrections in the witness-backed native compiler. They do NOT prove
the Python reducer, the native move IDs, stable AC, the geometric recognizer,
or a Python-to-Lean certificate bridge.
-/
namespace EnvLean.Theory265AC

variable {G : Type*} [Group G]

def conjugateLetters : List G → G → G
  | [], r => r
  | c :: cs, r => c * conjugateLetters cs r * c⁻¹

theorem conjugateLetters_eq (letters : List G) (r : G) :
    conjugateLetters letters r = letters.prod * r * letters.prod⁻¹ := by
  induction letters with
  | nil => simp [conjugateLetters]
  | cons c cs ih => simp [conjugateLetters, ih, mul_assoc]

theorem restoring_conjugated_row (c r : G) :
    c⁻¹ * (c * r * c⁻¹) * (c⁻¹)⁻¹ = r := by group

theorem positive_occurrence_correction (u w v z : G) :
    (u * w * v) * ((v⁻¹ * w⁻¹) * (z * w⁻¹) * (v⁻¹ * w⁻¹)⁻¹)
      = u * z * v := by group

theorem negative_occurrence_correction (u w v z : G) :
    (u * w⁻¹ * v) * (v⁻¹ * (z * w⁻¹)⁻¹ * (v⁻¹)⁻¹)
      = u * z⁻¹ * v := by group

theorem singleton_correction (u g v : G) :
    (u * g * v) * (v⁻¹ * g⁻¹ * v) = u * v := by group

#print axioms conjugateLetters_eq
#print axioms restoring_conjugated_row
#print axioms positive_occurrence_correction
#print axioms negative_occurrence_correction
#print axioms singleton_correction
end EnvLean.Theory265AC

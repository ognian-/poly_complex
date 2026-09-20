import Mathlib

set_option linter.style.header false

/-! # Exact EML jet inversion and finite spectral/Fox arithmetic -/

namespace EnvLean.EMLFoxFit218

structure PowerJet where
  value : ℚ
  first : ℚ
  second : ℚ
  deriving DecidableEq, Repr

def powerJet (s : ℚ) : PowerJet := ⟨1, -s, s * (s + 1)⟩

theorem recover_power_from_first (s : ℚ) : -(powerJet s).first = s := by
  simp [powerJet]

theorem power_second_consistency (s : ℚ) :
    (powerJet s).second = (powerJet s).first * ((powerJet s).first - 1) := by
  simp [powerJet]
  ring

theorem gamma_pole_step (a A n : ℚ) (hA : A ≠ 0) :
    ((-a - (n + 1)) / A) - ((-a - n) / A) = -1 / A := by
  field_simp
  ring

def zetaAone : ℚ := 1 / 3 + (1 / 2) * (1 / 4)
def zetaBone : ℚ := (5 / 6) * (1 / 2)

theorem zeta_A_one : zetaAone = 11 / 24 := by norm_num [zetaAone]
theorem zeta_B_one : zetaBone = 5 / 12 := by norm_num [zetaBone]
theorem equal_zero_mass_does_not_fix_zeta : zetaAone ≠ zetaBone := by
  norm_num [zetaAone, zetaBone]

def firstMomentA : ℚ := (1 / 3) * 1 + (1 / 2) * 4
def firstMomentB : ℚ := (5 / 6) * 2

theorem first_moment_A : firstMomentA = 7 / 3 := by norm_num [firstMomentA]
theorem first_moment_B : firstMomentB = 5 / 3 := by norm_num [firstMomentB]
theorem equal_mass_does_not_fix_first_moment : firstMomentA ≠ firstMomentB := by
  norm_num [firstMomentA, firstMomentB]

end EnvLean.EMLFoxFit218

#print axioms EnvLean.EMLFoxFit218.recover_power_from_first
#print axioms EnvLean.EMLFoxFit218.power_second_consistency
#print axioms EnvLean.EMLFoxFit218.gamma_pole_step
#print axioms EnvLean.EMLFoxFit218.zeta_A_one
#print axioms EnvLean.EMLFoxFit218.equal_zero_mass_does_not_fix_zeta
#print axioms EnvLean.EMLFoxFit218.equal_mass_does_not_fix_first_moment

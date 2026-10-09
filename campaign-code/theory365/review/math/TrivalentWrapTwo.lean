import Mathlib

/- A stable integral kernel only. This does not formalize the cubical receiver,
   tensor comparison, topology, geometry, analytic proof, or atlas admission. -/
namespace Theory365.TrivalentWrapTwo

def differential : Matrix (Fin 3) (Fin 3) ℤ :=
  !![-1, 1, 0; 0, -1, 1; 2, 0, -1]

def contraction : Matrix (Fin 3) (Fin 3) ℤ :=
  !![1, 1, 1; 2, 1, 1; 2, 2, 1]

theorem differential_contraction : differential * contraction = 1 := by decide

theorem contraction_differential : contraction * differential = 1 := by decide

end Theory365.TrivalentWrapTwo

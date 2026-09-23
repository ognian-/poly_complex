import EnvLean.Theory242Core

set_option linter.style.header false
set_option maxHeartbeats 2000000

/-!
# Theory 243 finite cycle-Laplacian kernel

The explicit rational Green kernel is checked on eight addressed vertices.
This does not formalize the analytic period integral or a Chow cycle map.
-/

namespace EnvLean.Theory243Core

private def dist8 (i j : Fin 8) : Nat := (i.val + 8 - j.val) % 8

private def lap (i j : Fin 8) : ℚ :=
  if i = j then 2 else if dist8 i j = 1 ∨ dist8 i j = 7 then -1 else 0

private def green (i j : Fin 8) : ℚ :=
  if dist8 i j = 0 then 21 / 32
  else if dist8 i j = 1 ∨ dist8 i j = 7 then 7 / 32
  else if dist8 i j = 2 ∨ dist8 i j = 6 then -3 / 32
  else if dist8 i j = 3 ∨ dist8 i j = 5 then -9 / 32
  else -11 / 32

private def proj (i j : Fin 8) : ℚ := if i = j then 7 / 8 else -1 / 8

theorem cycle_green_projector (i j : Fin 8) :
    (∑ k : Fin 8, lap i k * green k j) = proj i j := by
  fin_cases i <;> fin_cases j <;>
    norm_num [lap, green, proj, dist8, Fin.sum_univ_eight] <;>
    simp <;> norm_num

theorem period_chow_frame_scalar (x : ℚ) (h : x * x = 128 * x) :
    (x / 128) * (x / 128) = x / 128 := by
  calc
    (x / 128) * (x / 128) = (x * x) / (128 * 128) := by ring
    _ = (128 * x) / (128 * 128) := by rw [h]
    _ = x / 128 := by ring

end EnvLean.Theory243Core

#print axioms EnvLean.Theory243Core.cycle_green_projector
#print axioms EnvLean.Theory243Core.period_chow_frame_scalar

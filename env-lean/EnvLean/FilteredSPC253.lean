import EnvLean.FilteredSPC252

set_option linter.style.header false

/-!
# Concrete finite simple-root receiver for FilteredSPC

The carrier is the canonical coefficient vector `Fin A → ℚ` for
`ℚ[t]/(t^A)`.  `PowerSeries ℚ` is used only as an algebraic proof device:
the displayed `conv` formula and the Horner recurrence determine every
coefficient by finite rational arithmetic.  In particular, the concrete
branch return below supplies, rather than assumes, the `BranchCausal` gain
missing from `FilteredSPC252`.
-/

namespace EnvLean.FilteredSPC253

open EnvLean.FilteredSPC252

abbrev Jet (A : ℕ) := EnvLean.FilteredSPC252.Jet A

/-- Coefficient outside the represented range is zero. -/
def coeff {A : ℕ} (x : Jet A) (n : ℕ) : ℚ :=
  if h : n < A then x ⟨n, h⟩ else 0

/-- A finite jet embedded as a polynomial power series. -/
def lift {A : ℕ} (x : Jet A) : PowerSeries ℚ := PowerSeries.mk (coeff x)

/-- Coefficient truncation of a formal power series. -/
noncomputable def drop (A : ℕ) (p : PowerSeries ℚ) : Jet A :=
  fun k => PowerSeries.coeff k.val p

@[simp] theorem coeff_lift {A : ℕ} (x : Jet A) (n : ℕ) :
    PowerSeries.coeff n (lift x) = coeff x n := by
  simp [lift]

@[simp] theorem coeff_fin {A : ℕ} (x : Jet A) (k : Fin A) :
    coeff x k.val = x k := by
  simp [coeff, k.isLt]

@[simp] theorem drop_lift {A : ℕ} (x : Jet A) : drop A (lift x) = x := by
  funext k
  simp [drop]

theorem coeff_lift_drop {A : ℕ} (p : PowerSeries ℚ) {n : ℕ} (hn : n < A) :
    PowerSeries.coeff n (lift (drop A p)) = PowerSeries.coeff n p := by
  simp [coeff, hn, drop]

/-- Vector addition, the quotient's additive operation. -/
def add {A : ℕ} (x y : Jet A) : Jet A := fun k => x k + y k

/-- Vector subtraction, the quotient's additive difference. -/
def sub {A : ℕ} (x y : Jet A) : Jet A := fun k => x k - y k

/-- The constant class in the finite quotient. -/
def const (A : ℕ) (c : ℚ) : Jet A := fun k => if k.val = 0 then c else 0

/-- Terminating convolution for multiplication modulo `t^A`. -/
def conv {A : ℕ} (x y : Jet A) : Jet A := fun k =>
  ∑ ij ∈ Finset.HasAntidiagonal.antidiagonal k.val,
    coeff x ij.1 * coeff y ij.2

/-- Multiplication's exact finite coefficient formula. -/
theorem conv_eq {A : ℕ} (x y : Jet A) (k : Fin A) :
    conv x y k =
      ∑ ij ∈ Finset.HasAntidiagonal.antidiagonal k.val,
        coeff x ij.1 * coeff y ij.2 := rfl

@[simp] theorem drop_add (A : ℕ) (p q : PowerSeries ℚ) :
    drop A (p + q) = add (drop A p) (drop A q) := by
  funext k
  simp [drop, add]

@[simp] theorem drop_sub (A : ℕ) (p q : PowerSeries ℚ) :
    drop A (p - q) = sub (drop A p) (drop A q) := by
  funext k
  simp [drop, sub]

@[simp] theorem drop_C (A : ℕ) (c : ℚ) :
    drop A (PowerSeries.C c) = const A c := by
  funext k
  simp [drop, const, PowerSeries.coeff_C]

theorem drop_mul (A : ℕ) (p q : PowerSeries ℚ) :
    drop A (p * q) = conv (drop A p) (drop A q) := by
  funext k
  simp only [drop, conv, PowerSeries.coeff_mul]
  apply Finset.sum_congr rfl
  intro ij hij
  have hij' : ij.1 + ij.2 = k.val := Finset.HasAntidiagonal.mem_antidiagonal.mp hij
  have hi : ij.1 < A := by omega
  have hj : ij.2 < A := by omega
  simp [coeff, hi, hj, drop]

theorem drop_mul_lift {A : ℕ} (x y : Jet A) :
    drop A (lift x * lift y) = conv x y := by
  simp [drop_mul]

theorem drop_add_lift {A : ℕ} (x y : Jet A) :
    drop A (lift x + lift y) = add x y := by
  simp [drop_add]

theorem drop_sub_lift {A : ℕ} (x y : Jet A) :
    drop A (lift x - lift y) = sub x y := by
  simp [drop_sub]

/-- Horner evaluation of an outer polynomial with finite-jet coefficients.
The list is in ascending outer-variable degree. -/
def eval {A : ℕ} : List (Jet A) → Jet A → Jet A
  | [], _ => const A 0
  | c :: cs, x => add c (conv x (eval cs x))

/-- Horner evaluation in the ambient power-series proof ring. -/
noncomputable def seriesEval {A : ℕ} : List (Jet A) → PowerSeries ℚ → PowerSeries ℚ
  | [], _ => 0
  | c :: cs, x => lift c + x * seriesEval cs x

theorem drop_seriesEval {A : ℕ} (cs : List (Jet A)) (p : PowerSeries ℚ) :
    drop A (seriesEval cs p) = eval cs (drop A p) := by
  induction cs with
  | nil =>
      funext k
      simp [seriesEval, eval, const, drop]
  | cons c cs ih =>
      simp [seriesEval, eval, drop_add, drop_mul, ih]

theorem eval_eq_drop {A : ℕ} (cs : List (Jet A)) (x : Jet A) :
    eval cs x = drop A (seriesEval cs (lift x)) := by
  simpa using (drop_seriesEval cs (lift x)).symm

/-- Horner-form divided difference. It is finite and uses only the above
coefficient operations. -/
def dividedDiff {A : ℕ} : List (Jet A) → Jet A → Jet A → Jet A
  | [], _, _ => const A 0
  | _c :: cs, x, y => add (eval cs x) (conv y (dividedDiff cs x y))

noncomputable def seriesDividedDiff {A : ℕ} :
    List (Jet A) → PowerSeries ℚ → PowerSeries ℚ → PowerSeries ℚ
  | [], _, _ => 0
  | _c :: cs, x, y => seriesEval cs x + y * seriesDividedDiff cs x y

theorem drop_seriesDividedDiff {A : ℕ} (cs : List (Jet A))
    (p q : PowerSeries ℚ) :
    drop A (seriesDividedDiff cs p q) =
      dividedDiff cs (drop A p) (drop A q) := by
  induction cs with
  | nil =>
      funext k
      simp [seriesDividedDiff, dividedDiff, const, drop]
  | cons c cs ih =>
      simp [seriesDividedDiff, dividedDiff, drop_add, drop_mul,
        drop_seriesEval, ih]

theorem dividedDiff_eq_drop {A : ℕ} (cs : List (Jet A)) (x y : Jet A) :
    dividedDiff cs x y =
      drop A (seriesDividedDiff cs (lift x) (lift y)) := by
  simpa using (drop_seriesDividedDiff cs (lift x) (lift y)).symm

/-- The actual divided-difference identity in the ambient ring. -/
theorem seriesEval_sub {A : ℕ} (cs : List (Jet A))
    (x y : PowerSeries ℚ) :
    seriesEval cs x - seriesEval cs y =
      (x - y) * seriesDividedDiff cs x y := by
  induction cs with
  | nil => simp [seriesEval, seriesDividedDiff]
  | cons c cs ih =>
      simp only [seriesEval, seriesDividedDiff]
      calc
        lift c + x * seriesEval cs x - (lift c + y * seriesEval cs y) =
            (x - y) * seriesEval cs x + y * (seriesEval cs x - seriesEval cs y) := by ring
        _ = (x - y) * (seriesEval cs x + y * seriesDividedDiff cs x y) := by
          rw [ih]
          ring

/-- Exact divided-difference identity in the finite coefficient quotient. -/
theorem eval_sub {A : ℕ} (cs : List (Jet A)) (x y : Jet A) :
    sub (eval cs x) (eval cs y) =
      conv (sub x y) (dividedDiff cs x y) := by
  have h := congrArg (drop A) (seriesEval_sub cs (lift x) (lift y))
  simpa [drop_sub, drop_mul, eval_eq_drop, dividedDiff_eq_drop] using h

theorem series_coeff_zero_mul (p q : PowerSeries ℚ) :
    PowerSeries.coeff 0 (p * q) =
      PowerSeries.coeff 0 p * PowerSeries.coeff 0 q := by
  rw [PowerSeries.coeff_mul, Finset.Nat.antidiagonal_zero]
  simp

/-- Evaluation of the constant coefficient, still by finite Horner recursion. -/
def constantEval {A : ℕ} : List (Jet A) → ℚ → ℚ
  | [], _ => 0
  | c :: cs, a => coeff c 0 + a * constantEval cs a

/-- Derivative of that degree-zero polynomial, also by Horner recursion. -/
def constantDeriv {A : ℕ} : List (Jet A) → ℚ → ℚ
  | [], _ => 0
  | _c :: cs, a => constantEval cs a + a * constantDeriv cs a

theorem seriesEval_coeff_zero {A : ℕ} (cs : List (Jet A))
    (x : PowerSeries ℚ) :
    PowerSeries.coeff 0 (seriesEval cs x) =
      constantEval cs (PowerSeries.coeff 0 x) := by
  induction cs with
  | nil => simp [seriesEval, constantEval]
  | cons c cs ih =>
      simp only [seriesEval, constantEval, map_add]
      rw [series_coeff_zero_mul]
      rw [coeff_lift, ih]

theorem seriesDividedDiff_coeff_zero {A : ℕ} (cs : List (Jet A))
    (x y : PowerSeries ℚ)
    (hx : PowerSeries.coeff 0 x = PowerSeries.coeff 0 y) :
    PowerSeries.coeff 0 (seriesDividedDiff cs x y) =
      constantDeriv cs (PowerSeries.coeff 0 x) := by
  induction cs with
  | nil => simp [seriesDividedDiff, constantDeriv]
  | cons c cs ih =>
      simp only [seriesDividedDiff, constantDeriv, map_add]
      rw [series_coeff_zero_mul]
      rw [seriesEval_coeff_zero, ih, ← hx]

/-- A zero constant factor shifts every coefficient agreement one grade.
This is the concrete finite-convolution gain lemma. -/
theorem mul_gain {r : ℕ} (p q z : PowerSeries ℚ)
    (hpq : ∀ n, n < r → PowerSeries.coeff n p = PowerSeries.coeff n q)
    (hz : PowerSeries.coeff 0 z = 0) :
    ∀ n, n < r + 1 →
      PowerSeries.coeff n (p * z) = PowerSeries.coeff n (q * z) := by
  intro n hn
  simp only [PowerSeries.coeff_mul]
  apply Finset.sum_congr rfl
  intro ij hij
  have hij' : ij.1 + ij.2 = n := Finset.HasAntidiagonal.mem_antidiagonal.mp hij
  by_cases hj : ij.2 = 0
  · simp [hj, hz]
  · have hi : ij.1 < r := by omega
    rw [hpq ij.1 hi]

/-- Frozen-derivative correction on the chosen finite branch. -/
noncomputable def frozenSeries {A : ℕ} (cs : List (Jet A)) (d : ℚ)
    (x : PowerSeries ℚ) : PowerSeries ℚ :=
  x - PowerSeries.C d⁻¹ * seriesEval cs x

def frozen {A : ℕ} (cs : List (Jet A)) (d : ℚ) (x : Jet A) : Jet A :=
  sub x (conv (const A d⁻¹) (eval cs x))

theorem frozen_eq_drop {A : ℕ} (cs : List (Jet A)) (d : ℚ) (x : Jet A) :
    frozen cs d x = drop A (frozenSeries cs d (lift x)) := by
  simp [frozen, frozenSeries, drop_sub, drop_mul, eval_eq_drop]

theorem frozenSeries_sub {A : ℕ} (cs : List (Jet A)) (d : ℚ)
    (x y : PowerSeries ℚ) :
    frozenSeries cs d x - frozenSeries cs d y =
      (x - y) * (1 - PowerSeries.C d⁻¹ * seriesDividedDiff cs x y) := by
  unfold frozenSeries
  calc
    x - PowerSeries.C d⁻¹ * seriesEval cs x -
        (y - PowerSeries.C d⁻¹ * seriesEval cs y) =
        (x - y) - PowerSeries.C d⁻¹ *
          (seriesEval cs x - seriesEval cs y) := by ring
    _ = (x - y) * (1 - PowerSeries.C d⁻¹ * seriesDividedDiff cs x y) := by
      rw [seriesEval_sub]
      ring

theorem branch_coeff_zero {A : ℕ} {a : ℚ}
    (x : BranchJet A a) (hA : 0 < A) :
    PowerSeries.coeff 0 (lift x.1) = a := by
  rw [coeff_lift]
  simpa [coeff, hA] using x.2 ⟨0, hA⟩ rfl

/-- A root of the degree-zero equation makes the frozen return preserve its
chosen constant-root branch. -/
theorem frozen_preserves {A : ℕ} (cs : List (Jet A)) (a d : ℚ)
    (hroot : constantEval cs a = 0) (x : BranchJet A a) :
    ∀ k : Fin A, k.val = 0 → frozen cs d x.1 k = a := by
  intro k hk
  have hA : 0 < A := by omega
  have hx := branch_coeff_zero x hA
  rw [frozen_eq_drop]
  change PowerSeries.coeff k.val (frozenSeries cs d (lift x.1)) = a
  rw [hk]
  simp only [frozenSeries, map_sub, PowerSeries.coeff_C_mul]
  change PowerSeries.coeff 0 (lift x.1) -
    d⁻¹ * PowerSeries.coeff 0 (seriesEval cs (lift x.1)) = a
  rw [hx, seriesEval_coeff_zero, hx, hroot]
  simp

/-- The executable finite return restricted to one constant-root branch. -/
def branchReturn {A : ℕ} (cs : List (Jet A)) (a d : ℚ)
    (hroot : constantEval cs a = 0) : BranchJet A a → BranchJet A a :=
  fun x => ⟨frozen cs d x.1, frozen_preserves cs a d hroot x⟩

/-- The branch gain is now a theorem about the concrete polynomial return,
not a field in an assumed `BranchCausal` certificate. -/
theorem branchReturn_gain {A : ℕ} (cs : List (Jet A)) (a d : ℚ)
    (hroot : constantEval cs a = 0)
    (hd : d ≠ 0) (hderiv : constantDeriv cs a = d)
    (r : ℕ) (x y : BranchJet A a)
    (hxy : BranchAgree r x y) :
    BranchAgree (r + 1) (branchReturn cs a d hroot x)
      (branchReturn cs a d hroot y) := by
  intro k hk
  have hA : 0 < A := by omega
  have hx0 := branch_coeff_zero x hA
  have hy0 := branch_coeff_zero y hA
  have hxy' : ∀ n, n < r →
      PowerSeries.coeff n (lift x.1) = PowerSeries.coeff n (lift y.1) := by
    intro n hn
    simp only [coeff_lift]
    by_cases hnA : n < A
    · simpa [coeff, hnA] using hxy ⟨n, hnA⟩ hn
    · simp [coeff, hnA]
  let z : PowerSeries ℚ :=
    1 - PowerSeries.C d⁻¹ * seriesDividedDiff cs (lift x.1) (lift y.1)
  have hz : PowerSeries.coeff 0 z = 0 := by
    have hdd := seriesDividedDiff_coeff_zero cs (lift x.1) (lift y.1)
      (by rw [hx0, hy0])
    dsimp [z]
    simp only [map_sub, PowerSeries.coeff_C_mul]
    rw [PowerSeries.coeff_zero_one]
    change 1 - d⁻¹ * PowerSeries.coeff 0
      (seriesDividedDiff cs (lift x.1) (lift y.1)) = 0
    rw [hdd, hx0, hderiv]
    field_simp
    ring
  have hdiff : ∀ n, n < r →
      PowerSeries.coeff n (lift x.1 - lift y.1) =
        PowerSeries.coeff n (0 : PowerSeries ℚ) := by
    intro n hn
    simp [hxy' n hn]
  have hg := mul_gain (lift x.1 - lift y.1) 0 z hdiff hz k.val hk
  have hzero : PowerSeries.coeff k.val
      (frozenSeries cs d (lift x.1) - frozenSeries cs d (lift y.1)) = 0 := by
    rw [frozenSeries_sub]
    simpa [z] using hg
  have heq : PowerSeries.coeff k.val (frozenSeries cs d (lift x.1)) =
      PowerSeries.coeff k.val (frozenSeries cs d (lift y.1)) := by
    exact sub_eq_zero.mp (by simpa using hzero)
  change frozen cs d x.1 k = frozen cs d y.1 k
  rw [frozen_eq_drop, frozen_eq_drop]
  exact heq

/-- The receiver-local certificate that instantiates the conditional finite
kernel from Theory 252, for every finite target `A`. -/
def simpleRootCausal {A : ℕ} (cs : List (Jet A)) (a d : ℚ)
    (hroot : constantEval cs a = 0) (hd : d ≠ 0)
    (hderiv : constantDeriv cs a = d) : BranchCausal A a where
  T := branchReturn cs a d hroot
  gain := branchReturn_gain cs a d hroot hd hderiv

/-- Multiplication by a rational constant in the quotient is coordinatewise
scalar multiplication. -/
theorem conv_const {A : ℕ} (c : ℚ) (x : Jet A) (k : Fin A) :
    conv (const A c) x k = c * x k := by
  have h := congrFun (drop_mul A (PowerSeries.C c) (lift x)) k
  simpa [drop_C, drop_lift, drop, PowerSeries.coeff_C_mul] using h.symm

/-- Fixedness of the frozen correction is equivalent to an exact zero
polynomial residual when the degree-zero derivative is invertible. -/
theorem fixed_iff_root {A : ℕ} (cs : List (Jet A)) (d : ℚ)
    (hd : d ≠ 0) (x : Jet A) :
    frozen cs d x = x ↔ eval cs x = const A 0 := by
  constructor
  · intro h
    funext k
    have hk := congrFun h k
    have hzero : d⁻¹ * eval cs x k = 0 := by
      simpa [frozen, sub, conv_const] using hk
    have hval : eval cs x k = 0 := by
      exact (mul_eq_zero.mp hzero).resolve_left (inv_ne_zero hd)
    simpa [const] using hval
  · intro h
    funext k
    have hk := congrFun h k
    simp [frozen, sub, conv_const, hk, const]

/-- For every positive finite target `A`, the executable frozen return
reaches an exact root in at most `A-1` passes. This is the concrete client
of `FilteredSPC252.BranchCausal.finite_fixed`. -/
theorem finite_root {A : ℕ} (cs : List (Jet A)) (a d : ℚ)
    (hA : 0 < A) (hroot : constantEval cs a = 0)
    (hd : d ≠ 0) (hderiv : constantDeriv cs a = d)
    (x₀ : BranchJet A a) :
    eval cs (branchIterate (branchReturn cs a d hroot) (A - 1) x₀).1 =
      const A 0 := by
  let C := simpleRootCausal cs a d hroot hd hderiv
  have hfixed := C.finite_fixed hA x₀
  exact (fixed_iff_root cs d hd _).mp (congrArg Subtype.val hfixed)

/-- The exact finite root is unique inside the selected constant-root
branch. Different branches are intentionally not identified. -/
theorem root_unique_on_branch {A : ℕ} (cs : List (Jet A)) (a d : ℚ)
    (hroot : constantEval cs a = 0) (hd : d ≠ 0)
    (hderiv : constantDeriv cs a = d)
    (x y : BranchJet A a)
    (hx : eval cs x.1 = const A 0) (hy : eval cs y.1 = const A 0) :
    x = y := by
  let C := simpleRootCausal cs a d hroot hd hderiv
  apply C.fixed_unique
  · apply Subtype.ext
    exact (fixed_iff_root cs d hd x.1).mpr hx
  · apply Subtype.ext
    exact (fixed_iff_root cs d hd y.1).mpr hy

/-- The monomial `t` in a finite quotient, with zero constant term. -/
def tJet (A : ℕ) : Jet A := fun k => if k.val = 1 then 1 else 0

/-- The concrete finite equation `x² = 1+t`. -/
def squareOnePlusT (A : ℕ) : List (Jet A) :=
  [sub (const A (-1)) (tJet A), const A 0, const A 1]

theorem squareOnePlusT_data {A : ℕ} (hA : 0 < A) :
    constantEval (squareOnePlusT A) 1 = 0 ∧
      constantDeriv (squareOnePlusT A) 1 = 2 := by
  constructor <;>
    norm_num [squareOnePlusT, constantEval, constantDeriv,
      coeff, sub, const, tJet, hA]

/-- A fully concrete instance of the branch-causal certificate, uniformly
in the positive quotient target. -/
def squareOnePlusTCausal {A : ℕ} (hA : 0 < A) : BranchCausal A 1 :=
  simpleRootCausal (squareOnePlusT A) 1 2
    (squareOnePlusT_data hA).1 (by norm_num) (squareOnePlusT_data hA).2

/-- At `A=2`, the multiple-root polynomial `x²` has two distinct lifts in
the constant-zero branch: `0` and `t`. Thus the simple-root guard cannot be
dropped from branch uniqueness. -/
theorem multiple_root_nonunique :
    eval [const 2 0, const 2 0, const 2 1] (const 2 0) = const 2 0 ∧
    eval [const 2 0, const 2 0, const 2 1] (tJet 2) = const 2 0 ∧
    const 2 0 ≠ tJet 2 := by
  constructor
  · decide +kernel
  constructor
  · decide +kernel
  · decide +kernel

/-- For `x²=1` modulo `t`, the frozen return at the `a=1` branch is not
globally causal: it sends constants `0` and `1` to `1/2` and `1`. -/
theorem global_gain_fails :
    ¬ (∀ (r : ℕ) (x y : Jet 1), Agree r x y →
      Agree (r + 1)
        (frozen [const 1 (-1), const 1 0, const 1 1] 2 x)
        (frozen [const 1 (-1), const 1 0, const 1 1] 2 y)) := by
  intro h
  have hg := h 0 (const 1 0) (const 1 1) (agree_zero _ _)
  have hv := hg ⟨0, by decide⟩ (by decide)
  have hne : frozen [const 1 (-1), const 1 0, const 1 1] 2 (const 1 0)
      ⟨0, by decide⟩ ≠
      frozen [const 1 (-1), const 1 0, const 1 1] 2 (const 1 1)
      ⟨0, by decide⟩ := by decide +kernel
  exact hne hv

/-!
## Compatible inverse limit (separate from finite lifting)

`PowerSeries ℚ` is the complete, separated coefficientwise inverse limit of
the finite jets.  The generic limit result accepts compatibility as an
explicit hypothesis; below we prove that the roots compiled from one fixed
formal simple-root polynomial satisfy it.  An arbitrary family of unrelated
finite roots is not assumed compatible, and no analytic convergence follows.
-/

def Compatible (u : ∀ A : ℕ, Jet A) : Prop :=
  ∀ (A B : ℕ) (hBA : B ≤ A), restrict hBA (u A) = u B

/-- Coefficientwise assembly of compatible finite jets. -/
def limitSeries (u : ∀ A : ℕ, Jet A) : PowerSeries ℚ :=
  PowerSeries.mk (fun n => u (n + 1) ⟨n, by omega⟩)

theorem drop_limitSeries (u : ∀ A : ℕ, Jet A)
    (hu : Compatible u) (A : ℕ) :
    drop A (limitSeries u) = u A := by
  funext k
  have h := congrFun (hu A (k.val + 1) (by omega))
    (⟨k.val, by omega⟩ : Fin (k.val + 1))
  simpa [drop, limitSeries, restrict] using h.symm

/-- Separation: equality at every finite quotient implies equality of
formal series. -/
theorem series_ext_of_drop (p q : PowerSeries ℚ)
    (h : ∀ A : ℕ, drop A p = drop A q) : p = q := by
  apply PowerSeries.ext
  intro n
  have hn := congrFun (h (n + 1)) (⟨n, by omega⟩ : Fin (n + 1))
  simpa [drop] using hn

theorem limitSeries_unique (u : ∀ A : ℕ, Jet A)
    (hu : Compatible u) (p : PowerSeries ℚ)
    (hp : ∀ A : ℕ, drop A p = u A) : p = limitSeries u := by
  apply series_ext_of_drop
  intro A
  rw [hp, drop_limitSeries u hu]

/-- Horner evaluation of a finite outer polynomial with formal-power-series
coefficients. This is only a formal algebraic evaluation. -/
noncomputable def formalEval : List (PowerSeries ℚ) → PowerSeries ℚ → PowerSeries ℚ
  | [], _ => 0
  | c :: cs, x => c + x * formalEval cs x

theorem drop_formalEval (cs : List (PowerSeries ℚ))
    (p : PowerSeries ℚ) (A : ℕ) :
    drop A (formalEval cs p) = eval (cs.map (drop A)) (drop A p) := by
  induction cs with
  | nil =>
      funext k
      simp [formalEval, eval, const, drop]
  | cons c cs ih =>
      simp [formalEval, eval, drop_add, drop_mul, ih]

theorem restrict_drop {A B : ℕ} (hBA : B ≤ A) (p : PowerSeries ℚ) :
    restrict hBA (drop A p) = drop B p := by
  funext k
  rfl

theorem drop_lift_restrict {A B : ℕ} (hBA : B ≤ A) (x : Jet A) :
    drop B (lift x) = restrict hBA x := by
  funext k
  have hkA : k.val < A := lt_of_lt_of_le k.isLt hBA
  simp [drop, coeff_lift, coeff, hkA, restrict]

/-- Projection of the finite polynomial evaluator is natural in its target
quotient. The coefficients come from one fixed formal polynomial. -/
theorem restrict_eval_formal {A B : ℕ} (hBA : B ≤ A)
    (cs : List (PowerSeries ℚ)) (x : Jet A) :
    restrict hBA (eval (cs.map (drop A)) x) =
      eval (cs.map (drop B)) (restrict hBA x) := by
  calc
    restrict hBA (eval (cs.map (drop A)) x) =
        restrict hBA (drop A (formalEval cs (lift x))) := by
          rw [drop_formalEval, drop_lift]
    _ = drop B (formalEval cs (lift x)) := restrict_drop hBA _
    _ = eval (cs.map (drop B)) (drop B (lift x)) :=
          drop_formalEval cs (lift x) B
    _ = eval (cs.map (drop B)) (restrict hBA x) := by
          rw [drop_lift_restrict hBA x]

theorem restrict_const {A B : ℕ} (hBA : B ≤ A) (c : ℚ) :
    restrict hBA (const A c) = const B c := by
  funext k
  rfl

/-- A branch remains the same branch after quotient projection. -/
def restrictBranch {A B : ℕ} {a : ℚ} (hBA : B ≤ A)
    (x : BranchJet A a) : BranchJet B a :=
  ⟨restrict hBA x.1, by
    intro k hk
    exact x.2 ⟨k.val, lt_of_lt_of_le k.isLt hBA⟩ hk⟩

/-- Degree-zero value of a fixed formal polynomial. -/
noncomputable def formalConstantEval : List (PowerSeries ℚ) → ℚ → ℚ
  | [], _ => 0
  | c :: cs, a => PowerSeries.coeff 0 c + a * formalConstantEval cs a

/-- Degree-zero outer-variable derivative of a fixed formal polynomial. -/
noncomputable def formalConstantDeriv : List (PowerSeries ℚ) → ℚ → ℚ
  | [], _ => 0
  | _c :: cs, a => formalConstantEval cs a + a * formalConstantDeriv cs a

theorem coeff_drop_zero {A : ℕ} (hA : 0 < A) (p : PowerSeries ℚ) :
    coeff (drop A p) 0 = PowerSeries.coeff 0 p := by
  simp [coeff, drop, hA]

theorem constantEval_truncate {A : ℕ} (hA : 0 < A)
    (cs : List (PowerSeries ℚ)) (a : ℚ) :
    constantEval (cs.map (drop A)) a = formalConstantEval cs a := by
  induction cs with
  | nil => simp [constantEval, formalConstantEval]
  | cons c cs ih =>
      simp [constantEval, formalConstantEval, coeff_drop_zero hA, ih]

theorem constantDeriv_truncate {A : ℕ} (hA : 0 < A)
    (cs : List (PowerSeries ℚ)) (a : ℚ) :
    constantDeriv (cs.map (drop A)) a = formalConstantDeriv cs a := by
  induction cs with
  | nil => simp [constantDeriv, formalConstantDeriv]
  | cons c cs ih =>
      simp [constantDeriv, formalConstantDeriv,
        constantEval_truncate hA, ih]

/-- The canonical constant seed in a selected branch. -/
def branchConst (A : ℕ) (a : ℚ) : BranchJet A a :=
  ⟨const A a, by
    intro k hk
    simp [const, hk]⟩

/-- The actual `A-1`-step finite root compiled from one fixed formal
polynomial. The return itself is the executable finite Horner/convolution
map; only truncating the formal source coefficients is noncomputable here. -/
noncomputable def finiteRootAt (cs : List (PowerSeries ℚ)) (a d : ℚ)
    (hroot : formalConstantEval cs a = 0)
    (A : ℕ) (hA : 0 < A) : BranchJet A a :=
  let hrootA : constantEval (cs.map (drop A)) a = 0 := by
    rw [constantEval_truncate hA]
    exact hroot
  branchIterate (branchReturn (cs.map (drop A)) a d hrootA)
    (A - 1) (branchConst A a)

theorem finiteRootAt_root (cs : List (PowerSeries ℚ)) (a d : ℚ)
    (hroot : formalConstantEval cs a = 0) (hd : d ≠ 0)
    (hderiv : formalConstantDeriv cs a = d)
    (A : ℕ) (hA : 0 < A) :
    eval (cs.map (drop A)) (finiteRootAt cs a d hroot A hA).1 =
      const A 0 := by
  unfold finiteRootAt
  exact finite_root (cs.map (drop A)) a d hA
    (by simpa [constantEval_truncate hA] using hroot) hd
    (by simpa [constantDeriv_truncate hA] using hderiv)
    (branchConst A a)

/-- Independently compiled finite roots of one formal simple-root problem
commute with every positive-target projection. The proof uses evaluation
naturality and uniqueness within the selected branch. -/
theorem finiteRootAt_restrict {A B : ℕ} (hBA : B ≤ A)
    (hA : 0 < A) (hB : 0 < B)
    (cs : List (PowerSeries ℚ)) (a d : ℚ)
    (hroot : formalConstantEval cs a = 0) (hd : d ≠ 0)
    (hderiv : formalConstantDeriv cs a = d) :
    restrict hBA (finiteRootAt cs a d hroot A hA).1 =
      (finiteRootAt cs a d hroot B hB).1 := by
  let x := restrictBranch hBA (finiteRootAt cs a d hroot A hA)
  let y := finiteRootAt cs a d hroot B hB
  have hrootB : constantEval (cs.map (drop B)) a = 0 := by
    simpa [constantEval_truncate hB] using hroot
  have hderivB : constantDeriv (cs.map (drop B)) a = d := by
    simpa [constantDeriv_truncate hB] using hderiv
  have hx : eval (cs.map (drop B)) x.1 = const B 0 := by
    change eval (cs.map (drop B))
      (restrict hBA (finiteRootAt cs a d hroot A hA).1) = const B 0
    rw [← restrict_eval_formal hBA cs]
    rw [finiteRootAt_root cs a d hroot hd hderiv A hA,
      restrict_const]
  have hy : eval (cs.map (drop B)) y.1 = const B 0 :=
    finiteRootAt_root cs a d hroot hd hderiv B hB
  have hxy := root_unique_on_branch (cs.map (drop B)) a d
    hrootB hd hderivB x y hx hy
  exact congrArg Subtype.val hxy

/-- The finite algorithm's outputs at all targets, with the unique empty
jet at target zero. -/
noncomputable def finiteRootFamily (cs : List (PowerSeries ℚ)) (a d : ℚ)
    (hroot : formalConstantEval cs a = 0) (A : ℕ) : Jet A :=
  if hA : 0 < A then (finiteRootAt cs a d hroot A hA).1 else const A 0

theorem finiteRootFamily_compatible (cs : List (PowerSeries ℚ)) (a d : ℚ)
    (hroot : formalConstantEval cs a = 0) (hd : d ≠ 0)
    (hderiv : formalConstantDeriv cs a = d) :
    Compatible (finiteRootFamily cs a d hroot) := by
  intro A B hBA
  by_cases hB : 0 < B
  · have hA : 0 < A := by omega
    simpa [finiteRootFamily, hA, hB] using
      finiteRootAt_restrict hBA hA hB cs a d hroot hd hderiv
  · have hB0 : B = 0 := by omega
    subst B
    exact Subsingleton.elim _ _

theorem finiteRootFamily_root (cs : List (PowerSeries ℚ)) (a d : ℚ)
    (hroot : formalConstantEval cs a = 0) (hd : d ≠ 0)
    (hderiv : formalConstantDeriv cs a = d) (A : ℕ) :
    eval (cs.map (drop A)) (finiteRootFamily cs a d hroot A) =
      const A 0 := by
  by_cases hA : 0 < A
  · simpa [finiteRootFamily, hA] using
      finiteRootAt_root cs a d hroot hd hderiv A hA
  · have hA0 : A = 0 := by omega
    subst A
    exact Subsingleton.elim _ _

/-- Compatible exact roots at every finite target determine a unique formal
root in `ℚ⟦t⟧`. Compatibility and all finite root equations are explicit
hypotheses; this theorem supplies no analytic or native-realization claim. -/
theorem compatible_roots_limit (cs : List (PowerSeries ℚ))
    (u : ∀ A : ℕ, Jet A) (hu : Compatible u)
    (hroot : ∀ A : ℕ,
      eval (cs.map (drop A)) (u A) = const A 0) :
    formalEval cs (limitSeries u) = 0 := by
  apply series_ext_of_drop
  intro A
  rw [drop_formalEval, drop_limitSeries u hu, hroot]
  funext k
  simp [drop, const]

/-- The formal simple root compiled from the compatible finite outputs.
`PowerSeries ℚ` supplies coefficientwise completeness and separation; the
proof is formal/algebraic, with no analytic convergence assertion. -/
noncomputable def formalSimpleRoot (cs : List (PowerSeries ℚ)) (a d : ℚ)
    (hroot : formalConstantEval cs a = 0) : PowerSeries ℚ :=
  limitSeries (finiteRootFamily cs a d hroot)

theorem formalSimpleRoot_isRoot (cs : List (PowerSeries ℚ)) (a d : ℚ)
    (hroot : formalConstantEval cs a = 0) (hd : d ≠ 0)
    (hderiv : formalConstantDeriv cs a = d) :
    formalEval cs (formalSimpleRoot cs a d hroot) = 0 := by
  exact compatible_roots_limit cs (finiteRootFamily cs a d hroot)
    (finiteRootFamily_compatible cs a d hroot hd hderiv)
    (finiteRootFamily_root cs a d hroot hd hderiv)

theorem formalSimpleRoot_constant (cs : List (PowerSeries ℚ)) (a d : ℚ)
    (hroot : formalConstantEval cs a = 0) (hd : d ≠ 0)
    (hderiv : formalConstantDeriv cs a = d) :
    PowerSeries.coeff 0 (formalSimpleRoot cs a d hroot) = a := by
  let u := finiteRootFamily cs a d hroot
  have hu := finiteRootFamily_compatible cs a d hroot hd hderiv
  have hjet := congrFun (drop_limitSeries u hu 1) (⟨0, by decide⟩ : Fin 1)
  have hbranch := (finiteRootAt cs a d hroot 1 (by decide)).2
    (⟨0, by decide⟩ : Fin 1) rfl
  have hu0 : u 1 ⟨0, by decide⟩ = a := by
    simpa [u, finiteRootFamily] using hbranch
  change PowerSeries.coeff 0 (limitSeries u) = a
  calc
    PowerSeries.coeff 0 (limitSeries u) =
        (drop 1 (limitSeries u)) ⟨0, by decide⟩ := rfl
    _ = u 1 ⟨0, by decide⟩ := hjet
    _ = a := hu0

/-- Uniqueness is formal and branch-local: any formal root with constant
coefficient `a` equals the compatible finite lift. Other constant-root
branches are not identified. -/
theorem formalSimpleRoot_unique (cs : List (PowerSeries ℚ)) (a d : ℚ)
    (hroot : formalConstantEval cs a = 0) (hd : d ≠ 0)
    (hderiv : formalConstantDeriv cs a = d)
    (p : PowerSeries ℚ) (hp : formalEval cs p = 0)
    (hpa : PowerSeries.coeff 0 p = a) :
    p = formalSimpleRoot cs a d hroot := by
  let u := finiteRootFamily cs a d hroot
  have hu := finiteRootFamily_compatible cs a d hroot hd hderiv
  have hpA : ∀ A : ℕ, drop A p = u A := by
    intro A
    by_cases hA : 0 < A
    · let x : BranchJet A a :=
        ⟨drop A p, by
          intro k hk
          change PowerSeries.coeff k.val p = a
          rw [hk, hpa]⟩
      let y := finiteRootAt cs a d hroot A hA
      have hrootA : constantEval (cs.map (drop A)) a = 0 := by
        simpa [constantEval_truncate hA] using hroot
      have hderivA : constantDeriv (cs.map (drop A)) a = d := by
        simpa [constantDeriv_truncate hA] using hderiv
      have hx : eval (cs.map (drop A)) x.1 = const A 0 := by
        have h := congrArg (drop A) hp
        rw [drop_formalEval] at h
        have hz : drop A (0 : PowerSeries ℚ) = const A 0 := by
          funext k
          simp [drop, const]
        exact h.trans hz
      have hy : eval (cs.map (drop A)) y.1 = const A 0 :=
        finiteRootAt_root cs a d hroot hd hderiv A hA
      have hxy := root_unique_on_branch (cs.map (drop A)) a d
        hrootA hd hderivA x y hx hy
      simpa [u, finiteRootFamily, hA, x, y] using congrArg Subtype.val hxy
    · have hA0 : A = 0 := by omega
      subst A
      exact Subsingleton.elim _ _
  exact limitSeries_unique u hu p hpA

end EnvLean.FilteredSPC253

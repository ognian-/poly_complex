import EnvLean.AlternativeBinaryBases

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 129: bounded group/rank factorization probes

This module formalizes the exact finite probes used by Work 129.  The linear
algebra is over `F₃`.  The `Γ` section is a bounded coordinate implementation
in degrees zero through four, not a second general Dold--Kan development.
Likewise, the crossed-module section proves reusable group-level formulas;
the finite exhaustive `S₃` census remains an executable control.

The direct skip below is semantic.  It is deliberately not identified with a
composite of consecutive chain differentials.  Representation, rewrite,
chain-linearization, and geometric ranks remain different constructors, and
the file supplies neither geometric carrier cells nor a `Phi` witness.
-/

namespace EnvLean.DimensionalEquational.GroupRankFactorization

open AlternativeBinaryBases

noncomputable section

/-! ## The contractible three-term `F₃` chain -/

/-- The coefficient field used by every displayed finite matrix in this file. -/
abbrev F3 := ZMod 3

/-- Coordinate vectors; the ordered bases are stated beside the maps below. -/
abbrev F3Vector (dimension : ℕ) := Fin dimension → F3

theorem f3_neg_eq_two_mul (value : F3) : -value = 2 * value := by
  have characteristic : (3 : F3) * value = 0 := by
    rw [show (3 : F3) = 0 from CharP.cast_eq_zero F3 3, zero_mul]
  calc
    -value = -value + (3 : F3) * value := by rw [characteristic, add_zero]
    _ = 2 * value := by ring

/-- `d₂(c)=p₊+p₋` in the ordered basis `(p₊,p₋)`. -/
def pilotD2 (value : F3Vector 1) : F3Vector 2 :=
  ![value 0, value 0]

/-- `d₁(p₊)=-z=2z` and `d₁(p₋)=z` in `F₃`. -/
def pilotD1 (value : F3Vector 2) : F3Vector 1 :=
  ![-value 0 + value 1]

theorem pilotD1_is_two_one_matrix (value : F3Vector 2) :
    pilotD1 value = ![2 * value 0 + value 1] := by
  funext index
  fin_cases index
  simp [pilotD1, f3_neg_eq_two_mul]

/-- The degree-zero part of the explicit contraction: `h₀(z)=p₋`. -/
def pilotH0 (value : F3Vector 1) : F3Vector 2 :=
  ![0, value 0]

/-- The degree-one part of the explicit contraction:
`h₁(p₊)=c`, `h₁(p₋)=0`. -/
def pilotH1 (value : F3Vector 2) : F3Vector 1 :=
  ![value 0]

theorem pilot_boundary_square_zero (value : F3Vector 1) :
    pilotD1 (pilotD2 value) = 0 := by
  funext index
  fin_cases index
  simp [pilotD1, pilotD2]

theorem pilot_contraction_degree_zero (value : F3Vector 1) :
    pilotD1 (pilotH0 value) = value := by
  funext index
  fin_cases index
  simp [pilotD1, pilotH0]

theorem pilot_contraction_degree_one (value : F3Vector 2) :
    (fun index => pilotD2 (pilotH1 value) index +
      pilotH0 (pilotD1 value) index) = value := by
  funext index
  fin_cases index
  · simp [pilotD2, pilotD1, pilotH0, pilotH1]
  · simp [pilotD2, pilotD1, pilotH0, pilotH1]

theorem pilot_contraction_degree_two (value : F3Vector 1) :
    pilotH1 (pilotD2 value) = value := by
  funext index
  fin_cases index
  simp [pilotD2, pilotH1]

/-! ## A finite coordinate `Γ` pilot in degrees zero through four -/

/-- Local basis labels for `C₀`, `C₁`, and `C₂`. -/
inductive GammaLocalBasis where
  | z
  | pPlus
  | pMinus
  | c
deriving DecidableEq, Repr

/-- A `Γ(C)ₙ` coordinate: the cut list encodes an order-preserving
surjection `[n] ↠ [k]`, and the label is a basis vector of `Cₖ`. -/
structure GammaBasisVector where
  cuts : List ℕ
  localBasis : GammaLocalBasis
deriving DecidableEq, Repr

/-- The exact ordered basis used by the executable: one `C₀` coordinate,
two `C₁` coordinates per single cut, and one `C₂` coordinate per cut pair. -/
def gammaBasis (degree : ℕ) : List GammaBasisVector :=
  [⟨[], .z⟩] ++
    (List.range degree).flatMap (fun cut =>
      [⟨[cut], .pPlus⟩, ⟨[cut], .pMinus⟩]) ++
    (List.range degree).flatMap (fun left =>
      ((List.range degree).filter (fun right => left < right)).map
        (fun right => ⟨[left, right], .c⟩))

def gammaDimension (degree : ℕ) : ℕ := (gammaBasis degree).length

/-- The five bounded simplicial degrees are a plain grading.  They are not
five representation ranks and not geometric carrier dimensions. -/
structure SimplicialDegree where
  degree : Fin 5
deriving DecidableEq, Repr

theorem gamma_dimensions_zero_to_four :
    (List.range 5).map gammaDimension = [1, 3, 6, 10, 15] := by
  decide

theorem gamma_cardinalities_zero_to_four :
    (List.range 5).map (fun degree => 3 ^ gammaDimension degree) =
      [3, 27, 729, 59049, 14348907] := by
  decide

/- The following natural-number matrices have entries canonically reduced
modulo three.  Keeping this tiny executable layer independent of Mathlib's
categorical Dold--Kan implementation makes the bounded census transparent. -/

abbrev F3MatrixData := List (List ℕ)

def matrixEntry (matrix : F3MatrixData) (row column : ℕ) : ℕ :=
  (matrix.getD row []).getD column 0

def matrixMultiply (left right : F3MatrixData)
    (middle columns : ℕ) : F3MatrixData :=
  (List.range left.length).map (fun row =>
    (List.range columns).map (fun column =>
      ((List.range middle).map (fun index =>
        matrixEntry left row index * matrixEntry right index column)).sum % 3))

def zeroMatrix (rows columns : ℕ) : F3MatrixData :=
  (List.range rows).map (fun _ => (List.range columns).map (fun _ => 0))

def identityMatrix (dimension : ℕ) : F3MatrixData :=
  (List.range dimension).map (fun row =>
    (List.range dimension).map (fun column => if row = column then 1 else 0))

def cutValue (cuts : List ℕ) (vertex : ℕ) : ℕ :=
  (cuts.filter (fun cut => cut < vertex)).length

def transitionCuts (composite : List ℕ) : List ℕ :=
  (List.range (composite.length - 1)).filter (fun index =>
    composite.getD index 0 != composite.getD (index + 1) 0)

def shiftedRange (length : ℕ) : List ℕ :=
  (List.range length).map (fun value => value + 1)

/-- One coefficient of the exact bounded `Γ` operator.  The second branch is
the original chain differential; all other non-surjective composites vanish. -/
def gammaCoefficient (source target : GammaBasisVector)
    (simplexOperator : List ℕ) : ℕ :=
  let composite := simplexOperator.map (cutValue source.cuts)
  let image := composite.eraseDups
  let targetCuts := transitionCuts composite
  let rank := source.cuts.length
  if image = List.range (rank + 1) then
    if target = ⟨targetCuts, source.localBasis⟩ then 1 else 0
  else if image = shiftedRange rank then
    match source.localBasis with
    | .z => 0
    | .pPlus => if target = ⟨targetCuts, .z⟩ then 2 else 0
    | .pMinus => if target = ⟨targetCuts, .z⟩ then 1 else 0
    | .c =>
        if target = ⟨targetCuts, .pPlus⟩ ∨
            target = ⟨targetCuts, .pMinus⟩ then 1 else 0
  else 0

def gammaMatrix (sourceDegree targetDegree : ℕ)
    (simplexOperator : List ℕ) : F3MatrixData :=
  (gammaBasis targetDegree).map (fun target =>
    (gammaBasis sourceDegree).map (fun source =>
      gammaCoefficient source target simplexOperator))

def faceMatrix (degree index : ℕ) : F3MatrixData :=
  gammaMatrix degree (degree - 1) ((List.range (degree + 1)).eraseIdx index)

def degeneracyMatrix (degree index : ℕ) : F3MatrixData :=
  gammaMatrix degree (degree + 1)
    ((List.range (degree + 2)).map (fun vertex =>
      if vertex ≤ index then vertex else vertex - 1))

def faceIdentityChecks : List Bool :=
  [2, 3, 4].flatMap (fun degree =>
    (List.range (degree + 1)).flatMap (fun left =>
      ((List.range (degree + 1)).filter (fun right => left < right)).map
        (fun right =>
          matrixMultiply (faceMatrix (degree - 1) left)
              (faceMatrix degree right) (gammaDimension (degree - 1))
              (gammaDimension degree) ==
            matrixMultiply (faceMatrix (degree - 1) (right - 1))
              (faceMatrix degree left) (gammaDimension (degree - 1))
              (gammaDimension degree))))

def degeneracyIdentityChecks : List Bool :=
  (List.range 4).flatMap (fun degree =>
    (List.range (degree + 1)).flatMap (fun left =>
      ((List.range (degree + 1)).filter (fun right => left ≤ right)).map
        (fun right =>
          matrixMultiply (degeneracyMatrix (degree + 1) (right + 1))
              (degeneracyMatrix degree left) (gammaDimension (degree + 1))
              (gammaDimension degree) ==
            matrixMultiply (degeneracyMatrix (degree + 1) left)
              (degeneracyMatrix degree right) (gammaDimension (degree + 1))
              (gammaDimension degree))))

def mixedIdentityChecks : List Bool :=
  (List.range 4).flatMap (fun degree =>
    (List.range (degree + 2)).flatMap (fun faceIndex =>
      (List.range (degree + 1)).map (fun degeneracyIndex =>
        let left := matrixMultiply (faceMatrix (degree + 1) faceIndex)
          (degeneracyMatrix degree degeneracyIndex)
          (gammaDimension (degree + 1)) (gammaDimension degree)
        let right :=
          if faceIndex < degeneracyIndex then
            matrixMultiply (degeneracyMatrix (degree - 1) (degeneracyIndex - 1))
              (faceMatrix degree faceIndex) (gammaDimension (degree - 1))
              (gammaDimension degree)
          else if faceIndex = degeneracyIndex ∨
              faceIndex = degeneracyIndex + 1 then
            identityMatrix (gammaDimension degree)
          else
            matrixMultiply (degeneracyMatrix (degree - 1) degeneracyIndex)
              (faceMatrix degree (faceIndex - 1)) (gammaDimension (degree - 1))
              (gammaDimension degree)
        left == right)))

set_option maxRecDepth 100000 in
theorem gamma_face_identity_count : faceIdentityChecks.length = 19 := by
  decide

set_option maxRecDepth 100000 in
theorem gamma_degeneracy_identity_count : degeneracyIdentityChecks.length = 20 := by
  decide

set_option maxRecDepth 100000 in
theorem gamma_mixed_identity_count : mixedIdentityChecks.length = 40 := by
  decide

set_option maxRecDepth 100000 in
theorem gamma_all_face_identities : faceIdentityChecks.all id = true := by
  decide

set_option maxRecDepth 100000 in
theorem gamma_all_degeneracy_identities :
    degeneracyIdentityChecks.all id = true := by
  decide

set_option maxRecDepth 100000 in
theorem gamma_all_mixed_identities : mixedIdentityChecks.all id = true := by
  decide

/-- The executable's exact identity census: `19 + 20 + 40 = 79`. -/
theorem gamma_total_identity_count :
    faceIdentityChecks.length + degeneracyIdentityChecks.length +
      mixedIdentityChecks.length = 79 := by
  rw [gamma_face_identity_count, gamma_degeneracy_identity_count,
    gamma_mixed_identity_count]

def gammaNormalizedBasis (degree : ℕ) : List GammaBasisVector :=
  if degree = 0 then gammaBasis 0
  else (gammaBasis degree).filter (fun vector => vector.cuts = List.range degree)

def gammaRestrictedFace (degree faceIndex : ℕ) : F3MatrixData :=
  (gammaBasis (degree - 1)).map (fun target =>
    (gammaNormalizedBasis degree).map (fun source =>
      gammaCoefficient source target
        ((List.range (degree + 1)).eraseIdx faceIndex)))

def gammaNormalizedDifferential (degree : ℕ) : F3MatrixData :=
  (gammaNormalizedBasis (degree - 1)).map (fun target =>
    (gammaNormalizedBasis degree).map (fun source =>
      gammaCoefficient source target
        ((List.range (degree + 1)).eraseIdx 0)))

theorem gamma_normalized_dimensions_zero_to_four :
    (List.range 5).map (fun degree => (gammaNormalizedBasis degree).length) =
      [1, 2, 1, 0, 0] := by
  decide

set_option maxRecDepth 100000 in
theorem gamma_normalized_positive_faces_vanish :
    ([1, 2, 3, 4].flatMap (fun degree =>
      ((List.range degree).map (fun index => index + 1)).map (fun faceIndex =>
        gammaRestrictedFace degree faceIndex ==
          zeroMatrix (gammaDimension (degree - 1))
            (gammaNormalizedBasis degree).length))).all id = true := by
  decide

/-- The restricted `d₀` matrices recover exactly `d₁`, `d₂`, and then zero. -/
theorem gamma_normalized_differentials_are_original :
    [1, 2, 3, 4].map gammaNormalizedDifferential =
      [[[2, 1]], [[1], [1]], [[]], []] := by
  decide

/-! ## Chain involution and its bounded `Γ` naturality -/

def pilotTau2 (value : F3Vector 1) : F3Vector 1 := value

def pilotTau1 (value : F3Vector 2) : F3Vector 2 :=
  ![value 1, value 0]

def pilotTau0 (value : F3Vector 1) : F3Vector 1 :=
  ![-value 0]

theorem pilot_tau2_involutive (value : F3Vector 1) :
    pilotTau2 (pilotTau2 value) = value := rfl

theorem pilot_tau1_involutive (value : F3Vector 2) :
    pilotTau1 (pilotTau1 value) = value := by
  funext index
  fin_cases index <;> rfl

theorem pilot_tau0_involutive (value : F3Vector 1) :
    pilotTau0 (pilotTau0 value) = value := by
  funext index
  fin_cases index
  simp [pilotTau0]

theorem pilot_tau_natural_d2 (value : F3Vector 1) :
    pilotTau1 (pilotD2 value) = pilotD2 (pilotTau2 value) := by
  funext index
  fin_cases index <;> rfl

theorem pilot_tau_natural_d1 (value : F3Vector 2) :
    pilotTau0 (pilotD1 value) = pilotD1 (pilotTau1 value) := by
  funext index
  fin_cases index
  simp [pilotTau0, pilotTau1, pilotD1]

def gammaTauCoefficient (source target : GammaBasisVector) : ℕ :=
  match source.localBasis with
  | .z => if target = ⟨source.cuts, .z⟩ then 2 else 0
  | .pPlus => if target = ⟨source.cuts, .pMinus⟩ then 1 else 0
  | .pMinus => if target = ⟨source.cuts, .pPlus⟩ then 1 else 0
  | .c => if target = ⟨source.cuts, .c⟩ then 1 else 0

def gammaTauMatrix (degree : ℕ) : F3MatrixData :=
  (gammaBasis degree).map (fun target =>
    (gammaBasis degree).map (fun source => gammaTauCoefficient source target))

def gammaTauSquareChecks : List Bool :=
  (List.range 5).map (fun degree =>
    matrixMultiply (gammaTauMatrix degree) (gammaTauMatrix degree)
      (gammaDimension degree) (gammaDimension degree) ==
        identityMatrix (gammaDimension degree))

def gammaTauFaceNaturalityChecks : List Bool :=
  [1, 2, 3, 4].flatMap (fun degree =>
    (List.range (degree + 1)).map (fun index =>
      matrixMultiply (gammaTauMatrix (degree - 1)) (faceMatrix degree index)
          (gammaDimension (degree - 1)) (gammaDimension degree) ==
        matrixMultiply (faceMatrix degree index) (gammaTauMatrix degree)
          (gammaDimension degree) (gammaDimension degree)))

def gammaTauDegeneracyNaturalityChecks : List Bool :=
  (List.range 4).flatMap (fun degree =>
    (List.range (degree + 1)).map (fun index =>
      matrixMultiply (gammaTauMatrix (degree + 1))
          (degeneracyMatrix degree index) (gammaDimension (degree + 1))
          (gammaDimension degree) ==
        matrixMultiply (degeneracyMatrix degree index) (gammaTauMatrix degree)
          (gammaDimension degree) (gammaDimension degree)))

set_option maxRecDepth 100000 in
theorem gamma_tau_all_squares : gammaTauSquareChecks.all id = true := by
  decide

set_option maxRecDepth 100000 in
theorem gamma_tau_all_face_naturality :
    gammaTauFaceNaturalityChecks.length = 14 ∧
      gammaTauFaceNaturalityChecks.all id = true := by
  decide

set_option maxRecDepth 100000 in
theorem gamma_tau_all_degeneracy_naturality :
    gammaTauDegeneracyNaturalityChecks.length = 10 ∧
      gammaTauDegeneracyNaturalityChecks.all id = true := by
  decide

/-! ## Identity crossed modules and their internal groupoids -/

/-- In every group, the constant-free right-division operation
`Q(x,y)=x*y⁻¹` satisfies E40 because all diagonal values are the unit.  The
finite executable controls separately show that the other seven selected ETP
laws fail already on `C₃`; the charged unit needed to recover multiplication
is not part of this one-operation signature. -/
theorem groupDivision_E40 {G : Type*} [Group G] (x y : G) :
    groupDivision x x = groupDivision y y := by
  simp [groupDivision]

section IdentityCrossedModule

variable {G : Type*} [Group G]

/-- The conjugation action used with the identity boundary `G → G`. -/
def conjugate (acting acted : G) : G :=
  acting * acted * acting⁻¹

theorem conjugate_mul (acting left right : G) :
    conjugate acting (left * right) =
      conjugate acting left * conjugate acting right := by
  simp only [conjugate]
  group

theorem conjugate_action (left right acted : G) :
    conjugate (left * right) acted =
      conjugate left (conjugate right acted) := by
  simp only [conjugate]
  group

/-- For the identity boundary, boundary equivariance is literal
conjugation. -/
theorem identity_boundary_equivariance (acting acted : G) :
    conjugate acting acted = acting * acted * acting⁻¹ := rfl

/-- For the identity boundary, the Peiffer law is also literal
conjugation. -/
theorem identity_boundary_peiffer (left right : G) :
    conjugate left right = left * right * left⁻¹ := rfl

/-- The four reusable group-level laws behind the identity crossed module. -/
theorem identity_crossed_module_laws (acting left right : G) :
    conjugate acting (left * right) =
        conjugate acting left * conjugate acting right ∧
      conjugate (acting * left) right =
        conjugate acting (conjugate left right) ∧
      conjugate acting left = acting * left * acting⁻¹ ∧
      conjugate left right = left * right * left⁻¹ :=
  ⟨conjugate_mul acting left right, conjugate_action acting left right,
    rfl, rfl⟩

/-- A trivial action satisfies the identity-boundary Peiffer equation on a
pair exactly when that pair commutes. -/
theorem trivial_action_peiffer_iff_commute (left right : G) :
    right = conjugate left right ↔ left * right = right * left := by
  constructor
  · intro peiffer
    have multiplied := congrArg (fun value => value * left) peiffer
    simp [conjugate, mul_assoc] at multiplied
    exact multiplied.symm
  · intro commutes
    rw [conjugate]
    calc
      right = right * left * left⁻¹ := by simp
      _ = left * right * left⁻¹ := by rw [commutes]

theorem trivial_action_peiffer_fails_of_noncommuting (left right : G)
    (noncommuting : left * right ≠ right * left) :
    right ≠ conjugate left right := by
  intro peiffer
  exact noncommuting ((trivial_action_peiffer_iff_commute left right).mp peiffer)

/-- Arrows of the semidirect-product internal groupoid, written `(h,g)` and
read as the unique arrow `g → h*g`. -/
abbrev InternalArrow := G × G

def arrowMultiply (left right : InternalArrow (G := G)) :
    InternalArrow (G := G) :=
  (left.1 * conjugate left.2 right.1, left.2 * right.2)

def arrowUnit : InternalArrow (G := G) := (1, 1)

def arrowInverse (arrow : InternalArrow (G := G)) :
    InternalArrow (G := G) :=
  (conjugate arrow.2⁻¹ arrow.1⁻¹, arrow.2⁻¹)

theorem arrow_multiply_associative
    (first second third : InternalArrow (G := G)) :
    arrowMultiply (arrowMultiply first second) third =
      arrowMultiply first (arrowMultiply second third) := by
  apply Prod.ext
  · simp only [arrowMultiply, conjugate]
    group
  · simp only [arrowMultiply]
    group

theorem arrow_unit_left (arrow : InternalArrow (G := G)) :
    arrowMultiply arrowUnit arrow = arrow := by
  apply Prod.ext <;> simp [arrowMultiply, arrowUnit, conjugate]

theorem arrow_unit_right (arrow : InternalArrow (G := G)) :
    arrowMultiply arrow arrowUnit = arrow := by
  apply Prod.ext <;> simp [arrowMultiply, arrowUnit, conjugate]

theorem arrow_inverse_left (arrow : InternalArrow (G := G)) :
    arrowMultiply (arrowInverse arrow) arrow = arrowUnit := by
  apply Prod.ext
  · simp only [arrowMultiply, arrowInverse, arrowUnit, conjugate]
    group
  · simp [arrowMultiply, arrowInverse, arrowUnit]

theorem arrow_inverse_right (arrow : InternalArrow (G := G)) :
    arrowMultiply arrow (arrowInverse arrow) = arrowUnit := by
  apply Prod.ext
  · simp only [arrowMultiply, arrowInverse, arrowUnit, conjugate]
    group
  · simp [arrowMultiply, arrowInverse, arrowUnit]

def arrowSource (arrow : InternalArrow (G := G)) : G := arrow.2

def arrowTarget (arrow : InternalArrow (G := G)) : G := arrow.1 * arrow.2

theorem arrow_source_homomorphism (left right : InternalArrow (G := G)) :
    arrowSource (arrowMultiply left right) =
      arrowSource left * arrowSource right := rfl

theorem arrow_target_homomorphism (left right : InternalArrow (G := G)) :
    arrowTarget (arrowMultiply left right) =
      arrowTarget left * arrowTarget right := by
  simp only [arrowTarget, arrowMultiply, conjugate]
  group

/-- Vertical composition.  Its intended typing condition is
`source(after)=target(before)`; the algebraic formula itself is total. -/
def verticalCompose (after before : InternalArrow (G := G)) :
    InternalArrow (G := G) :=
  (after.1 * before.1, before.2)

def identityArrow (object : G) : InternalArrow (G := G) := (1, object)

def verticalInverse (arrow : InternalArrow (G := G)) :
    InternalArrow (G := G) :=
  (arrow.1⁻¹, arrowTarget arrow)

theorem vertical_associative (first second third : InternalArrow (G := G)) :
    verticalCompose third (verticalCompose second first) =
      verticalCompose (verticalCompose third second) first := by
  apply Prod.ext <;> simp [verticalCompose, mul_assoc]

theorem vertical_identity_left (arrow : InternalArrow (G := G)) :
    verticalCompose (identityArrow (arrowTarget arrow)) arrow = arrow := by
  apply Prod.ext <;> simp [verticalCompose, identityArrow]

theorem vertical_identity_right (arrow : InternalArrow (G := G)) :
    verticalCompose arrow (identityArrow (arrowSource arrow)) = arrow := by
  apply Prod.ext <;> simp [verticalCompose, identityArrow, arrowSource]

theorem vertical_inverse_left (arrow : InternalArrow (G := G)) :
    verticalCompose (verticalInverse arrow) arrow =
      identityArrow (arrowSource arrow) := by
  apply Prod.ext <;>
    simp [verticalCompose, verticalInverse, identityArrow, arrowSource]

theorem vertical_inverse_right (arrow : InternalArrow (G := G)) :
    verticalCompose arrow (verticalInverse arrow) =
      identityArrow (arrowTarget arrow) := by
  apply Prod.ext <;>
    simp [verticalCompose, verticalInverse, identityArrow, arrowTarget]

/-- Interchange for two explicitly composable pairs.  This is the reusable
group-level theorem exercised exhaustively on the 36 arrows of the `S₃`
control by the executable gate. -/
theorem internal_groupoid_interchange
    (g g' h h' k k' : G) :
    let first : InternalArrow (G := G) := (h, g)
    let afterFirst : InternalArrow (G := G) := (k, h * g)
    let second : InternalArrow (G := G) := (h', g')
    let afterSecond : InternalArrow (G := G) := (k', h' * g')
    verticalCompose (arrowMultiply afterFirst afterSecond)
        (arrowMultiply first second) =
      arrowMultiply (verticalCompose afterFirst first)
        (verticalCompose afterSecond second) := by
  dsimp only [verticalCompose, arrowMultiply, conjugate]
  apply Prod.ext <;> dsimp
  group

end IdentityCrossedModule

/-! ## The direct skip and its adjacent split repair -/

/-- The depth-two direct semantic skip `J(x)=y`, represented in coordinates
by the identity map between one-dimensional `F₃` spaces. -/
def directSemanticSkip (value : F3Vector 1) : F3Vector 1 := value

/-- Repaired adjacent differential in degree `2 → 1`, with ordered bases
`(X,W)` and `(p₊,p₋)`. -/
def repairD2 (value : F3Vector 2) : F3Vector 2 :=
  ![value 0 + value 1, value 0 + value 1]

/-- Repaired adjacent differential in degree `1 → 0`, with ordered basis
`(Y,Ybar)` in degree zero. -/
def repairD1 (value : F3Vector 2) : F3Vector 2 :=
  ![value 0 - value 1, -value 0 + value 1]

def repairI2 (value : F3Vector 1) : F3Vector 2 :=
  ![value 0, -value 0]

def repairI0 (value : F3Vector 1) : F3Vector 2 :=
  ![value 0, 0]

def repairQ2 (value : F3Vector 2) : F3Vector 1 :=
  ![value 0]

def repairQ0 (value : F3Vector 2) : F3Vector 1 :=
  ![value 0 + value 1]

/-- `h₀(Y)=0`, `h₀(Ybar)=-p₋`. -/
def repairH0 (value : F3Vector 2) : F3Vector 2 :=
  ![0, -value 1]

/-- `h₁(p₊)=-W`, `h₁(p₋)=0`. -/
def repairH1 (value : F3Vector 2) : F3Vector 2 :=
  ![0, -value 0]

/-- A semantic lift, not a chain inclusion: `ell(x)=X`. -/
def semanticLift (value : F3Vector 1) : F3Vector 2 :=
  ![value 0, 0]

/-- A semantic readout, not a differential: `rho(p₊)=y`, `rho(p₋)=0`. -/
def semanticReadout (value : F3Vector 2) : F3Vector 1 :=
  ![value 0]

theorem repair_boundary_square_zero (value : F3Vector 2) :
    repairD1 (repairD2 value) = 0 := by
  funext index
  fin_cases index <;> simp [repairD1, repairD2]

theorem repair_inclusion_is_chain_map_degree_two (value : F3Vector 1) :
    repairD2 (repairI2 value) = 0 := by
  funext index
  fin_cases index <;> simp [repairD2, repairI2]

theorem repair_collapse_is_chain_map_degree_one (value : F3Vector 2) :
    repairQ0 (repairD1 value) = 0 := by
  funext index
  fin_cases index
  simp [repairQ0, repairD1]

theorem repair_qi_degree_two (value : F3Vector 1) :
    repairQ2 (repairI2 value) = value := by
  funext index
  fin_cases index
  rfl

theorem repair_qi_degree_zero (value : F3Vector 1) :
    repairQ0 (repairI0 value) = value := by
  funext index
  fin_cases index
  simp [repairQ0, repairI0]

theorem repair_homotopy_degree_zero (value : F3Vector 2) :
    (fun index => repairI0 (repairQ0 value) index - value index) =
      repairD1 (repairH0 value) := by
  funext index
  fin_cases index <;> simp [repairI0, repairQ0, repairD1, repairH0]

theorem repair_homotopy_degree_one (value : F3Vector 2) :
    (fun index => -value index) =
      (fun index => repairD2 (repairH1 value) index +
        repairH0 (repairD1 value) index) := by
  funext index
  fin_cases index
  · simp [repairD2, repairH1, repairH0, repairD1]
  · simp [repairD2, repairH1, repairH0, repairD1]

theorem repair_homotopy_degree_two (value : F3Vector 2) :
    (fun index => repairI2 (repairQ2 value) index - value index) =
      repairH1 (repairD2 value) := by
  funext index
  fin_cases index
  · simp [repairI2, repairQ2, repairH1, repairD2]
  · simp [repairI2, repairQ2, repairH1, repairD2]
    ring

/-- The semantic triangle is the non-chain factorization
`rho ∘ d₂ ∘ ell = J`. -/
theorem repair_semantic_triangle (value : F3Vector 1) :
    semanticReadout (repairD2 (semanticLift value)) =
      directSemanticSkip value := by
  funext index
  fin_cases index
  simp [semanticReadout, repairD2, semanticLift, directSemanticSkip]

/-- The chosen relative coordinate matrices are assigned the pilot `F₃`
differentials.  In degree zero the `Ybar` coefficient is a coordinate on
`ker(repairQ0)=span(-Y+Ybar)`, not a claim that the raw `Ybar` axis is a
subcomplex.  The base-change theorems below show how these coordinates occur
in the repair; this declaration does not itself construct a quotient. -/
def relativeD2 : F3Vector 1 → F3Vector 2 := pilotD2

def relativeD1 : F3Vector 2 → F3Vector 1 := pilotD1

theorem chosen_relative_coordinate_matrices_are_pilot :
    relativeD2 = pilotD2 ∧ relativeD1 = pilotD1 := ⟨rfl, rfl⟩

/-- The semantic readout row `(1,0)` is not the relative differential row
`(2,1)`, even though both maps have type `F3Vector 2 → F3Vector 1`. -/
theorem semanticReadout_ne_relativeD1 : semanticReadout ≠ relativeD1 := by
  intro equality
  have atWitness := congrFun equality (![0, 1] : F3Vector 2)
  have atCoordinate := congrFun atWitness 0
  norm_num [semanticReadout, relativeD1, pilotD1] at atCoordinate

def relativeSection2 (value : F3Vector 1) : F3Vector 2 :=
  ![0, value 0]

def relativeProject0 (value : F3Vector 2) : F3Vector 1 :=
  ![value 1]

/-- The vector `(-c,c)` is the actual degree-zero kernel representative, and
its `Ybar` coefficient recovers `c`. -/
def relativeKernelSection0 (value : F3Vector 1) : F3Vector 2 :=
  ![-value 0, value 0]

theorem relative_kernel_section0_lands_in_kernel (value : F3Vector 1) :
    repairQ0 (relativeKernelSection0 value) = 0 := by
  funext index
  fin_cases index
  simp [repairQ0, relativeKernelSection0]

theorem relative_kernel_section0_readout (value : F3Vector 1) :
    relativeProject0 (relativeKernelSection0 value) = value := by
  funext index
  fin_cases index
  rfl

theorem relative_d2_base_change (value : F3Vector 1) :
    repairD2 (relativeSection2 value) = relativeD2 value := by
  funext index
  fin_cases index <;> simp [repairD2, relativeSection2, relativeD2, pilotD2]

theorem relative_d1_base_change (value : F3Vector 2) :
    relativeProject0 (repairD1 value) = relativeD1 value := by
  funext index
  fin_cases index
  simp [relativeProject0, repairD1, relativeD1, pilotD1]

/-- The familiar integral row `(-1,1)` becomes `(2,1)` only after the
explicit reduction `ℤ → F₃`. -/
theorem integral_row_reduces_mod_three :
    (((-1 : ℤ) : F3), ((1 : ℤ) : F3)) = ((2 : F3), (1 : F3)) := by
  apply Prod.ext
  · simpa using f3_neg_eq_two_mul (1 : F3)
  · rfl

/-- Universal obstruction: a nonzero skip cannot be a composite of
consecutive differentials, since such a composite is zero. -/
theorem nonzero_skip_not_consecutive_differentials
    {Degree2 Degree1 Degree0 : Type*} [Zero Degree0]
    (d2 : Degree2 → Degree1) (d1 : Degree1 → Degree0)
    (skip : Degree2 → Degree0)
    (squareZero : ∀ value, d1 (d2 value) = 0)
    (witness : Degree2) (nonzero : skip witness ≠ 0) :
    skip ≠ fun value => d1 (d2 value) := by
  intro equal
  apply nonzero
  rw [congrFun equal witness]
  exact squareZero witness

def onePhantomFirst (value : F3Vector 1) : F3Vector 1 := value

def onePhantomSecond (value : F3Vector 1) : F3Vector 1 := value

/-- The one-phantom attempt leaves the nonzero `1 × 1` square `[1]`. -/
theorem one_phantom_attempt_fails :
    onePhantomSecond (onePhantomFirst (![1] : F3Vector 1)) ≠ 0 := by
  intro equal
  have coordinate := congrFun equal 0
  norm_num [onePhantomFirst, onePhantomSecond] at coordinate

/-! ## The EML identity obstruction and exact logarithmic ray charts -/

/-- The Work-127 EML operation on its real/positive-real input. -/
def emlE (additive : ℝ) (positive : PositiveReal) : ℝ :=
  Real.exp additive - Real.log positive.1

def positiveRayOne : PositiveReal := ⟨1, by norm_num⟩

theorem emlE_at_source_identity : emlE 0 positiveRayOne = 1 := by
  simp [emlE, positiveRayOne]

theorem emlE_identity_obstruction : emlE 0 positiveRayOne ≠ 0 := by
  rw [emlE_at_source_identity]
  norm_num

/-- In logarithmic coordinates `(a,t) ↦ (a,exp(t))`, the same operation is
`exp(a)-t`. -/
def emlELogCoordinates (input : ℝ × ℝ) : ℝ :=
  Real.exp input.1 - input.2

theorem emlE_log_coordinate_square (additive logarithmic : ℝ) :
    emlE additive (positiveExp logarithmic) =
      emlELogCoordinates (additive, logarithmic) := by
  simp [emlE, positiveExp, emlELogCoordinates]

/-- The identity calculation is a literal obstruction to an additive-group
homomorphism on the log-coordinate source group. -/
theorem emlE_not_additive_group_homomorphism :
    ¬ ∃ hom : (ℝ × ℝ) →+ ℝ,
      ∀ input, hom input = emlELogCoordinates input := by
  rintro ⟨hom, agrees⟩
  have impossible : (0 : ℝ) = 1 := calc
    0 = hom 0 := hom.map_zero.symm
    _ = emlELogCoordinates (0, 0) := agrees (0, 0)
    _ = 1 := by simp [emlELogCoordinates]
  norm_num at impossible

/-- Work 128 already supplies the exact positive-ray chart and proves it is
a homeomorphism for the ordinary subtype topology. -/
def positiveRayChart : PositiveReal ≃ ℝ := positiveLogEquiv

def positiveRayChartHomeomorph : PositiveReal ≃ₜ ℝ :=
  positiveLogHomeomorph

def positiveRayReciprocal (value : PositiveReal) : PositiveReal :=
  positiveDivision positiveRayOne value

theorem positive_ray_reciprocal_chart (value : PositiveReal) :
    positiveLog (positiveRayReciprocal value) = -positiveLog value := by
  simpa [positiveRayReciprocal, positiveRayOne, positiveLog] using
    positive_log_division_square positiveRayOne value

/-- The negative open ray with its ordinary subtype topology. -/
abbrev NegativeReal := {value : ℝ // value < 0}

def negativeLog (value : NegativeReal) : ℝ := Real.log (-value.1)

def negativeExp (coordinate : ℝ) : NegativeReal :=
  ⟨-Real.exp coordinate, neg_lt_zero.mpr (Real.exp_pos coordinate)⟩

theorem negativeExp_log (value : NegativeReal) :
    negativeExp (negativeLog value) = value := by
  apply Subtype.ext
  simp only [negativeExp, negativeLog]
  rw [Real.exp_log (neg_pos.mpr value.2)]
  simp

theorem negativeLog_exp (coordinate : ℝ) :
    negativeLog (negativeExp coordinate) = coordinate := by
  simp [negativeLog, negativeExp]

/-- The exact negative-ray log/exp coordinate equivalence. -/
def negativeRayChart : NegativeReal ≃ ℝ where
  toFun := negativeLog
  invFun := negativeExp
  left_inv := negativeExp_log
  right_inv := negativeLog_exp

def negativeToPositive (value : NegativeReal) : PositiveReal :=
  ⟨-value.1, neg_pos.mpr value.2⟩

theorem continuous_negativeLog : Continuous negativeLog := by
  change Continuous (fun value : NegativeReal => Real.log (-value.1))
  have continuousNeg : Continuous (fun value : NegativeReal => -value.1) :=
    continuous_subtype_val.neg
  exact Real.continuous_log'.comp
    (continuousNeg.subtype_mk (fun value => neg_pos.mpr value.2))

theorem continuous_negativeExp : Continuous negativeExp := by
  apply Continuous.subtype_mk
  exact Real.continuous_exp.neg

/-- The negative equivalence is also an ordinary subspace homeomorphism. -/
def negativeRayChartHomeomorph : NegativeReal ≃ₜ ℝ where
  toEquiv := negativeRayChart
  continuous_toFun := continuous_negativeLog
  continuous_invFun := continuous_negativeExp

def negativeRayReciprocal (value : NegativeReal) : NegativeReal :=
  ⟨1 / value.1, one_div_neg.mpr value.2⟩

theorem negative_ray_reciprocal_chart (value : NegativeReal) :
    negativeLog (negativeRayReciprocal value) = -negativeLog value := by
  simp only [negativeLog, negativeRayReciprocal]
  rw [show -(1 / value.1) = 1 / (-value.1) by field_simp]
  simp [one_div, Real.log_inv]

/-- Zero belongs to neither logarithmic ray chart. -/
theorem zero_absent_from_logarithmic_rays :
    (¬ (0 : ℝ) > 0) ∧ (¬ (0 : ℝ) < 0) := by
  norm_num

/-! ## Literal rank separation and absent geometric evidence -/

/-- The original chain degrees, and only those degrees, use the
chain-linearization rank constructor. -/
def chainRank0 : LiteralRank where
  kind := .chainLinearization
  degree := 0

def chainRank1 : LiteralRank where
  kind := .chainLinearization
  degree := 1

def chainRank2 : LiteralRank where
  kind := .chainLinearization
  degree := 2

/-- `C ↔ Γ(C)` is one representation-level coordinate comparison.  The
simplicial degrees zero through four above are not five representation ranks. -/
def doldKanCoordinateArrowRank : LiteralRank where
  kind := .representation
  degree := 1

/-- Proof-relevant rewrites, when referenced by this campaign, retain their
own rewrite-rank constructor. -/
def rewriteWitnessRank : LiteralRank where
  kind := .rewrite
  degree := 1

theorem rank_kinds_are_literal_and_separate :
    chainRank0.kind = .chainLinearization ∧
      chainRank1.kind = .chainLinearization ∧
      chainRank2.kind = .chainLinearization ∧
      doldKanCoordinateArrowRank.kind = .representation ∧
      rewriteWitnessRank.kind = .rewrite ∧
      doldKanCoordinateArrowRank.kind ≠ chainRank1.kind ∧
      rewriteWitnessRank.kind ≠ doldKanCoordinateArrowRank.kind := by
  decide

/-- No geometric rank is promoted by these algebraic and analytic probes. -/
def geometricRankEvidence : Option LiteralRank := none

/-- No carrier-cell implementation of the split repair is present. -/
def carrierCellEvidence : Option Unit := none

/-- No `Phi` comparison witness is present. -/
def phiWitness : Option Unit := none

/-- No active-face or attaching-map realization is present. -/
def attachingMapEvidence : Option Unit := none

theorem geometricRankEvidence_is_absent : geometricRankEvidence = none := rfl

theorem carrierCellEvidence_is_absent : carrierCellEvidence = none := rfl

theorem phiWitness_is_absent : phiWitness = none := rfl

theorem attachingMapEvidence_is_absent : attachingMapEvidence = none := rfl

/-! ## Focused release-surface axiom audit -/

#print axioms pilot_boundary_square_zero
#print axioms pilot_contraction_degree_one
#print axioms gamma_all_face_identities
#print axioms gamma_all_degeneracy_identities
#print axioms gamma_all_mixed_identities
#print axioms gamma_normalized_dimensions_zero_to_four
#print axioms gamma_normalized_positive_faces_vanish
#print axioms gamma_normalized_differentials_are_original
#print axioms pilot_tau_natural_d1
#print axioms gamma_tau_all_face_naturality
#print axioms groupDivision_E40
#print axioms identity_crossed_module_laws
#print axioms trivial_action_peiffer_fails_of_noncommuting
#print axioms arrow_multiply_associative
#print axioms arrow_target_homomorphism
#print axioms internal_groupoid_interchange
#print axioms repair_boundary_square_zero
#print axioms repair_qi_degree_two
#print axioms repair_homotopy_degree_one
#print axioms repair_semantic_triangle
#print axioms semanticReadout_ne_relativeD1
#print axioms relative_kernel_section0_lands_in_kernel
#print axioms relative_kernel_section0_readout
#print axioms relative_d2_base_change
#print axioms relative_d1_base_change
#print axioms integral_row_reduces_mod_three
#print axioms nonzero_skip_not_consecutive_differentials
#print axioms one_phantom_attempt_fails
#print axioms emlE_not_additive_group_homomorphism
#print axioms positive_ray_reciprocal_chart
#print axioms negativeExp_log
#print axioms negativeRayChartHomeomorph
#print axioms negative_ray_reciprocal_chart
#print axioms rank_kinds_are_literal_and_separate
#print axioms geometricRankEvidence_is_absent
#print axioms carrierCellEvidence_is_absent
#print axioms phiWitness_is_absent

end

end EnvLean.DimensionalEquational.GroupRankFactorization

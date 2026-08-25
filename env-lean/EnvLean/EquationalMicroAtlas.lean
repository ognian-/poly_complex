import EnvLean.DimensionalEquational

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 125: a scoped equational micro-atlas

This file formalizes the unrestricted implication relation on the exact
eight-law magma panel selected in Work 125.  Eleven nonreflexive implications
are proved directly.  Six explicit three-element operation tables cover all
other ordered pairs by finite countermodels.

The tower-relative relation below quantifies over all Work-124 globular
towers.  It is deliberately proved equivalent to the local relation: every
magma admits a constant identity-boundary tower.  Consequently, any extra
edge observed in a frozen nondegenerate finite tower panel is evidence about
that named panel, not a theorem about unrestricted towers.
-/

namespace EnvLean.DimensionalEquational.EquationalMicroAtlas

/-! ## Exact ETP law panel -/

/-- The literal eight ETP identifiers used by the micro-atlas. -/
inductive LawId where
  | e3
  | e4
  | e5
  | e40
  | e43
  | e46
  | e3722
  | e4512
deriving DecidableEq, BEq, Repr

/-- The binary operation carried by an algebra over the exact magma
signature. -/
def multiply (algebra : TotalAlgebra magmaSignature)
    (left right : algebra.Carrier 0) : algebra.Carrier 0 :=
  algebra.operation 0 ![left, right]

/-- Satisfaction predicates for the exact equations, with their selected
ETP orientations:

* E3: `x = x*x`;
* E4: `x = x*y`;
* E5: `x = y*x`;
* E40: `x*x = y*y`;
* E43: `x*y = y*x`;
* E46: `x*y = z*w`;
* E3722: `x*y = (x*y)*(x*y)`; and
* E4512: `x*(y*z) = (x*y)*z`.
-/
def Holds (algebra : TotalAlgebra magmaSignature) : LawId → Prop
  | .e3 => ∀ x, x = multiply algebra x x
  | .e4 => ∀ x y, x = multiply algebra x y
  | .e5 => ∀ x y, x = multiply algebra y x
  | .e40 => ∀ x y, multiply algebra x x = multiply algebra y y
  | .e43 => ∀ x y, multiply algebra x y = multiply algebra y x
  | .e46 => ∀ x y z w, multiply algebra x y = multiply algebra z w
  | .e3722 => ∀ x y,
      multiply algebra x y =
        multiply algebra (multiply algebra x y) (multiply algebra x y)
  | .e4512 => ∀ x y z,
      multiply algebra x (multiply algebra y z) =
        multiply algebra (multiply algebra x y) z

/-- Unrestricted local semantic implication over every algebra of the exact
magma signature. -/
def UnrestrictedImplies (source target : LawId) : Prop :=
  ∀ algebra : TotalAlgebra magmaSignature,
    Holds algebra source → Holds algebra target

/-- Implication over all magmas whose sole carrier is finite.  This is kept
separate from both unrestricted implication and any bounded labeled panel. -/
def FiniteImplies (source target : LawId) : Prop :=
  ∀ (algebra : TotalAlgebra magmaSignature),
    (∀ sort, Finite (algebra.Carrier sort)) →
      Holds algebra source → Holds algebra target

theorem unrestrictedImplies_refl (law : LawId) :
    UnrestrictedImplies law law := by
  intro _algebra satisfies
  exact satisfies

theorem unrestrictedImplies_trans {first second third : LawId}
    (firstSecond : UnrestrictedImplies first second)
    (secondThird : UnrestrictedImplies second third) :
    UnrestrictedImplies first third := by
  intro algebra firstHolds
  exact secondThird algebra (firstSecond algebra firstHolds)

/-! ## The eleven unrestricted nonreflexive implications -/

/-- E3 implies E3722 by applying idempotence to the element `x*y`. -/
theorem e3_implies_e3722 : UnrestrictedImplies .e3 .e3722 := by
  intro algebra idempotent x y
  exact idempotent (multiply algebra x y)

/-- E4 implies E3 by the instance `y := x`. -/
theorem e4_implies_e3 : UnrestrictedImplies .e4 .e3 := by
  intro _algebra leftProjection x
  exact leftProjection x x

/-- E4 implies E3722 by applying E4 to the element `x*y`. -/
theorem e4_implies_e3722 : UnrestrictedImplies .e4 .e3722 := by
  intro algebra leftProjection x y
  exact leftProjection (multiply algebra x y) (multiply algebra x y)

/-- Every left-projection magma is associative. -/
theorem e4_implies_e4512 : UnrestrictedImplies .e4 .e4512 := by
  intro algebra leftProjection x y z
  calc
    multiply algebra x (multiply algebra y z) = x :=
      (leftProjection x (multiply algebra y z)).symm
    _ = multiply algebra x y := leftProjection x y
    _ = multiply algebra (multiply algebra x y) z :=
      leftProjection (multiply algebra x y) z

/-- E5 implies E3 by the instance `y := x`. -/
theorem e5_implies_e3 : UnrestrictedImplies .e5 .e3 := by
  intro _algebra rightProjection x
  exact rightProjection x x

/-- E5 implies E3722 by applying E5 to the element `x*y`. -/
theorem e5_implies_e3722 : UnrestrictedImplies .e5 .e3722 := by
  intro algebra rightProjection x y
  exact rightProjection (multiply algebra x y) (multiply algebra x y)

/-- Every right-projection magma is associative. -/
theorem e5_implies_e4512 : UnrestrictedImplies .e5 .e4512 := by
  intro algebra rightProjection x y z
  calc
    multiply algebra x (multiply algebra y z) = multiply algebra y z :=
      (rightProjection (multiply algebra y z) x).symm
    _ = z := (rightProjection z y).symm
    _ = multiply algebra (multiply algebra x y) z :=
      rightProjection z (multiply algebra x y)

/-- A constant product has all squares equal. -/
theorem e46_implies_e40 : UnrestrictedImplies .e46 .e40 := by
  intro _algebra constantProduct x y
  exact constantProduct x x y y

/-- A constant product is commutative. -/
theorem e46_implies_e43 : UnrestrictedImplies .e46 .e43 := by
  intro _algebra constantProduct x y
  exact constantProduct x y y x

/-- A constant product is product-idempotent. -/
theorem e46_implies_e3722 : UnrestrictedImplies .e46 .e3722 := by
  intro algebra constantProduct x y
  exact constantProduct x y (multiply algebra x y) (multiply algebra x y)

/-- A constant product is associative. -/
theorem e46_implies_e4512 : UnrestrictedImplies .e46 .e4512 := by
  intro algebra constantProduct x y z
  exact constantProduct x (multiply algebra y z)
    (multiply algebra x y) z

/-! ## Exact finite countermodel basis -/

/-- A named three-element carrier used for every countermodel table. -/
inductive Three where
  | zero
  | one
  | two
deriving DecidableEq, BEq, Repr

instance : Fintype Three where
  elems := {.zero, .one, .two}
  complete := by
    intro value
    cases value <;> simp

/-- Six operation profiles suffice to separate every ordered pair not present
in the unrestricted implication matrix. -/
inductive CountermodelId where
  | constantZero
  | squaresOnly
  | leftProjection
  | rightProjection
  | xorLike
  | idempotentCommutative
deriving DecidableEq, BEq, Repr

/-- The six complete operation tables, in row-major notation:

`000000000`, `000000010`, `000111222`, `012012012`, `002002220`, and
`001010102`.
-/
def counterMultiply : CountermodelId → Three → Three → Three
  | .constantZero, _, _ => .zero
  | .squaresOnly, .two, .one => .one
  | .squaresOnly, _, _ => .zero
  | .leftProjection, left, _ => left
  | .rightProjection, _, right => right
  | .xorLike, .two, .two => .zero
  | .xorLike, .two, _ => .two
  | .xorLike, _, .two => .two
  | .xorLike, _, _ => .zero
  | .idempotentCommutative, .zero, .two => .one
  | .idempotentCommutative, .two, .zero => .one
  | .idempotentCommutative, .one, .one => .one
  | .idempotentCommutative, .two, .two => .two
  | .idempotentCommutative, _, _ => .zero

abbrev counterAlgebra (model : CountermodelId) :
    TotalAlgebra magmaSignature :=
  magmaAlgebra Three (counterMultiply model)

/-- Direct table semantics, separated from the packaged algebra so finite
decidability is completely explicit. -/
def TableHolds (model : CountermodelId) : LawId → Prop
  | .e3 => ∀ x : Three, x = counterMultiply model x x
  | .e4 => ∀ x y : Three, x = counterMultiply model x y
  | .e5 => ∀ x y : Three, x = counterMultiply model y x
  | .e40 => ∀ x y : Three,
      counterMultiply model x x = counterMultiply model y y
  | .e43 => ∀ x y : Three,
      counterMultiply model x y = counterMultiply model y x
  | .e46 => ∀ x y z w : Three,
      counterMultiply model x y = counterMultiply model z w
  | .e3722 => ∀ x y : Three,
      counterMultiply model x y =
        counterMultiply model (counterMultiply model x y)
          (counterMultiply model x y)
  | .e4512 => ∀ x y z : Three,
      counterMultiply model x (counterMultiply model y z) =
        counterMultiply model (counterMultiply model x y) z

theorem counterAlgebra_holds_iff_tableHolds
    (model : CountermodelId) (law : LawId) :
    Holds (counterAlgebra model) law ↔ TableHolds model law := by
  cases law <;> rfl

/-- The exact truth profile of each countermodel table. -/
def counterProfile : CountermodelId → LawId → Bool
  | .constantZero, .e40 => true
  | .constantZero, .e43 => true
  | .constantZero, .e46 => true
  | .constantZero, .e3722 => true
  | .constantZero, .e4512 => true
  | .squaresOnly, .e40 => true
  | .leftProjection, .e3 => true
  | .leftProjection, .e4 => true
  | .leftProjection, .e3722 => true
  | .leftProjection, .e4512 => true
  | .rightProjection, .e3 => true
  | .rightProjection, .e5 => true
  | .rightProjection, .e3722 => true
  | .rightProjection, .e4512 => true
  | .xorLike, .e40 => true
  | .xorLike, .e43 => true
  | .xorLike, .e4512 => true
  | .idempotentCommutative, .e3 => true
  | .idempotentCommutative, .e43 => true
  | .idempotentCommutative, .e3722 => true
  | _, _ => false

/-- Kernel-checked exhaustive recount of all six complete finite tables. -/
theorem counterAlgebra_profile (model : CountermodelId) (law : LawId) :
    Holds (counterAlgebra model) law ↔ counterProfile model law = true := by
  rw [counterAlgebra_holds_iff_tableHolds]
  cases model <;> cases law <;>
    simp only [TableHolds, counterProfile] <;> decide

/-! ## Complete unrestricted and all-finite classification -/

/-- The expected implication matrix: reflexivity plus the eleven proved
nonreflexive edges, and no others. -/
def generalEdge (source target : LawId) : Bool :=
  match source, target with
    | .e3, .e3 => true
    | .e3, .e3722 => true
    | .e4, .e4 => true
    | .e4, .e3 => true
    | .e4, .e3722 => true
    | .e4, .e4512 => true
    | .e5, .e5 => true
    | .e5, .e3 => true
    | .e5, .e3722 => true
    | .e5, .e4512 => true
    | .e40, .e40 => true
    | .e43, .e43 => true
    | .e46, .e46 => true
    | .e46, .e40 => true
    | .e46, .e43 => true
    | .e46, .e3722 => true
    | .e46, .e4512 => true
    | .e3722, .e3722 => true
    | .e4512, .e4512 => true
    | _, _ => false

/-- A concrete selector for the finite countermodel assigned to each false
matrix entry.  Values on true entries are irrelevant. -/
def separatingModel : LawId → LawId → CountermodelId
  | .e3, .e4 => .rightProjection
  | .e3, .e5 => .leftProjection
  | .e3, .e4512 => .idempotentCommutative
  | .e3, _ => .leftProjection
  | .e4, _ => .leftProjection
  | .e5, _ => .rightProjection
  | .e40, _ => .squaresOnly
  | .e43, .e40 => .idempotentCommutative
  | .e43, .e4512 => .idempotentCommutative
  | .e43, _ => .xorLike
  | .e46, _ => .constantZero
  | .e3722, .e43 => .leftProjection
  | .e3722, .e46 => .leftProjection
  | .e3722, .e3 => .constantZero
  | .e3722, _ => .idempotentCommutative
  | .e4512, .e3 => .xorLike
  | .e4512, .e4 => .xorLike
  | .e4512, .e5 => .xorLike
  | .e4512, .e3722 => .xorLike
  | .e4512, _ => .leftProjection

/-- The selector proves that the six profiles cover all 45 false ordered
pairs. -/
theorem separatingModel_profile {source target : LawId}
    (edge : generalEdge source target = false) :
    counterProfile (separatingModel source target) source = true ∧
      counterProfile (separatingModel source target) target = false := by
  cases source <;> cases target <;>
    simp [generalEdge, separatingModel, counterProfile] at edge ⊢

theorem generalEdge_sound {source target : LawId}
    (edge : generalEdge source target = true) :
    UnrestrictedImplies source target := by
  cases source <;> cases target <;> simp [generalEdge] at edge
  all_goals first
    | exact unrestrictedImplies_refl _
    | exact e3_implies_e3722
    | exact e4_implies_e3
    | exact e4_implies_e3722
    | exact e4_implies_e4512
    | exact e5_implies_e3
    | exact e5_implies_e3722
    | exact e5_implies_e4512
    | exact e46_implies_e40
    | exact e46_implies_e43
    | exact e46_implies_e3722
    | exact e46_implies_e4512

theorem falseEdge_not_unrestricted {source target : LawId}
    (edge : generalEdge source target = false) :
    ¬ UnrestrictedImplies source target := by
  let model := separatingModel source target
  obtain ⟨sourceProfile, targetProfile⟩ := separatingModel_profile edge
  intro implication
  have sourceHolds : Holds (counterAlgebra model) source :=
    (counterAlgebra_profile model source).2 sourceProfile
  have targetHolds : Holds (counterAlgebra model) target :=
    implication (counterAlgebra model) sourceHolds
  have targetTrue := (counterAlgebra_profile model target).1 targetHolds
  rw [targetProfile] at targetTrue
  contradiction

theorem falseEdge_not_finite {source target : LawId}
    (edge : generalEdge source target = false) :
    ¬ FiniteImplies source target := by
  let model := separatingModel source target
  obtain ⟨sourceProfile, targetProfile⟩ := separatingModel_profile edge
  intro implication
  have sourceHolds : Holds (counterAlgebra model) source :=
    (counterAlgebra_profile model source).2 sourceProfile
  have targetHolds : Holds (counterAlgebra model) target :=
    implication (counterAlgebra model) (fun _sort => inferInstance) sourceHolds
  have targetTrue := (counterAlgebra_profile model target).1 targetHolds
  rw [targetProfile] at targetTrue
  contradiction

/-- The exact unrestricted implication classification on the eight-law
panel. -/
theorem unrestrictedImplies_iff_generalEdge (source target : LawId) :
    UnrestrictedImplies source target ↔ generalEdge source target = true := by
  constructor
  · intro implication
    cases edge : generalEdge source target with
    | false => exact (falseEdge_not_unrestricted edge implication).elim
    | true => rfl
  · exact generalEdge_sound

/-- The same matrix classifies implication over all finite magmas: every
negative unrestricted edge already has one of the displayed finite
three-element countermodels. -/
theorem finiteImplies_iff_generalEdge (source target : LawId) :
    FiniteImplies source target ↔ generalEdge source target = true := by
  constructor
  · intro implication
    cases edge : generalEdge source target with
    | false => exact (falseEdge_not_finite edge implication).elim
    | true => rfl
  · intro edge algebra _finite sourceHolds
    exact generalEdge_sound edge algebra sourceHolds

theorem finiteImplies_iff_unrestrictedImplies (source target : LawId) :
    FiniteImplies source target ↔ UnrestrictedImplies source target := by
  rw [finiteImplies_iff_generalEdge, unrestrictedImplies_iff_generalEdge]

/-! ## Unrestricted tower-relative scope and its constant-tower collapse -/

/-- The identity homomorphism of a Work-124 total algebra. -/
def identityHom {signature : FiniteSignature}
    (algebra : TotalAlgebra signature) : TotalHom algebra algebra where
  toFun := fun _sort value => value
  map_operation := by
    intro _symbol _arguments
    rfl

/-- Every algebra gives a globular tower with the same algebra at every rank
and identity source and target boundaries. -/
def constantTower {signature : FiniteSignature}
    (algebra : TotalAlgebra signature) : GlobularTower signature where
  algebra := fun _dimension => algebra
  source := fun _dimension => identityHom algebra
  target := fun _dimension => identityHom algebra
  sourceGlobular := by
    intro _dimension _sort _value
    rfl
  targetGlobular := by
    intro _dimension _sort _value
    rfl

/-- Tower-relative implication when the tower class is literally
unrestricted.  No nondegeneracy, carrier bound, or distinct-boundary
condition is hidden in this predicate. -/
def UnrestrictedTowerRelativeImplies (source target : LawId) : Prop :=
  ∀ (tower : GlobularTower magmaSignature) (dimension : ℕ),
    Holds (tower.algebra dimension) source →
      Holds (tower.algebra dimension) target

/-- Unrestricted tower-relative implication has no extra edges: constant
identity towers witness the converse direction. -/
theorem localImplies_iff_unrestrictedTowerRelative
    (source target : LawId) :
    UnrestrictedImplies source target ↔
      UnrestrictedTowerRelativeImplies source target := by
  constructor
  · intro localProof tower dimension sourceHolds
    exact localProof (tower.algebra dimension) sourceHolds
  · intro towerRelative algebra sourceHolds
    exact towerRelative (constantTower algebra) 0 sourceHolds

/-! The Work-125 gate prints the declarations below. -/

#print axioms e3_implies_e3722
#print axioms e4_implies_e4512
#print axioms e5_implies_e4512
#print axioms e46_implies_e4512
#print axioms counterAlgebra_profile
#print axioms separatingModel_profile
#print axioms unrestrictedImplies_iff_generalEdge
#print axioms finiteImplies_iff_generalEdge
#print axioms finiteImplies_iff_unrestrictedImplies
#print axioms localImplies_iff_unrestrictedTowerRelative

end EnvLean.DimensionalEquational.EquationalMicroAtlas

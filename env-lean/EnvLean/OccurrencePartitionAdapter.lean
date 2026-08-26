import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 138: occurrence--partition adapter lemmas

This file isolates three algebraic obligations used by the finite
occurrence--partition comparison.  It does not identify any operation carrier
with a partition--forest complex and does not import a homology computation.

* A bijection of the cells in every degree, with an orientation sign on each
  source cell, gives an additive equivalence of integral coefficient arrays.
  If those equivalences intertwine the two boundaries, they package into a
  literal based-chain isomorphism.
* An order-two element has zero image in any target with no two-torsion.
* Identity and composition laws for relabeling transport across an
  equivariant bijection.

The cell types in `FiniteBasedChainComplex` are finite, so coefficient
functions are the elementary finite vectors on which the executable matrix
adapter acts.  No quotient-level or rational-only inference is used here.
-/

namespace EnvLean.OperationFoldGeometry.OccurrencePartitionAdapter

universe u v w

variable {Source : Type u} {Target : Type v} {G : Type w}

/-! ## Signed reindexing of finite based coefficient arrays -/

inductive OrientationSign where
  | positive
  | negative
deriving DecidableEq, Repr

namespace OrientationSign

def act : OrientationSign → Int → Int
  | .positive, coefficient => coefficient
  | .negative, coefficient => -coefficient

@[simp] theorem positive_act (coefficient : Int) :
    act .positive coefficient = coefficient := rfl

@[simp] theorem negative_act (coefficient : Int) :
    act .negative coefficient = -coefficient := rfl

@[simp] theorem act_add (sign : OrientationSign) (left right : Int) :
    sign.act (left + right) = sign.act left + sign.act right := by
  cases sign with
  | positive => rfl
  | negative => simp [act, add_comm]

@[simp] theorem act_act (sign : OrientationSign) (coefficient : Int) :
    sign.act (sign.act coefficient) = coefficient := by
  cases sign <;> simp [act]

end OrientationSign

/-- Integral coefficient arrays on a cell basis. -/
abbrev Coefficients (Cell : Type u) := Cell → Int

/--
The signed permutation induced by a cell bijection.  The inverse uses the
same sign because both available signs square to one.
-/
def signedReindex (equivalence : Source ≃ Target)
    (sign : Source → OrientationSign) :
    Coefficients Source ≃+ Coefficients Target where
  toFun source target :=
    (sign (equivalence.symm target)).act
      (source (equivalence.symm target))
  invFun target source :=
    (sign source).act (target (equivalence source))
  left_inv source := by
    funext cell
    simp
  right_inv target := by
    funext cell
    simp
  map_add' left right := by
    funext cell
    simp

/-- A finite integral based chain complex, presented degree by degree. -/
structure FiniteBasedChainComplex where
  Cell : Nat → Type u
  finiteCell : ∀ degree, Fintype (Cell degree)
  boundary : ∀ degree,
    Coefficients (Cell (degree + 1)) →+
      Coefficients (Cell degree)
  boundary_boundary : ∀ degree
      (chain : Coefficients (Cell (degree + 2))),
    boundary degree (boundary (degree + 1) chain) = 0

/-- A degreewise additive equivalence which commutes with every boundary. -/
structure FiniteBasedChainIso
    (source : FiniteBasedChainComplex.{u})
    (target : FiniteBasedChainComplex.{v}) where
  degreeEquiv : ∀ degree,
    Coefficients (source.Cell degree) ≃+
      Coefficients (target.Cell degree)
  boundary_commutes : ∀ degree
      (chain : Coefficients (source.Cell (degree + 1))),
    target.boundary degree (degreeEquiv (degree + 1) chain) =
      degreeEquiv degree (source.boundary degree chain)

/-- Construct the literal chain isomorphism supplied by signed cell maps. -/
def signedDegreewiseChainIso
    (source : FiniteBasedChainComplex.{u})
    (target : FiniteBasedChainComplex.{v})
    (cellEquiv : ∀ degree, source.Cell degree ≃ target.Cell degree)
    (sign : ∀ degree, source.Cell degree → OrientationSign)
    (boundary_intertwines : ∀ degree
        (chain : Coefficients (source.Cell (degree + 1))),
      target.boundary degree
          (signedReindex (cellEquiv (degree + 1)) (sign (degree + 1)) chain) =
        signedReindex (cellEquiv degree) (sign degree)
          (source.boundary degree chain)) :
    FiniteBasedChainIso source target where
  degreeEquiv degree := signedReindex (cellEquiv degree) (sign degree)
  boundary_commutes := boundary_intertwines

/--
The Work-138 adapter obligation in theorem form: signed degreewise
bijections plus the literal boundary square produce a based-chain
isomorphism.
-/
theorem signed_degreewise_bijections_give_chainIso
    (source : FiniteBasedChainComplex.{u})
    (target : FiniteBasedChainComplex.{v})
    (cellEquiv : ∀ degree, source.Cell degree ≃ target.Cell degree)
    (sign : ∀ degree, source.Cell degree → OrientationSign)
    (boundary_intertwines : ∀ degree
        (chain : Coefficients (source.Cell (degree + 1))),
      target.boundary degree
          (signedReindex (cellEquiv (degree + 1)) (sign (degree + 1)) chain) =
        signedReindex (cellEquiv degree) (sign degree)
          (source.boundary degree chain)) :
    Nonempty (FiniteBasedChainIso source target) :=
  ⟨signedDegreewiseChainIso source target cellEquiv sign
    boundary_intertwines⟩

/-- Boundary intertwining also holds in the inverse direction. -/
theorem FiniteBasedChainIso.inverse_boundary
    {source : FiniteBasedChainComplex.{u}}
    {target : FiniteBasedChainComplex.{v}}
    (isomorphism : FiniteBasedChainIso source target)
    (degree : Nat)
    (chain : Coefficients (target.Cell (degree + 1))) :
    source.boundary degree
        ((isomorphism.degreeEquiv (degree + 1)).symm chain) =
      (isomorphism.degreeEquiv degree).symm
        (target.boundary degree chain) := by
  apply (isomorphism.degreeEquiv degree).injective
  rw [← isomorphism.boundary_commutes]
  simp

/-- A zero-boundary chain is carried to a zero-boundary chain. -/
theorem FiniteBasedChainIso.maps_cycle
    {source : FiniteBasedChainComplex.{u}}
    {target : FiniteBasedChainComplex.{v}}
    (isomorphism : FiniteBasedChainIso source target)
    (degree : Nat)
    (chain : Coefficients (source.Cell (degree + 1)))
    (cycle : source.boundary degree chain = 0) :
    target.boundary degree
        (isomorphism.degreeEquiv (degree + 1) chain) = 0 := by
  rw [isomorphism.boundary_commutes, cycle]
  exact (isomorphism.degreeEquiv degree).map_zero

/-! ## The order-two obstruction -/

/-- The exact fragment of torsion-freeness needed by the `P_4` comparison. -/
def TwoTorsionFree (A : Type u) [AddCommGroup A] : Prop :=
  ∀ element : A, element + element = 0 → element = 0

/-- Any additive map kills an order-two element in a target without two-torsion. -/
theorem orderTwo_maps_zero
    {A : Type u} {B : Type v}
    [AddCommGroup A] [AddCommGroup B]
    (map : A →+ B) (target_twoTorsionFree : TwoTorsionFree B)
    (element : A) (order_two : element + element = 0) :
    map element = 0 := by
  apply target_twoTorsionFree
  calc
    map element + map element = map (element + element) :=
      (map.map_add element element).symm
    _ = map 0 := congrArg map order_two
    _ = 0 := map.map_zero

/-- Integral coefficient arrays themselves have no two-torsion. -/
theorem coefficientFunctions_twoTorsionFree (Cell : Type u) :
    TwoTorsionFree (Coefficients Cell) := by
  intro vector doubled
  funext cell
  have coordinate : vector cell + vector cell = (0 : Int) := by
    simpa only [Pi.add_apply, Pi.zero_apply] using congrFun doubled cell
  change vector cell = (0 : Int)
  omega

/-! ## Transport of relabel actions -/

/-- Identity and composition laws for a raw relabel operation. -/
structure RelabelLaws (G : Type u) [Monoid G]
    {X : Type v} (relabel : G → X → X) : Prop where
  identity : ∀ x, relabel 1 x = x
  composition : ∀ g h x,
    relabel (g * h) x = relabel g (relabel h x)

/-- A cell bijection intertwines the source and target relabel operations. -/
def RelabelEquivariant
    (equivalence : Source ≃ Target)
    (sourceRelabel : G → Source → Source)
    (targetRelabel : G → Target → Target) : Prop :=
  ∀ g source,
    equivalence (sourceRelabel g source) =
      targetRelabel g (equivalence source)

/--
An equivariant bijection transports the identity and composition laws from
the source carrier to the target carrier.
-/
theorem relabel_laws_transport
    [Monoid G]
    (equivalence : Source ≃ Target)
    (sourceRelabel : G → Source → Source)
    (targetRelabel : G → Target → Target)
    (sourceLaws : RelabelLaws G sourceRelabel)
    (equivariant : RelabelEquivariant equivalence sourceRelabel targetRelabel) :
    RelabelLaws G targetRelabel := by
  constructor
  · intro target
    rcases equivalence.surjective target with ⟨source, rfl⟩
    rw [← equivariant, sourceLaws.identity]
  · intro g h target
    rcases equivalence.surjective target with ⟨source, rfl⟩
    rw [← equivariant, sourceLaws.composition,
      equivariant, equivariant]

#print axioms signed_degreewise_bijections_give_chainIso
#print axioms FiniteBasedChainIso.inverse_boundary
#print axioms FiniteBasedChainIso.maps_cycle
#print axioms orderTwo_maps_zero
#print axioms coefficientFunctions_twoTorsionFree
#print axioms relabel_laws_transport

end EnvLean.OperationFoldGeometry.OccurrencePartitionAdapter

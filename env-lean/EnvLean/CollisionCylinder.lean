import EnvLean.CollisionKernel

set_option linter.style.header false

/-! # The signed collision-cylinder contraction -/

namespace EnvLean.CollisionCylinder

universe u v w

variable {K₁ : Type u} {K₂ : Type v} {R₃ : Type w}
  [AddCommGroup K₁] [AddCommGroup K₂] [AddCommGroup R₃]

/-- The degree-two kernel after adjoining a suspended copy of `K₁`. -/
def coneD₂ (d : K₂ →+ K₁) (value : K₂ × K₁) : K₁ :=
  d value.1 + value.2

/-- The first cylinder homotopy sends a kernel element to its suspension. -/
def coneH₁ (value : K₁) : K₂ × K₁ :=
  (0, value)

theorem cone_contract_degree_one (d : K₂ →+ K₁) (value : K₁) :
    coneD₂ d (coneH₁ (K₂ := K₂) value) = value := by
  simp [coneD₂, coneH₁]

/-- A family of remaining degree-three fibre differences, expressed by their
degree-two boundaries. -/
structure FibreBoundary (d : K₂ →+ K₁) where
  boundary : R₃ →+ K₂ × K₁
  closes : ∀ value, coneD₂ d (boundary value) = 0

/-- The next cylinder boundary: vertical witness coherences plus raw fibre
differences. -/
def coneD₃ (d : K₂ →+ K₁) (fibre : FibreBoundary (R₃ := R₃) d)
    (value : K₂ × R₃) : K₂ × K₁ :=
  (value.1, -d value.1) + fibre.boundary value.2

/-- The second homotopy retains the unsuspended `K₂` coordinate. -/
def coneH₂ (value : K₂ × K₁) : K₂ × R₃ :=
  (value.1, 0)

theorem cone_chain_degree_three (d : K₂ →+ K₁)
    (fibre : FibreBoundary (R₃ := R₃) d) (value : K₂ × R₃) :
    coneD₂ d (coneD₃ d fibre value) = 0 := by
  rcases value with ⟨kernel, residual⟩
  have closes := fibre.closes residual
  change d (fibre.boundary residual).1 + (fibre.boundary residual).2 = 0 at closes
  change d (kernel + (fibre.boundary residual).1) +
    (-d kernel + (fibre.boundary residual).2) = 0
  rw [map_add]
  calc
    d kernel + d (fibre.boundary residual).1 +
        (-d kernel + (fibre.boundary residual).2) =
      d (fibre.boundary residual).1 + (fibre.boundary residual).2 := by abel
    _ = 0 := closes

theorem cone_contract_degree_two (d : K₂ →+ K₁)
    (fibre : FibreBoundary (R₃ := R₃) d) (value : K₂ × K₁) :
    coneD₃ d fibre (coneH₂ (R₃ := R₃) value) +
      coneH₁ (K₂ := K₂) (coneD₂ d value) = value := by
  rcases value with ⟨kernel, lower⟩
  ext <;> simp [coneD₃, coneH₂, coneH₁, coneD₂]

/-- The closed collision barrel is the raw fibre difference minus the
homotopy correction of its boundary. -/
def collisionBarrel {d : K₂ →+ K₁} (fibre : FibreBoundary (R₃ := R₃) d)
    (value : R₃) : K₂ × R₃ :=
  (0, value) - coneH₂ (R₃ := R₃) (fibre.boundary value)

theorem collisionBarrel_closed (d : K₂ →+ K₁)
    (fibre : FibreBoundary (R₃ := R₃) d) (value : R₃) :
    coneD₃ d fibre (collisionBarrel fibre value) = 0 := by
  rcases equation : fibre.boundary value with ⟨first, second⟩
  have cycle := fibre.closes value
  rw [equation] at cycle
  change d first + second = 0 at cycle
  ext
  · simp [collisionBarrel, coneD₃, coneH₂, equation]
  · simp [collisionBarrel, coneD₃, coneH₂, equation, map_neg]
    exact cycle

/-- The third homotopy is projection to the remaining fibre-difference
coordinate. -/
def coneH₃ (value : K₂ × R₃) : R₃ :=
  value.2

theorem cone_contract_degree_three (d : K₂ →+ K₁)
    (fibre : FibreBoundary (R₃ := R₃) d) (value : K₂ × R₃) :
    collisionBarrel fibre (coneH₃ value) +
      coneH₂ (R₃ := R₃) (coneD₃ d fibre value) = value := by
  rcases value with ⟨kernel, residual⟩
  ext <;> simp [collisionBarrel, coneH₃, coneH₂, coneD₃]

/-- Abstract data needed for correcting a chosen section lift. -/
structure LiftCorrection (A₁ : Type u) (A₂ : Type v) (A₃ : Type w)
    [AddCommGroup A₁] [AddCommGroup A₂] [AddCommGroup A₃] where
  d₂ : A₂ →+ A₁
  d₃ : A₃ →+ A₂
  h₁ : A₁ →+ A₂
  h₂ : A₂ →+ A₃
  chain : d₂.comp d₃ = 0
  contractTwo : ∀ value, d₃ (h₂ value) + h₁ (d₂ value) = value

def correctedLift {A₁ : Type u} {A₂ : Type v} {A₃ : Type w}
    [AddCommGroup A₁] [AddCommGroup A₂] [AddCommGroup A₃]
    (data : LiftCorrection A₁ A₂ A₃) (chosen : A₃) : A₃ :=
  chosen - data.h₂ (data.d₃ chosen)

theorem correctedLift_closed {A₁ : Type u} {A₂ : Type v} {A₃ : Type w}
    [AddCommGroup A₁] [AddCommGroup A₂] [AddCommGroup A₃]
    (data : LiftCorrection A₁ A₂ A₃) (chosen : A₃) :
    data.d₃ (correctedLift data chosen) = 0 := by
  have chainPoint := DFunLike.congr_fun data.chain chosen
  have contract := data.contractTwo (data.d₃ chosen)
  change data.d₂ (data.d₃ chosen) = 0 at chainPoint
  rw [chainPoint, map_zero, add_zero] at contract
  rw [show data.d₃ (correctedLift data chosen) =
      data.d₃ chosen - data.d₃ (data.h₂ (data.d₃ chosen)) by
        simp [correctedLift]]
  rw [contract]
  simp

theorem correctedLift_preserves_image
    {A₁ : Type u} {A₂ : Type v} {A₃ : Type w} {Q : Type*}
    [AddCommGroup A₁] [AddCommGroup A₂] [AddCommGroup A₃] [AddCommGroup Q]
    (data : LiftCorrection A₁ A₂ A₃) (quotient : A₃ →+ Q)
    (vertical : ∀ value, quotient (data.h₂ value) = 0) (chosen : A₃) :
    quotient (correctedLift data chosen) = quotient chosen := by
  simp [correctedLift, vertical]

end EnvLean.CollisionCylinder

#print axioms EnvLean.CollisionCylinder.cone_contract_degree_one
#print axioms EnvLean.CollisionCylinder.cone_chain_degree_three
#print axioms EnvLean.CollisionCylinder.cone_contract_degree_two
#print axioms EnvLean.CollisionCylinder.collisionBarrel_closed
#print axioms EnvLean.CollisionCylinder.cone_contract_degree_three
#print axioms EnvLean.CollisionCylinder.correctedLift_closed
#print axioms EnvLean.CollisionCylinder.correctedLift_preserves_image

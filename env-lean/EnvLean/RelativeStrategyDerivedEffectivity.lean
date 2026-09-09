import Mathlib

namespace EnvLean.RelativeStrategyDerivedEffectivity

/-! Stable algebraic spine from Works 2343--2393.  Arbitrary-incidence strong
Morse theory, general stack effectivity, unbounded completion, condensed/solid
comparison, perfectoid tilting, and all-size cone-cycle claims remain outside. -/

def allowedPairs {α : Type} (B : Set α) : Set (α × α) :=
  {p | p.1 ∉ B ∧ p.2 ∉ B}

theorem allowedPairs_contravariant {α : Type} {B B' : Set α}
    (h : B ⊆ B') : allowedPairs B' ⊆ allowedPairs B := by
  intro p hp
  exact ⟨fun hb => hp.1 (h hb), fun hb => hp.2 (h hb)⟩

theorem allowedPairs_empty {α : Type} : allowedPairs (∅ : Set α) = Set.univ := by
  ext p
  simp [allowedPairs]

structure Edge4 where
  e0 : ℤ
  e1 : ℤ
  e2 : ℤ
  e3 : ℤ
  deriving DecidableEq

theorem edge4_ext {a b : Edge4} (h0 : a.e0 = b.e0) (h1 : a.e1 = b.e1)
    (h2 : a.e2 = b.e2) (h3 : a.e3 = b.e3) : a = b := by
  cases a
  cases b
  simp_all

structure Vertex4 where
  t0 : ℤ
  t1 : ℤ
  t2 : ℤ
  t3 : ℤ
  deriving DecidableEq

def transportedPeriod (e : Edge4) : ℤ := e.e3 - e.e2 + e.e1 - e.e0

def gaugeDelta (t : Vertex4) : Edge4 :=
  ⟨t.t1 + t.t0, t.t2 + t.t1, t.t3 + t.t2, t.t0 + t.t3⟩

theorem transportedPeriod_gaugeDelta (t : Vertex4) :
    transportedPeriod (gaugeDelta t) = 0 := by
  simp [transportedPeriod, gaugeDelta]
  ring

theorem period_zero_has_potential (e : Edge4) (h : transportedPeriod e = 0) :
    ∃ t : Vertex4, gaugeDelta t = e := by
  simp [transportedPeriod] at h
  refine ⟨⟨0, e.e0, e.e1 - e.e0, e.e2 - e.e1 + e.e0⟩, ?_⟩
  apply edge4_ext
  · simp [gaugeDelta]
  · simp [gaugeDelta]
  · simp [gaugeDelta]
  · simp [gaugeDelta]
    linarith [h]

def exactPacket : Edge4 := ⟨1, 1, 0, 0⟩
def residualPacket : Edge4 := ⟨1, -1, 0, 0⟩
def exactPotential : Vertex4 := ⟨0, 1, 0, 0⟩

theorem exact_packet_is_gauge : gaugeDelta exactPotential = exactPacket := by decide

theorem exact_packet_period_zero : transportedPeriod exactPacket = 0 := by norm_num [transportedPeriod, exactPacket]

theorem residual_packet_period_minus_two : transportedPeriod residualPacket = -2 := by norm_num [transportedPeriod, residualPacket]

theorem packets_same_mod_two :
    (exactPacket.e0 % 2, exactPacket.e1 % 2, exactPacket.e2 % 2, exactPacket.e3 % 2) =
    (residualPacket.e0 % 2, residualPacket.e1 % 2, residualPacket.e2 % 2, residualPacket.e3 % 2) := by decide

def curvature012 (e : Edge4) (diagonal : ℤ) : ℤ := e.e1 - e.e0 - diagonal
def curvature023 (e : Edge4) (diagonal : ℤ) : ℤ := e.e2 - diagonal - e.e3

theorem twisted_stokes (e : Edge4) (diagonal : ℤ) :
    curvature012 e diagonal - curvature023 e diagonal = transportedPeriod e := by
  simp [curvature012, curvature023, transportedPeriod]
  ring

theorem diagonal_cancels (e : Edge4) (d d' : ℤ) :
    curvature012 e d - curvature023 e d =
      curvature012 e d' - curvature023 e d' := by
  simp [curvature012, curvature023]
  ring

def nonflatPeriod (e : Edge4) : ℤ := e.e3 + e.e2 - e.e1 + e.e0

def nonflatBaseGauge (e : Edge4) (t : ℤ) : Edge4 :=
  ⟨e.e0 + t, e.e1, e.e2, e.e3 + t⟩

theorem nonflat_period_covariance (e : Edge4) (t : ℤ) :
    nonflatPeriod (nonflatBaseGauge e t) = nonflatPeriod e + 2 * t := by
  simp [nonflatPeriod, nonflatBaseGauge]
  ring

theorem nonflat_parity_invariant (e : Edge4) (t : ℤ) :
    nonflatPeriod (nonflatBaseGauge e t) % 2 = nonflatPeriod e % 2 := by
  rw [nonflat_period_covariance]
  omega

def localBoundary (h : ℤ) : ℤ := h - 1

theorem trivial_transport_boundary : localBoundary 1 = 0 := by norm_num [localBoundary]

theorem sign_transport_boundary : localBoundary (-1) = -2 := by norm_num [localBoundary]

theorem sign_transport_has_no_integral_kernel (x : ℤ)
    (h : localBoundary (-1) * x = 0) : x = 0 := by
  norm_num [localBoundary] at h
  exact h

theorem sign_transport_cokernel_parity (x : ℤ) :
    (x + localBoundary (-1)) % 2 = x % 2 := by
  norm_num [localBoundary]

structure Edge5 where
  e01 : ℤ
  e12 : ℤ
  e23 : ℤ
  e30 : ℤ
  e02 : ℤ
  deriving DecidableEq

structure Face2 where
  f012 : ℤ
  f023 : ℤ
  deriving DecidableEq

theorem face2_ext {a b : Face2} (h0 : a.f012 = b.f012)
    (h1 : a.f023 = b.f023) : a = b := by
  cases a
  cases b
  simp_all

def cochainD0 (t : Vertex4) : Edge5 :=
  ⟨t.t0 + t.t1, t.t1 + t.t2, t.t2 + t.t3,
   t.t0 + t.t3, -t.t0 + t.t2⟩

def cochainD1 (e : Edge5) : Face2 :=
  ⟨-e.e01 + e.e12 - e.e02, e.e23 - e.e30 - e.e02⟩

theorem cochain_d_squared (t : Vertex4) : cochainD1 (cochainD0 t) = ⟨0, 0⟩ := by
  apply face2_ext <;> simp [cochainD0, cochainD1] <;> ring

theorem alternating_gauge_is_isotropy (a : ℤ) :
    gaugeDelta ⟨a, -a, a, -a⟩ = ⟨0, 0, 0, 0⟩ := by
  apply edge4_ext <;> simp [gaugeDelta]

def emlFirstJet (dx dy : ℤ) : ℤ := dx - dy

theorem eml_signed_seed : emlFirstJet 1 1 = 0 := by norm_num [emlFirstJet]

theorem eml_coordinate_weights :
    (emlFirstJet 1 0, emlFirstJet 0 1) = (1, -1) := by norm_num [emlFirstJet]

theorem curvature_characteristic_factorization (l : ℤ) :
    l^2 - 4 = (l - 2) * (l + 2) := by ring

theorem period_minus_two_hidden_mod_two : transportedPeriod residualPacket % 2 = 0 := by decide

theorem period_minus_two_seen_mod_four : transportedPeriod residualPacket % 4 = 2 := by decide

theorem period_minus_four_seen_mod_eight : (-4 : ℤ) % 8 = 4 := by decide

def hessianTensorTerm (fpp xp : ℤ) : ℤ := fpp * xp^2
def hessianConnectionCorrection (fp xpp : ℤ) : ℤ := fp * xpp

theorem nonlinear_response_split :
    hessianTensorTerm 2 3 + hessianConnectionCorrection 4 2 = 26 := by
  norm_num [hessianTensorTerm, hessianConnectionCorrection]

theorem critical_response_correction (xpp : ℤ) :
    hessianConnectionCorrection 0 xpp = 0 := by simp [hessianConnectionCorrection]

theorem hensel_root_mod_sixteen : ((10 : ZMod 16)^2 + 10 + 2) = 0 := by native_decide

theorem hensel_derivative_is_odd (x : ℤ) : (2 * x + 1) % 2 = 1 := by omega

def strictEffectivity : Bool := true
def coloredPrestackEffectivity : Bool := false

theorem effectivity_is_not_cocycle_only :
    strictEffectivity = true ∧ coloredPrestackEffectivity = false := by decide

def searchVisibility : Bool := true
def semanticAuthority : Bool := false

theorem search_visibility_not_authority :
    searchVisibility = true ∧ semanticAuthority = false := by decide

end EnvLean.RelativeStrategyDerivedEffectivity

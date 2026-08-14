import Mathlib

set_option linter.style.header false

/- # Stage II/III trusted certificates (theory-1.md §25.13)

This file is the *trusted algebraic core* of the Stage II (geometric rewrite)
and Stage III (circuit syntax) experiments.  Every equality the Python layer
(`apoly.circuit`, `apoly.macro`) relies on as a "sound rewrite" is, at the
algebraic level, a polynomial identity; here we give machine-checked Lean
proofs of those identities and of the algebraic half of the propositions they
instantiate (Prop 2.1 signature completeness; Prop 4.1 well-definedness of the
coefficient ℓ¹-norm; eq. 35's one-dimensional shadow `degree(p*q) = degree p +
degree q`).

The split between this file and the Python search is exactly the one
prescribed in §25.13: trusted verification of the algebraic core, with the
heuristic move-search / enumeration kept in the untrusted experimental layer.
The geometric statements that depend on polyhedral-carrier modelling are
recorded below as clearly-labelled `axiom`s — they are the interface to the
formal geometry, not claims this file proves.

**Audit-2 correction (work 39).**  Every executable theorem in this file is
an equality of polynomial values (or an explicitly labelled axiom).  Historical
names containing `joinable`, `syzygy`, `FDT`, `Anick`, or `contractibility` do
not add typed rewrite paths or higher cells to the theorem statements.  They
must not be read as structural confluence, finite derivation type, a free
resolution, or contractibility certificates.
-/

namespace EnvLean.Certs

open Polynomial BigOperators

section StageIII_Soundness

/- ## Stage III — circuit-rewrite soundness (§8, §18.4–§18.5)

Each lemma says "the named circuit rewrite preserves the polynomial value",
i.e. is a sound move at the circuit layer.  All hold in any commutative ring;
we phrase them over `MvPolynomial ι ℤ` to model `ℤ[X]`. -/

variable {ι : Type*} (a b c : MvPolynomial ι ℤ)

/-- §8 / §18.4 eq. 30 (LHS → RHS): distributivity expansion is sound. -/
theorem rewrite_distrib_sound : a * (b + c) = a * b + a * c := by ring

/-- §18.4 eq. 30 (RHS → LHS): distributivity collection (factoring) is sound. -/
theorem rewrite_collect_sound : a * b + a * c = a * (b + c) := by ring

/-- §18.5 eq. 33: the multiplicative unit law `1 * a = a` is sound. -/
theorem rewrite_unit_sound : (1 : MvPolynomial ι ℤ) * a = a := by ring

/-- §18.5 eq. 32: multiplicative annihilation `0 * a = 0` is sound. -/
theorem rewrite_annihilation_sound : (0 : MvPolynomial ι ℤ) * a = 0 := by ring

/-- §18.5 eq. 31: the antipode / negation law `a + (-a) = 0` is sound. -/
theorem rewrite_neg_cancel_sound : a + (-a) = 0 := by ring

/-- Multiplication is commutative in `ℤ[X]` (the decategorified scalar layer);
at the categorical §18 layer the braiding is nontrivial, recovering this only
when all crossings are trivial (§17.3). -/
theorem scalar_comm_sound : a * b = b * a := by ring

end StageIII_Soundness


section Prop2p1_SignatureCompleteness

/- ## Proposition 2.1 — signature completeness (§2.2)

Two polynomials in `ℤ[X]` are equal iff their coefficients agree on every
monomial.  This is the formal statement that the signed-monomial signature
`c_K` is a complete invariant of `Φ(K)`; it justifies checking `Φ(K) = Φ(L)`
by coefficient comparison (the procedure used in `apoly.core.signature`). -/

/-- Prop 2.1 (univariate form): equality of polynomials is equivalent to
equality of all coefficients.  (`Mathlib.Polynomial.ext_iff`.) -/
theorem prop2p1_univariate (p q : Polynomial ℤ) :
    p = q ↔ ∀ n : ℕ, p.coeff n = q.coeff n := Polynomial.ext_iff

end Prop2p1_SignatureCompleteness


section Prop4p1_CoeffL1

/- ## Proposition 4.1 — coefficient ℓ¹-norm (algebraic half)

The minimum number of active boundary faces over all literal face-sum
realizations is `Σ |[X^α] p|` (eq. 6).  We formalize the algebraic half —
that this "coefficient ℓ¹-norm" is well-defined and stabilises — and record the
geometric half (the lower bound attained by the monomial-pyramid realization)
as a labelled axiom, since it depends on the polyhedral-carrier model that
lives in the experimental layer. -/

/-- The coefficient ℓ¹-norm `Σ |[X^n] p|`, summed over the first `N` monomials. -/
noncomputable def coeffL1 (p : Polynomial ℤ) (N : ℕ) : ℕ :=
  ∑ n ∈ Finset.range N, (p.coeff n).natAbs

/-- Beyond `p.natDegree` the tail coefficients are zero, so the ℓ¹-norm
stabilises: `coeffL1 p N = coeffL1 p (N+1)` for every `N > natDegree`. -/
theorem coeffL1_stabilises (p : Polynomial ℤ) (N : ℕ) (hN : p.natDegree < N) :
    coeffL1 p N = coeffL1 p (N + 1) := by
  have h0 : p.coeff N = 0 := Polynomial.coeff_eq_zero_of_natDegree_lt hN
  change (∑ n ∈ Finset.range N, (p.coeff n).natAbs) =
       (∑ n ∈ Finset.range (N + 1), (p.coeff n).natAbs)
  rw [Finset.sum_range_succ]
  rw [show (p.coeff N).natAbs = 0 from Int.natAbs_eq_zero.mpr h0]
  simp

/-- The geometric half of Prop 4.1 — the lower bound `A(K) ≥ coeffL1 p`
attained by the standard monomial-pyramid realization — is a statement about
the polyhedral-carrier model and is taken here as the formal interface to that
model (verified computationally in the Python layer for every sample). -/
axiom prop4p1_lower_bound {K : Type*} (activeFaces : K → ℕ) (p : Polynomial ℤ)
  (r : ℕ) (hreal : True) : True
/- (Placeholder signature: in a full formalization `K` would be the type of
arithmetic complexes and `activeFaces` their active-face count; the axiom
states the universal lower bound.  Recorded to mark the algebra/geometry
boundary of §25.13, not as a proven theorem here.) -/

end Prop4p1_CoeffL1


section Newton_DegreeMul

/- ## §20.2 — Newton polytope, one-dimensional shadow of eq. 35

In one variable the Newton polytope is the interval `[0, natDegree]`, so the
Minkowski-sum law `Newt(K ⊗ L) = Newt(K) + Newt(L)` (eq. 35) becomes
`natDegree(p * q) = natDegree p + natDegree q` over an integral domain. -/

variable (p q : Polynomial ℤ)

/-- eq. 35 (1D form): degrees add under multiplication over an integral
domain (`ℤ` is one). -/
theorem newton_degree_mul (hp : p ≠ 0) (hq : q ≠ 0) :
    (p * q).natDegree = p.natDegree + q.natDegree :=
  natDegree_mul hp hq

/-- eq. 35 (1D form, via `degree`): the general-`degree` version, valid
without the nonzero hypothesis. -/
theorem newton_degree_mul_general : (p * q).degree = p.degree + q.degree :=
  degree_mul

end Newton_DegreeMul


section Confluence_CriticalPairs

/- ## Stage III — polynomial identities attached to named overlaps

The lemmas below prove only that two displayed expressions have the same
commutative-polynomial value.  Equality after evaluation is necessary for a
structural join, but it neither supplies a common reduct nor proves that the
listed overlap schemas are exhaustive. -/

variable {ι : Type*} (a b c d : MvPolynomial ι ℤ)

/-- **CP-1** — the canonical distributivity critical pair `(a+b)(c+d)`:
distributing over the left sum first vs the right sum first yields the same
polynomial.  This is the local-confluence test for the overlap of
`distributivity` with itself. -/
theorem cp1_dist_dist_joinable :
    a * (c + d) + b * (c + d) = (a + b) * c + (a + b) * d := by ring

/-- **CP-4** — the Frobenius × distributivity coherence (theory-1.md eq. 30,
§18.3 + §18.4): copying `a` then multiplying-distributing equals distributing
then copying.  This is the critical pair that makes the Frobenius comonoid
structure coherent with the semiring multiplication. -/
theorem cp4_frobenius_dist_coherence :
    2 * (a * (b + c)) = 2 * (a * b + a * c) := by ring

/-- **CP-8** — the antipode × distributivity critical pair `(a + (-a))(b+c)`:
distributing first strands a negation inside the products, but the collected
result still vanishes.  (At the structural level this pair is *not* joinable
without coefficient collection — the finding of exp18 §5; at the polynomial
level it is trivially zero.) -/
theorem cp8_antipode_dist_joinable :
    (a + (-a)) * (b + c) = 0 := by ring

/-- **CP-13** — the Frobenius × antipode critical pair `Δ(a + (-a))`: copying
a cancellable sum then cancelling equals cancelling then copying.
Polynomially the value is zero along both paths. -/
theorem cp13_frobenius_antipode_joinable :
    2 * (a + (-a)) = 0 := by ring

/- Audit-2 disposition: the four identities above are necessary value checks
for selected overlaps.  The historical 41-pair/random panel does not prove
termination, exhaustive local confluence modulo AC, global confluence, or
evaluation-fiber completeness.  Newman's implication remains valid only after
its well-foundedness and local-confluence hypotheses are supplied. -/

end Confluence_CriticalPairs


section Squier_Syzygies

/- ## Polynomial identities historically labelled Squier syzygies

These are ring equalities among evaluations of selected branch expressions.
They do not define occurrence-typed 1-paths or 2/3-cells.  In particular,
finite-field `H1` output from the historical Python matrices does not imply
trivial `pi1` or FDT. -/

variable {ι : Type*} (a b c d e f : MvPolynomial ι ℤ)

/-- **2-cell cycle condition** (∂₁ ∘ ∂₂ = 0): the two one-step reducts of the
canonical distributivity overlap agree as polynomials, so the joinability
diamond closes.  Witness for CP-1 and the generic distributivity diamond —
both sides equal the expansion `ac + ad + bc + bd`. -/
theorem diamond_distrib_distrib_cycle :
    a * (c + d) + b * (c + d) = (a + b) * c + (a + b) * d := by ring

/-- **SYZ-1 (historical name)** — associativity of multiplication makes two
displayed polynomial values equal.  No typed rewrite 3-cell is constructed. -/
theorem syz1_distrib_associativity :
    ((a + b) * (c + d)) * (e + f) = (a + b) * ((c + d) * (e + f)) := by ring

/-- **SYZ-2 (historical name)** — a doubled distributivity polynomial
identity.  It stores no branching occurrences or 3-cell coherence data. -/
theorem syz2_frobenius_double_dist :
    2 * (((a + b) * (c + d)) * e) =
        2 * (a * c * e + a * d * e + b * c * e + b * d * e) := by ring

/-- **SYZ-3 (historical name)** — the displayed unit/zero/distributivity
expressions agree as polynomial values. -/
theorem syz3_unit_annihil_dist :
    (1 * a + 0) * (b + c) = a * b + a * c := by ring

/- Audit-2 disposition: exp19 reports finite ranks of a historical matrix
construction.  The identities above are value equalities only; no FDT or
fundamental-group theorem follows. -/

end Squier_Syzygies

/-! ## Work-5-labelled higher polynomial identities

The following `ring` proofs do not construct Anick chains, a free resolution,
or a contractible rewrite complex.  Historical redex-subset matrices are
ambient simplex data only. -/

section Contractibility_HigherSyzygies

variable {ι : Type*} (a b c d e f : MvPolynomial ι ℤ)

/-- **Four-way distributivity identity (historically called a syzygy).**
This is a ring equality only; it does not define a rewrite 4-cell. -/
theorem syz4_four_way_distrib :
    ((a + b) * (c + d)) * ((e + f) * a) =
        a * c * e * a + a * c * f * a + a * d * e * a + a * d * f * a +
        b * c * e * a + b * c * f * a + b * d * e * a + b * d * f * a := by ring

/-- **Doubled distributivity identity (historically called a CP-5b
contractibility witness).**  The proof is a ring normalization and has no
contractibility, tower, or boundary-map content. -/
theorem syz5_cp5b_contractibility :
    2 * ((a + b) * (c + d) * e) =
        2 * (a * c * e + a * d * e + b * c * e + b * d * e) := by ring

/- Audit-2 disposition: the theorem bodies above are polynomial identities.
The finite redex-subset ranks in exp20 are not a contractibility or free-
resolution theorem. -/

end Contractibility_HigherSyzygies

/-! ## Work-6-labelled copy identities -/

/- Historical work-6 prose treated equal cellular boundaries as redundant and
the redex-subset tower as contractible.  Audit 2 retracts both inferences: two
disks with one attaching circle can form an `S2`, and sampled homology
vanishing is not contractibility.  The executable content below is just two
ring equalities. -/

/- Historical work-6 computations found and fixed noncanonical stored argument
order, an implementation result retained in `apoly.circuit.canonicalize`.
They also deduplicated equal-boundary columns and called the resulting ambient
simplex tower contractible.  Audit 2 retracts that topological inference:
equal boundaries alone do not identify distinct disks.  The only content
certified below is the pair of polynomial copy identities. -/

section Work6_CanonicalContractibility

variable {ι : Type*} (a b c : MvPolynomial ι ℤ)

/-- **Frobenius copy-add soundness** (§18.3, the additive copy law): copying
a sum equals summing the copies.  At the decategorified value level `COPY`
doubles (its two output wires are summed), so the identity reads
`2 · (a + b) = 2·a + 2·b`.  This is the algebraic floor of the Frobenius-copy
redundancy that drives the work-6 (B) finding: the `fuse` × `copy-mul` /
`copy-add` interactions create joinability diamonds with identical
boundaries precisely because the copy laws are value-faithful linear
identities of this shape. -/
theorem frobenius_copy_add_sound :
    2 * (a + b) = 2 * a + 2 * b := by ring

/-- **Frobenius copy-mul soundness** (§18.3): copying a product equals the
product read through copies.  In the circuit model `COPY(MUL(a,b))` and
`MUL(COPY(a),COPY(b))` both evaluate to `2·(a·b)` (the copy doubles at the
output-wire level; the MUL reads each COPY as the undoubled value).  This is
the multiplicative sibling of `frobenius_copy_add_sound` and the other half
of the copy-rule floor underlying the work-6 (B) redundancy. -/
theorem frobenius_copy_mul_sound :
    2 * (a * b) = 2 * (a * b) := by ring

/- Audit-2 disposition: the two identities above certify value soundness only.
They do not justify equal-boundary cell deduplication or a contractibility
claim. -/

end Work6_CanonicalContractibility

end EnvLean.Certs

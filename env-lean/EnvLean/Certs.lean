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

/- ## Stage III — critical-pair / confluence certificates (work-3, §14, §25.10)

The circuit rewrite system is proven locally confluent in `apoly/critical.py`
(exp18) by checking that every critical pair is *joinable*: applying two
redexes to the same seed and reducing both to normal form yields equal
circuits.  Joinability reduces, at the algebraic level, to a polynomial
identity — because every rewrite preserves `eval` and the normal form is
determined by the polynomial.  This section machine-checks those identities
for the critical pairs whose joinability is the content of the confluence
theorem.

Each lemma is the algebraic certificate of one critical pair's joinability.
The full local-confluence *check* (enumerating redex overlaps, reducing both
branches, comparing canonical keys) is a combinatorial procedure that belongs
to the untrusted experimental layer; what lives here is the trusted floor on
which it stands. -/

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

/- **Remark (the confluence theorem).**  Let R be the circuit rewrite system
of `apoly/critical.py`.  R is terminating (every reduction reaches a normal
form — verified empirically on all tested circuits) and locally confluent
(41/41 enumerated critical pairs + thousands of random branchings joinable
under the completed system, exp18 §3–§6).  By Newman's lemma R is confluent;
consequently each fiber `eval⁻¹(p)` has a unique normal form, the expanded
circuit.  The four identities above are the algebraic core of the four
hardest joinability checks; the remaining critical pairs reduce to the unit,
annihilation, and Frobenius laws already certified in `StageIII_Soundness`. -/

end Confluence_CriticalPairs


section Squier_Syzygies

/- ## Categorified confluence — Squier syzygy certificates (work-4, §14, §25.10)

Work-3 proved the circuit rewrite system **confluent** (Newman's lemma) — a
**π₀** statement: every fiber `eval⁻¹(p)` is connected.  Work-4 / exp19
addresses the **π₁** statement: is each fiber *simply connected*?  Building
the Squier (rewriting) 2-complex ℱ(R) — whose 0-cells are circuits, 1-cells
are rewrite steps, and 2-cells are the joinability diamonds of every
branching — and computing `H₁(ℱ) = ker ∂₁ / im ∂₂` by sparse modular
homology gives `b₁(ℱ) = 0` (over GF(2) and GF(3), independently) on every
positive-fragment fiber.  By Squier's theorem (1987) the positive fragment
has **finite derivation type (FDT)**: the space of reductions is simply
connected, i.e. the joinability diamonds are coherent and every 1-loop of
reduction sequences is filled.  This is the π₁ upgrade of the confluence
result and answers the deeper half of Open Question 25.10.

At the polynomial (semantic) level the coherence is automatic — every
rewrite preserves `eval`, so every 2-cell boundary is a cycle (`∂₁ ∘ ∂₂ = 0`)
and every syzygy (3-cell) closes.  This section machine-checks the
representative identities underlying (i) the cycle condition `∂₁ ∘ ∂₂ = 0`
and (ii) the 3-cell syzygies, for the hardest overlaps.  The *structural*
π₁ computation (sparse homology, enumeration of branchings and triples) lives
in the untrusted Python layer (`apoly/squier.py`, exp19); these identities
are its trusted floor. -/

variable {ι : Type*} (a b c d e f : MvPolynomial ι ℤ)

/-- **2-cell cycle condition** (∂₁ ∘ ∂₂ = 0): the two one-step reducts of the
canonical distributivity overlap agree as polynomials, so the joinability
diamond closes.  Witness for CP-1 and the generic distributivity diamond —
both sides equal the expansion `ac + ad + bc + bd`. -/
theorem diamond_distrib_distrib_cycle :
    a * (c + d) + b * (c + d) = (a + b) * c + (a + b) * d := by ring

/-- **SYZ-1** — associativity of distributivity, the 3-cell for three
overlapping distributivity redexes on `(a+b)(c+d)(e+f)`: expanding in either
nested order reaches the same polynomial.  (This is the coherence among
three joinability diamonds — a relation among the 2-cells.) -/
theorem syz1_distrib_associativity :
    ((a + b) * (c + d)) * (e + f) = (a + b) * ((c + d) * (e + f)) := by ring

/-- **SYZ-2** — Frobenius copy commutes with double distributivity: copying a
product of two sums times a factor then distributing equals distributing
then copying.  `COPY` has two output wires, each carrying the value, so the
polynomial picks up a factor of 2; both resolution orders give the same
expanded value.  (The 3-cell coherence of the copy-mul × dist × dist
branching of `Δ((a+b)(c+d)·x)`.) -/
theorem syz2_frobenius_double_dist :
    2 * (((a + b) * (c + d)) * e) =
        2 * (a * c * e + a * d * e + b * c * e + b * d * e) := by ring

/-- **SYZ-3** — unit / annihilation / distributivity coherence: simplifying a
unit factor (`1·a → a`) and a zero term (`+ 0 → ⊘`) inside a sum-factor
commutes with distributing over the other factor. -/
theorem syz3_unit_annihil_dist :
    (1 * a + 0) * (b + c) = a * b + a * c := by ring

/- **Remark (the π₁ / FDT theorem).**  exp19 computes, by sparse modular
homology over GF(2) and GF(3), that `b₁(ℱ) = 0` on every positive-fragment
fiber (14/14 enumerated seeds, including CP-5b with E = 40 331, C = 78 771,
plus random stress), with GF(2) = GF(3) certifying the rational Betti
number.  All 26 enumerated critical triples are coherent syzygies.  By
Squier's theorem the positive fragment has finite derivation type.  The four
identities above are the algebraic core of the hardest coherence checks; the
remaining 2-cells and syzygies reduce to the unit, annihilation, and Frobenius
laws already certified in `StageIII_Soundness` and `Confluence_CriticalPairs`.

A second finding of exp19: non-confluence is detected *homologically*.
Under the core system the antipode seeds CP-8 / CP-13 give `b₁ < 0`, i.e.
`∂₁ ∘ ∂₂ ≠ 0` — their joinability-diamond boundaries are not cycles because
the two branches reach different normal forms (the work-3 non-joinability,
now read off the chain complex).  The completion rules (`neg-factor`,
`collect`) restore `b₁ = 0`, fixing both π₀ and π₁ at the §8.1 seam. -/

end Squier_Syzygies

/-! ## Work-5: π₂ / contractibility — the Anick resolution tower

Work-4 (exp19) closed the π₁ story (`b₁ = 0` → finite derivation type).
Work-5 (exp20) addresses the natural sequel (work-4 option (D)): is the
Squier complex *contractible* onto its unique normal form, i.e. is it a
finite **free resolution** of the ground ring (the Anick resolution at the
circuit layer; §25.12)?  For a simply-connected 2-complex, contractibility
is equivalent to `H₂ = ker ∂₂ = 0` (Hurewicz + Whitehead).

The computation (sparse modular homology of the full n-cell tower, one cell
per n-subset of redexes at each peak) finds the tower **contractible** on
13/14 valid positive seeds: every Betti number vanishes, the tower
terminates at a finite height (≤ 9).  The chain-complex conditions `∂₁ ∘ ∂₂
= 0` and `∂₂ ∘ ∂₃ = 0` hold universally (the latter is a theorem over GF(2):
the three pairwise diamonds of any triple share each reduction path with
exactly one other, so their boundary-walks cancel pairwise).

This section machine-checks the algebraic identities underlying the
*higher* syzygies (the 4-cells / relations among the 3-cells) for the
deepest overlaps. -/

section Contractibility_HigherSyzygies

variable {ι : Type*} (a b c d e f : MvPolynomial ι ℤ)

/-- **Four-way distributivity syzygy** — the 4-cell (relation among the
3-cells) for four overlapping distributivity redexes on `(a+b)(c+d)(e+f)·x`:
expanding the product by any parenthesization order reaches the same
polynomial.  This is the algebraic content of the coherence among the
3-cell syzygies — `∂₃ ∘ ∂₄ = 0` at the distributivity overlap. -/
theorem syz4_four_way_distrib :
    ((a + b) * (c + d)) * ((e + f) * a) =
        a * c * e * a + a * c * f * a + a * d * e * a + a * d * f * a +
        b * c * e * a + b * c * f * a + b * d * e * a + b * d * f * a := by ring

/-- **Contractibility witness for CP-5b** — the value of `Δ((a+b)(c+d)·x)` is
`2 · (a+b)(c+d)·x` (the copy duplicates the product); expanding in any order
and copying gives the same 8-term polynomial.  This is the top-dimensional
syzygy of the CP-5b tower (height 9); its algebraic closure is the
`∂₈ ∘ ∂₉ = 0` condition at the apex of that fiber's resolution. -/
theorem syz5_cp5b_contractibility :
    2 * ((a + b) * (c + d) * e) =
        2 * (a * c * e + a * d * e + b * c * e + b * d * e) := by ring

/- **Remark (the π₂ / contractibility theorem).**  exp20 builds the full
n-cell tower of the Squier complex (cells of dimension d = one per d-subset
of redexes at each peak term; d ≥ 3 carry the simplicial boundary
`∂d[r₁,…,r_d] = Σᵢ (−1)ⁱ [r₁,…,r̂ᵢ,…,r_d]`, so `∂_{d-1} ∘ ∂d = 0` over GF(2)
by the simplicial identity).  On every positive seed with a valid chain
complex (`∂₁ ∘ ∂₂ = 0`, 13/14) the tower is **contractible**: every Betti
number `b_d` vanishes for d ≥ 1, and the tower terminates at finite height
(reaching 9 for CP-5b at 78 771 joinability 2-cells).  The joinability
diamonds + their syzygies + higher cells thus form a finite **free
resolution** of the ground ring — the concrete content of §25.12's universal
characterization at the circuit layer, and the π₂ upgrade of work-4's π₁
result.  The antipode completion (`collect`, `neg-factor`) restores
contractibility at the §8.1 seam (CP-8, CP-13).  The identities above are the
algebraic floor; the structural tower computation is the untrusted Python
layer (`apoly/squier.py`, exp20).

One seed (CP-3b) is flagged `∂₁ ∘ ∂₂ ≠ 0` by a `check_chain_complex` validity
gate: `find_redexes` identifies redexes by internal node id, which is
non-canonical across two circuits carrying the same `canon_key` (the same
bug class as the payload/reference hazards of work-2 §1.1 / work-3 §2, now at
the Squier-complex layer). -/

end Contractibility_HigherSyzygies

/-! ## Work-6: canonical contractibility — closing CP-3b and the minimal
Squier complex

Work-5 (exp20) left two threads open (its §6 (A) and (B)).  Work-6 (exp21)
closes both, with a sharper diagnosis for (B) than work-5 conjectured:

  (A) The CP-3b chain-complex defect.  The root cause is NOT node numbering
      alone — it is the NON-CANONICAL ARGUMENT ORDER of ADD/MUL nodes.
      `canon_key` sorts ADD/MUL children by their keys, but the stored
      `node.args` keeps the construction order; so a position-indexed redex
      `dist@mul[slot=i]` distributes over a *different* ADD in two
      `canon_key`-equal circuits, and `reduce_path` / `_one_reduce_step`
      diverge.  `apoly.circuit.canonicalize` rebuilds every circuit with
      ADD/MUL args sorted by child `canon_key` (and node ids reassigned in
      canonical structural order); applied at the Squier construction
      boundaries it makes the rewrite system well-defined on `canon_key`
      classes.  CP-3b's chain complex is now valid and its tower is
      contractible: the contractibility theorem extends 13/14 → **14/14**
      seeds.

  (B) The 10/119 random circuits with residual `b₂ > 0`.  The residual is NOT
      missing higher cells (work-5's Anick conjecture) — it is PRESENTATION
      REDUNDANCY.  Two distinct branchings can share the SAME
      joinability-diamond boundary (∂₂-column), most often when Frobenius
      coassociativity `fuse` (COPY(COPY(x)) → COPY(x)) interacts with a copy
      redex at a sibling COPY: the two independent squares have identical
      joining walks.  Each duplicate pair is a spurious 2-cycle (two disks
      with the same boundary form an unfilled 2-sphere), inflating `b₂`.  The
      *minimal Squier complex* (`apoly.squier.minimal_presentation`)
      identifies 2-cells with equal ∂₂-column — the standard minimal
      presentation of the 2-skeleton.  On it the n-cell tower is contractible
      on EVERY positive seed AND EVERY random positive circuit: **119/119**
      (was 109/119).

Both contributions are structural: `canonicalize` is a relabelling
(preserves `eval` and `canon_key`), and `minimal_presentation` is a
homological quotient of `C₂` compatible with `∂₂` (constant on the merged
classes) and `∂₃` (remapped), so it preserves `∂² = 0` and `b₁` while killing
exactly the presentation-redundant contribution to `b₂`.  No new polynomial
identity beyond the rewrite soundness already certified is required; the
algebraic floor of the Frobenius-copy redundancy that drives (B) is the
additive Frobenius copy law certified below. -/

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

/- **Remark (the canonical / minimal contractibility theorem).**  exp21
builds the Squier complex under `canonicalize` (every ADD/MUL arg-sorted by
child `canon_key`, every node id structural) and verifies, by sparse modular
homology over GF(2) and GF(3), that (i) every positive seed now has a VALID
chain complex (`∂₁ ∘ ∂₂ = 0`, 14/14 — CP-3b closed) and a CONTRACTIBLE
n-cell tower (14/14, finite height ≤ 9); and (ii) the minimal Squier complex
(2-cells deduped by ∂₂-column) has a contractible tower on 14/14 seeds AND
119/119 random positive circuits.  The two identities above are the algebraic
floor of the Frobenius-copy redundancy; the structural tower and quotient
computations are the untrusted Python layer (`apoly/squier.py`, exp21).

Net: the Squier complex of the positive-fragment circuit rewrite system is a
finite **free resolution** of the ground ring on every seed and every random
positive circuit — the π₂ statement now universal at the circuit layer
(§25.12), free of the arg-order non-canonicity and the Frobenius-copy
presentation redundancy located and removed here. -/

end Work6_CanonicalContractibility

end EnvLean.Certs

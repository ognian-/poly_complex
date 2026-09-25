# Theory273 — finite detector families and the missing reconstruction maps

Post-blind exact-source/orthogonal-corpus packet. Main accepted the blind freeze
before this reading. Baseline `9818c18f346d2bcf818899c29c0610f5afb654ae`.
Advisory only; `automatic_promotions = 0`. No corpus download or mirror write.

## 1. Source and exact scope

Read the complete mathematical body, lines 499–1010, of the pinned mirror of
Beren Sanders, *The Serre–Grothendieck Finiteness Theorem for the cohomology of
coherent sheaves*, `2609.28945v1`. Source TeX SHA256:
`2d7f797ff5e0a6f931ccd3be3216b07cb8c90662c1c23396a8b2f4782b1dedb8`;
archive SHA256:
`74b81a40f655bf4c9d824d875a1ad63975b3c134b48e5e272f567d1f82ae96ad`.

The source's `thm:main-body` assumes a finite-type separated morphism of
noetherian schemes and equates properness, preservation of pseudo-coherence
by derived pushforward, and detection of pseudo-coherence after **all perfect
twists**. In this receiver pseudo-coherence means bounded-above coherent
cohomology, not bounded amplitude or perfection. The bounded-coherent version
is a separate theorem. All source schemes are quasi-compact and quasi-separated.

The full relevant mechanism was read, not only the theorem statement:
irreducible spectrum fibres and the pseudo-coherent twist producing virtual
smallness; reflection under proper surjective pullback; Chow's lemma;
projective diagonal reconstruction; the perfect-to-pseudo-coherent twist
lemma using an injective cogenerator and uniform t-bound; and the properness
converse using compactification. These remain **source-scoped** foundations.
The paper's unit-observer hostile on the projective line was already used in
Theory272 and is not credited as a new discovery.

Three source slips must not propagate into typed records. At line 929 the last
expression must be `(p_Y)_* internalHom_Y(F(g),I)`, without the extra `f_*`
which is ill-typed on a Y-object. At line 946 the target is `Dps(Y)`, not
`Dps(X)`. At line 1008 the left-boundedness follows from the stated
**bounded-coherent hypothesis**, not from pseudo-coherence alone. These local
repairs leave the displayed argument intact; the original mirror is unchanged.

## 2. Own consequence: one chosen thick generator, not an arbitrary unit

Let f:X→Y be proper between the source's noetherian schemes. Supply a perfect
object g with the actual generation certificate

    thick(g) = Perf(X).

Then, for every A in D_qc(X),

    A is pseudo-coherent  iff  Rf_*(A tensor g) is pseudo-coherent.       (1)

The same equivalence holds with bounded coherent in both places.

**Proof.** Fix A and put
C_A={b in Perf(X): Rf_*(A tensor b) lies in the chosen target subcategory}.
Derived tensor and pushforward are exact and preserve split retracts, and
both target subcategories are thick. Hence C_A is thick. If it contains g,
it is all Perf(X); apply the corresponding source theorem. Conversely,
perfect tensor and proper pushforward preserve the relevant property.
This is a complete local derivation from the pinned theorem, not a claim that
the source states this compressed criterion.

The guard is ordinary **thick generation**, not generation as a thick tensor
ideal. The tensor unit always generates its tensor ideal, but is not a thick
generator on projective space. In particular full support does not supply
this certificate. No algorithm for finding a generator or bounding its
construction length is asserted. The generator is part of the input.

## 3. Own consequence: explicit finite tests on projective bundles

For π:P^n_Y→Y, define

    F_i(A)=Rπ_*(A(-i)),   0≤i≤n,
    d_i=Omega^i_(P^n_Y/Y)(i).

The pinned source diagonal resolution, lines 879–895, gives the finite
construction

    A belongs to thick{ d_i tensor Lπ^*F_i(A) : 0≤i≤n }.                (2)

This is obtained by tensoring the actual resolution of O_Delta with the
first pullback of A and pushing along the second projection. Every tensor,
projection formula and flat base-change map retains its declared direction.
It follows that:

* all F_i(A)=0 implies A=0;
* A is pseudo-coherent iff all F_i(A) are pseudo-coherent;
* A is bounded coherent iff all F_i(A) are bounded coherent.

For the last reverse implication π is flat, so its pullback preserves
bounded coherent complexes, and there are only finitely many terms.
The forward implications use perfect twists and proper pushforward.

The same detection statements hold for a projective bundle
π:P(E)→Y of constant finite rank n+1 over a noetherian base. Indeed choose a
finite Zariski cover trivializing E. Flat restriction identifies the probes
with the preceding ones on every member of the cover. Zero, pseudo-coherence
and bounded coherent cohomology are local; finitely many local bounds give
global bounds. This is a local proof of the detector, not an unverified
assertion of a new global resolution. No base change to arbitrary nonflat
schemes is inserted.

A finite tuple can be packaged as a single observer using
G=direct_sum_(i=0)^n O(-i):

    Rπ_*(A tensor G)=direct_sum_(i=0)^n F_i(A).

Finite direct sum and retract closure preserve the three tests. This does
not make G the tensor unit or imply that G is an absolute thick generator
when the base itself has nontrivial geometry.

## 4. Exact P^2 omission controls: every designated probe matters

Over any field k use the three probes RΓ(A), RΓ(A(-1)), RΓ(A(-2)).
Let B_0=O, B_1=Omega^1(1), and B_2=O(-1). Then

| A | F_0(A) | F_1(A) | F_2(A) |
| --- | --- | --- | --- |
| B_0 | k | 0 | 0 |
| B_1 | 0 | k[-1] | 0 |
| B_2 | 0 | 0 | k[-2] |

Here k[-j] has its sole cohomology in degree j. The required line-bundle
cohomology is RΓ(O)=k, RΓ(O(1))=k^3, RΓ(O(-1))=RΓ(O(-2))=0 and
RΓ(O(-3))=k[-2]; it follows from the integral Čech computation in
[Stacks, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XT).

For the middle row use the actual Euler sequence

    0 → Omega^1(1) → O^3 → O(1) → 0.

The global-section map is the isomorphism sending the standard basis to
the three homogeneous coordinates, so B_1 is acyclic. Twisting by -1 gives
RΓ(Omega^1)=k[-1]; twisting by -2 gives an acyclic complex since both
O(-2)^3 and O(-1) are acyclic. The other rows are the displayed line-bundle
computations. This proof works in arbitrary characteristic.

Thus omitting any **designated member** of this family destroys zero
detection. For a finiteness hostile, take an infinite-dimensional k-vector
space V in degree zero and A_j=B_j tensor_k V. Each A_j is not
pseudo-coherent: B_j has positive rank, and its generic fibre has infinite
dimension. The two unselected probes vanish while the j-th is V[-j], which
is not pseudo-coherent. Tensor with V commutes with these explicit finite
Čech computations. This is not a universal lower bound of three observers:
their direct sum already supplies one packaged observer.

## 5. A stronger hostile: values do not determine the native object

Choose distinct k-rational points p,q in P^2_k. The skyscrapers k(p) and
k(q) are nonisomorphic because their supports differ. Nevertheless, for
every i=0,1,2,

    RΓ(k(p)(-i)) ≅ k ≅ RΓ(k(q)(-i)).

Each fibre of a line bundle at a rational point is one-dimensional, and
the skyscraper has no higher cohomology. Consequently the object-valued
three-probe tuple does **not** classify objects up to isomorphism.
Equation (2) detects zero and finiteness because it uses the full diagonal
construction. Reconstructing A requires the actual maps/extension data
induced by that resolution, or equivalent enhanced action data. Discarding
those maps is a hostile projection even when every observer value is known.

This is the new orthogonal distinction beyond Theory272's two-probe pilot:
finite value detection, compressed generator detection, and native
reconstruction have different input contracts.

## 6. Authority, transfer and remaining debt

The broad properness results stay source-scoped. Equations (1)–(2), the
projective-bundle local extension, the P^2 omission table and the skyscraper
hostile are receiver-local deductions with the proofs above. A finite check
of table bookkeeping does not formalize derived-category foundations.

This is an orthogonal scheme-theoretic result. No solid, perfectoid, Hodge,
categorical-Kähler or discrete-Lie adapter is supplied, and no standing hard
gate is discharged. A portable mechanism contract must request either a
thick-generation certificate or a genuine finite diagonal/reconstruction
diagram; it must not accept full support, an arbitrary unit observer, or
a list of observer values as interchangeable substitutes.

First origin: post-blind exact-source reading followed by the local thick
subcategory argument and independently built P^2 controls. It is not an
answer found by the frozen question-retrieval service. No model training,
atlas/grammar mutation or authority promotion occurred in this lane.

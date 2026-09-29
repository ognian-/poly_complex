# Theory326 — complete incidence moments and an irrational-period cycle

Source: Jihao Liu, *Proof of the tropical Hodge conjecture for tropical abelian
varieties*, 2026-09-22, §§3–7, especially Theorems3.2–3.3 and7.2.
[PDF](https://jihaoliu.org/ai-results/tropical-hodge-conjecture-for-tropical-abelian-varieties-2026-09-22.pdf),
SHA256 `c4889abd05d577438c400546184e97f99e99e6a707519c7be4c952413c8201fa`.
The author's status page labels this an AI-generated, machine-reviewed but
not human-verified or formally verified note. That label is provenance, not
either proof or refutation. The general geometric theorem remains source-scoped
here; the algebra below and explicit cycles are independently reconstructed.

## 1. Endpoint obstruction theorem

Let U be an m-dimensional rational vector space and R a specified finite
Q-subspace of the reals. All vertices lie in the specified R tensor_Q U
(or a single fixed affine translate), not arbitrary real-offset cosets.
For 1<=p<=m use endpoint coefficients Λ^p U.
An allowed segment has displacement su and coefficient u wedge eta, with
s in R, u rational. Quotient finite endpoint chains by these segment boundaries.
Then this quotient is

    E_p = direct sum_{k=0}^{m-p} Λ^k R tensor Λ^{p+k} U.

The endpoint [x] beta maps to exp(D_x) beta, where
D_{s tensor u}(alpha tensor beta)=(s wedge alpha) tensor (u wedge beta).
All products of m-p+1 such operators vanish; any two commute because both
exterior signs reverse. R is NOT being treated as a scalar field. In particular
sqrt(2)^2=2 is not an instruction to identify its exterior generators.

Here is a reconstruction of completeness, not just necessity. Present the
endpoint quotient over Q[R tensor U] by
(T_su-1)(u wedge eta)=0. For each coordinate direction e_i its translation
augmentation ideal a_i squares to zero on this module: polarize the relation
in e_i+e_b, multiply by T_se_i-1, and cancel the terms that already contain
the coefficient direction e_b. A product of m-p+1 coordinate ideals either
repeats an index or meets one of the p coefficient indices, hence vanishes.
The finite logarithm L_x=log T_x is therefore rational-linear in x.
Polarizing L_su(u wedge eta)=0 alternates operator and coefficient U-slots;
commuting the L's then alternates their R-slots too. Consequently

    (s1 wedge ... wedge sk) tensor (u1 wedge ... wedge uk wedge beta)
       |-> L_s1u1 ... L_skuk beta

defines an inverse to the moment map. It is onto because T_x=exp L_x.
Both composites are the identity on spanning decomposables. Thus zero *all*
moments is equivalent to a finite sum of the original segment relations,
and hence to an actual finite segment filling. No field extension or rational
replacement of the offsets is involved. This is an existence proof of finite
fillings, not a general efficient segment-synthesis implementation.

### A new native hostile

For U=Q^3, R=span_Q{1,t}, t=sqrt(2), the chain

    [e1+t e2]e3 - [e1]e3 - [t e2]e3 + [0]e3

has zero total coefficient and zero first moment, but second moment
(1 wedge t) tensor (e1 wedge e2 wedge e3), which is nonzero. Therefore it
cannot bound allowed incident segments. This is a concrete Work2 boundary
obstruction invisible to both the value and first-response observers. It
supplies a typed trigger for higher-response search rather than a generic
request to raise every jet order.

## 2. The original integral period group is retained

For a free period group Γ with marked basis gamma_i, put D_i=D_{gamma_i}.
Its translation Koszul differential uses f_i=exp(D_i)-1=D_i F_i, where
F_i=sum D_i^b/(b+1)!. Each F_i is invertible by a finite nilpotent series.
On the I-component multiply by product_{i in I}F_i. This is a chain isomorphism
from the translation Koszul complex to the D-Koszul complex: deleting i on
either side gives D_i product F_j = (product_{j!=i}F_j) f_i, with the same sign.
It preserves the degree-zero augmentation. The degree-one moment of a
D-cycle is precisely its eigenwave. Conversely an eigenwave-zero degree-zero
chain is already a D-cycle, and applying product F_i^{-1} lifts it. Hence

    image(H_a(Γ;E_p) -> Λ^a(Γ tensor Q) tensor Λ^p U) = ker W_{a,p}.

This statement does not replace Γ by Γ tensor Q as the *acting group*.
For the exact three-dimensional test with columns

    gamma1=e1+t e2,
    gamma2=e2+t(e1+e3),
    gamma3=e3+t e2,

the period determinant is -3. The moment grades have dimensions (3,6,1).
Independent rational row reduction of the translation differential and of
the eigenwave gives matching augmentation-image/kernel dimensions (3,3,0,0)
in degrees0–3. The class gamma1 tensor(e1+e3)+gamma2 tensor2e2+
gamma3 tensor(e1+e3) lifts with quadratic corrections 1/6,0,-1/6.
These ten-dimensional calculations are exact Fraction arithmetic, not evidence
by themselves for the all-dimensional geometric filling theorem.

## 3. Explicit geometry, not just the algebraic lift

Take N=Z^2, t=sqrt(2), and period columns gamma1=(2,t), gamma2=(t,2).
The period matrix is symmetric positive definite, with determinant2, so the
dual-basis homomorphism defines a polarization. Let A=0 and B=(-t,-t)
modulo this *original* period lattice. Three oriented edges from A to B have
lifted displacements and retained primitive tangent coefficients:

| displacement | coefficient | endpoint lift |
|---|---|---|
| -t(e1+e2) | -e1-e2 | B |
| (2-t)e1 | e1 | B+gamma1 |
| (2-t)e2 | e2 | B+gamma2 |

All lengths are positive. Coefficient sum is zero at each vertex, proving
balancing. There are no unwanted interior identifications: the sum of
coordinates of a period is an integer multiple of 2+t; comparisons between
these edges force that integer to be0 or1, and the endpoint cases are the only
possible equalities. Each edge is injective, with rational direction and real
offset. This is a finite straight tropical theta cycle, not a rational
triangulation of the whole torus.

Its displacement/coefficient tensor is

    [[2,t],[t,2]] = gamma1 tensor e1 + gamma2 tensor e2.

Multiplying the vector factor by the inverse period matrix gives the identity
matrix. Thus its COMPLETE marked rational class is exactly the displayed
class, with no lost period factor, cover or factorial. Its eigenwave is zero
because the two mixed wedges cancel. The executable check uses Q(sqrt(2)),
not floating-point matching.

Taking its product with R/Z gives an explicit two-cycle in a three-dimensional
tropical abelian variety. Subdivide the circle into two half-intervals so all
six parallelogram cells are injective. Their tangent planes are rational,
opposite circle faces cancel, and theta-vertex balancing supplies the other
boundary cancellations. Fubini, with the circle orientation fixed, gives class

    (gamma1 wedge gamma3) tensor(e1 wedge e3)
      + (gamma2 wedge gamma3) tensor(e2 wedge e3).

The example has positive integral weights, but the general source theorem
permits rational negative weights. Neither conclusion supplies an algebraic
cycle in a chosen complex degeneration.

## 4. Audit of the remaining geometric mechanism

The source's finite specialization is a signed chain operation, not naive
convex-hull substitution. Its sweeps retain the full coefficient; equality
after contraction by the height covector can hide a horizontal cap residual.
The all-dimensional filling induction must keep that residual and reduce its
ambient dimension. Periodic refinement then retains cell occurrences,
primitive tangent lattices and all marked periods. Finally Euler–Stokes gives
I_q=(1/q)kappa I_{q-1}; kappa^r=r!(-1)^{r(r-1)/2}Λ^r j. The factorial cancels
and the prescribed sign recovers the original class, not merely its multiple.

Those are reviewed source mechanisms. This campaign implements the full finite
moment/Koszul algebra and the two explicit geometric examples; it does **not**
implement a general all-dimensional polyhedral filling/refinement compiler.
Arbitrary real offsets would also require an oracle for exact rational
relations/comparisons; our algebraic-offset pilots have no such hidden oracle.

## 5. Framework consequence and hard boundary

Poly and Work2 gain a complete endpoint-filling obstruction. Object-per-
dimension gains interacting moment/incidence/period degrees and explicit law
transport, not merely rank labels. Fold must retain the full marked tensor
and higher moments. RDIC supplies real-offset geometry here, not fractional
chain degree or an unprovided von Neumann module. EML can evaluate local
algebraic parameters but does not produce the geometric filling automatically.

Classical Hodge still requires a comparison to a specified degeneration and a
native algebraic lift of its tropical representative, including its phase/log,
deformation and rational-cycle data. The source closes one tropical
nonrepresentability route if its global theorem is accepted; it neither proves
nor refutes the classical conjecture. This distinction is preserved in every
executable packet and atlas connection.

Evidence: `theory326-tropical-evidence.json`; implementation and exact tests:
`apoly/theory326_tropical.py`, `apoly/test_theory326_tropical.py`.

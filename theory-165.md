# Theory 165 -- Equivariant local descent and arithmetic dynamics

Status: **scoped campaign complete, Works 9381--9500**.

Theory 165 starts from the native maps of Theory 164.  It asks whether their
finite discoveries extend coherently in families: from two colour examples to
arbitrary Young subgroups, from two affine rank charts to triple-overlap
nonlinear descent, from a nodal quotient analogy to an explicit local
specialization model, and from a spherical link to affine translations and a
first Hecke action.

The campaign also subjects the prime-factorization complex to its sharpest
test so far.  It will construct the algebraic finite-support dynamics already
licensed by multiplication correspondences and energy \(\log n\), then record
exactly which completion, KMS, cancellation, and bit-complexity ingredients
remain absent.  This is a gateway experiment, not a pre-announced
Bost--Connes system, prime asymptotic theorem, or factorization algorithm.

Search remains a source of candidates.  Signed boundaries, family theorems,
specialization maps, analytic claims, and algorithmic claims require their
own checkers.

> **Freeze evidence, not ontology.**

## Theorem spine

Let (e=(e_1,\ldots,e_r)), let (O_e) be the set of labelled prime
occurrences, and let (G_e=\prod_iS_{e_i}).  The order-complex map from
proper occurrence flags to proper exponent flags is the orbit map for
(G_e).  If (a) is an exponent flag and (H_a) is the product of symmetric
groups on all colour increments of (a), then in every degree

\[
K_k=\ker(\pi_k)\cong
\bigoplus_{a}\ker\bigl(\mathbb Q[G_e/H_a]\to\mathbb Q\bigr).
\]

Young's rule computes its product-Specht multiplicities.  If (e) is
squarefree, the kernel is zero.  If an exponent repeats, kernel homology is
the restricted product-sign line in degree (\Omega(e)-2), and every other
rational isotypic sector is acyclic.  This statement is characteristic zero;
it does not supply modular splitting.

On the four-point common overlap of the charts

\[
x=t,\qquad y=\frac{t}{t+1},\qquad z=\frac1t,
\]

the full three-chart bounded Čech complex has (H^1)-dimensions
(6,3,0,0) in polynomial budgets (0,1,2,3).  Its coordinate, Jacobian,
and Hessian transition cocycles are exact.  The pullback of (x^2) has the
same edge weights (3,5,7) in every chart, while the naively repeated
formulas (y^2,z^2) do not.  The finite denominator wall is supported at
(2,3,5).

For the local nodal family (xy=t), the generic fibre's core loop, the
relative interval class, and the signed normalization difference form a
commuting rank-one variation packet.  The special fibre is locally
contractible, node pushforward kills the branch difference, branch swap acts
by sign, and local monodromy on the vanishing line is the identity.  This is
not a derived nearby-cycle equivalence or a global monodromy theorem.

Normalized affine permutations of period three give the thin affine
(A_2) apartment.  Its simple reflections satisfy the Coxeter relations,
the radius-(r) sphere has (3r) alcoves in the tested range, coroot
translations have trivial finite Weyl part, and the occurrence complex is
the finite Weyl link.  The regular Hecke operators satisfy

\[
T_s^2=(q-1)T_s+q,
\qquad T_sT_tT_s=T_tT_sT_t,
\]

for the tested parameters.  This constructs neither thickness nor Satake or
Langlands equivalence.

Scanning all 4,783 higher cells in the Theory 164 atlas root finds exactly 38
whose complete canonical endpoint matrix has a unique primitive
full-support unit kernel.  Their signed sidecars form a 227-cell chart with
boundary ranks (70,38), square-zero boundary, and sparse Hodge ranks
(70,108,38).  The remaining cells split into 1,543 no-cycle, 87 partial or
ambiguous-kernel, 62 missing-endpoint, and 3,053 out-of-cardinality cases.

On the algebraic finite-support integer carrier, multiplication shifts,
formal logarithmic energy, and cyclotomic phases satisfy the semigroup,
commutator, and covariance laws.  Exact finite partition and Möbius
supertraces coexist with coefficientwise Dirichlet inversion, and the
factor-complex superdimension is its Möbius value.  This is a finite
Bost--Connes-adjacent gateway.  Its explicit cutoff is exponential in input
bit length and its factor charts presuppose divisor access, so it is not an
efficient factorization algorithm; no analytic prime asymptotic follows.

## Assurance

The campaign has 120 exact receipts and 120 single-Work commits.  A separate
standard-library reconstruction passes 202,321 checks.  A warning-free Lean
shadow contains 68 theorems, including 20 scope stops.  Three prospectively
frozen native masks—occurrence multiplicity, Chow degree, and Chow branch—
all have causal recovery vector ((0,0,1,1)) across V3-only,
static-spectral, active-recomputation, and full-adaptive modes.  Search copied
no canonical payload and promoted no claim.

The append-only grammar root is
`atlas-deltas/theory165/grammar-manifest.json`; the atlas root is
`atlas-deltas/theory165/atlas/manifest.json`.  All result routes,
alternatives, negatives, receipts, and open horns remain searchable.

See the [campaign synthesis](theory165-equivariant-descent-dynamics-synthesis.md)
and [successor frontier](theory165-successor-frontier.md).

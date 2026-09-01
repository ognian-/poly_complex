# Work 670 — Residual-transfer representation theorem and independent review

Status: complete. Date: 2026-09-01.

The campaign reaches a sharper answer to the question posed in Work 657:

> Residual transfer is universal for equivariant linear maps in a declared
> permutation-linear category. Its kernel is orbital, regular convolution is
> a special case, and correspondence, derived, and profinite versions are
> exact typed lifts. Spectral, quadratic, analytic, and dynamical structures
> are enrichments rather than consequences.

## Candidate-free substrate

Before asking for that relation, the census sealed 23 typed families and
2,531 literal panels from Works 658–669. It records only archive hashes,
JSON keys, cardinalities, and literal-record digests. It contains no route,
score, target property, cross-family signature, or historical replay.

The subsequent property query asked whether a route has all six features:

1. a declared typed domain;
2. representation of every equivariant linear map in that domain;
3. recoverable kernel or quotient coordinates;
4. preserved composition;
5. preserved identity; and
6. an explicit extension boundary.

Nine of thirteen routes qualify. This is not a ranking. The nonqualifying
routes are useful enrichments: groupoid equivalence preserves a Morita class
rather than literal coordinates; the Weil package selects distinguished
operators rather than every endomorphism; logarithmic EML still has an
infinite completion problem; and a finite dynamic supplies one declared
operator rather than an operator classification.

## The finite orbital representation theorem

Let $H$ be finite, let $X,Y$ be finite $H$-sets, and let $R$ be a
commutative ring. In the point bases, an $R$-linear map

\[
T:R[X]\longrightarrow R[Y]
\]

is a kernel $K(y,x)$. It is $H$-equivariant exactly when

\[
K(hy,hx)=K(y,x).
\]

Consequently

\[
\boxed{
\operatorname{Hom}_H(R[X],R[Y])
\cong R^{H\backslash(Y\times X)}.}
\tag{70.1}
\]

The isomorphism is canonical: the indicator kernels of the diagonal
orbitals form the basis. For $X=Y$, matrix composition becomes an integral
orbital convolution algebra. For distinct $X,Y,Z$, it gives the composition
law of an orbital-kernel category.

This one statement reorganizes several formerly separate discoveries:

- when $X$ is a regular $H$-torsor, an orbital is determined by the relative
  difference, recovering $R[H]^{\mathrm{op}}$;
- without a basepoint, the same algebra is intrinsically
  $R[\operatorname{Aut}_H(X)]$;
- for the $X_A$ affine envelope, translation cancels and the orbitals are
  precisely the unit orbits of relative differences, giving
  $\mathbb C[Q]^U$;
- for a root cover, deck monodromy is regular, so its branch transfer algebra
  is again convolution;
- scalar Fourier characters are enough in the abelian regular case, while
  nonabelian regular kernels require full matrix blocks.

Thus the residual transfer theorem is not just the group-algebra identity
repeated in examples. The group-algebra identity is the free-transitive
corner of the orbital theorem.

## Correspondence presentation

An $H$-equivariant weighted correspondence from $X$ to $Y$ linearizes to an
orbital kernel. Conversely, every orbital kernel has an equivariant normal
span: take one witness over each nonzero pair and let $H$ act diagonally.
Two spans have the same operator exactly when they have the same total weight
over every $(y,x)$. Hence

\[
\boxed{
\frac{\{H\text{-equivariant finite weighted spans}\}}
{\text{equal fibrewise total weights}}
\simeq
\operatorname{Hom}_H(R[X],R[Y]).}
\tag{70.2}
\]

Fibre-product composition is matrix/orbital composition. The fold is finite
pushforward, cartesian base change is Beck–Chevalley, and closing an
endocorrespondence turns its nested path fold into a trace. Operator
semantics is therefore a quotient of witness geometry, not a replacement
for it: provenance survives only on the correspondence side.

## Object per dimension becomes orbital-derived

Let $C_\bullet$ be a bounded complex of finite permutation modules
$R[X_n]$ with equivariant differential. Equation (70.1) applies in every
bidegree:

\[
\operatorname{End}_H^r(C)
\cong
\prod_n R^{H\backslash(X_{n+r}\times X_n)}.
\]

The endomorphism differential

\[
\delta\phi=d\phi-(-1)^r\phi d
\]

turns this into an **orbital-kernel dg algebra**. Therefore

\[
\boxed{
H^0\operatorname{End}_H^\bullet(C)
=\frac{\{\text{orbital chain transfers}\}}
{\text{orbital chain homotopy}}.}
\tag{70.3}
\]

This is the campaign's strongest object-per-dimension result so far. Each
degree has its own residual object and orbital kernel space; the differential
is the compatibility between adjacent dimensions; degree-one kernels are
homotopy witnesses; and their boundary is computed by the dg differential.
The regular convolution equalizer of Work 666 is the free-transitive special
case. Integral transfers remain natural under coefficient reduction and the
Bockstein.

## Profinite and groupoid strata

Two extensions preserve universality in different senses:

- for a profinite regular group acting on locally constant observables,
  every equivariant operator is a compatible inverse system of finite
  kernels, so the algebra is the cylinder completion
  $\varprojlim R[G_n]^{\mathrm{op}}$;
- for a finite groupoid, presentation change generally changes the literal
  matrix algebra, while the block $M_n(R[H])$ retains the isotropy algebra
  up to Morita equivalence.

These are not competing formulations. One changes scale by an inverse
limit; the other changes presentation by categorical equivalence.
Positivity, norm completion, and groupoid mass remain separately typed.

## Arithmetic, EML, path, and factorization consequences

The source-selected overlays now have precise positions:

- a discriminant pairing and quadratic refinement identify the dual and add
  the finite Weil operators $S,T$;
- quadratic convolution is Fourier-conjugate to the inverse phase, so the
  earlier action, spectrum, and transfer are one representation package;
- that package factors through the Gram/discriminant object and therefore
  cannot resolve embeddings in a fixed Gram fibre;
- root monodromy supplies a canonical regular deck action, while a bare EML
  tree does not;
- logarithmic EML values, positive jets, and outer-exponential descent are
  distinct observers of the infinite deck torsor;
- a declared finite transition correspondence yields exact path powers,
  traces, and the formal dynamical zeta identity, but not an external Ruelle
  or Lorenz system.

This separates two often-confused notions:

\[
\boxed{
\text{representation universality}
\ne
\text{source selection of a preferred transfer}.}
\tag{70.4}
\]

The first classifies all allowed equivariant linear maps. The second asks
which one, if any, is distinguished by geometry, arithmetic, branching, or
dynamics.

## Reflective search and adversarial boundary

The reflective layer contains 35 proved constructors and 19 promoted typed
routes. Eight further edges remain candidate-only under eight distinct
external checkers:

1. the complete topological $X_A$ self-equivalence action;
2. arithmetic correspondences giving a genuine Hecke algebra;
3. an ETP source duality and quadratic refinement;
4. an operator completion of the infinite logarithm torsor;
5. analytic or oscillatory path-integral completion;
6. a natural hyperbolic/Ruelle/Lorenz realization;
7. a provenance-faithful categorified linearization; and
8. a classification of nonlinear natural equivariant operators.

None occurs in a promotion. Search has made their consequences visible; it
has not certified them.

The theorem is packaged as 32 scoped parts. Each survived scope erasure,
mechanism erasure, source substitution, converse inflation, and two frozen
control attacks: 192 of 192 rejections. Every forbidden extension has a
positive reopening trigger.

## Independent reconstruction

The clean-room checker uses only the Python standard library. It imports no
project package, reads no campaign evidence, runs no subprocess or historical
Work, and performs no network access. Its 79 checks independently reconstruct
rectangular orbital Hom spaces, orbital composition, regular and torsor
specializations, weighted-span collisions, abelian Fourier panels, the
nonabelian scalar-rank obstruction, groupoid Morita controls, profinite
bonds, the derived equalizer, the $X_A$ orbital algebra, a rank-two finite
Weil panel, root/log branch controls, and exact finite zeta series.

The certificates are:

- [`apoly/residual_transfer_representation_census.py`](apoly/residual_transfer_representation_census.py)
  and [`evidence/residual-transfer-representation-census-v1.json`](evidence/residual-transfer-representation-census-v1.json);
- [`apoly/residual_transfer_representation_review.py`](apoly/residual_transfer_representation_review.py)
  and [`evidence/residual-transfer-representation-review-v1.json`](evidence/residual-transfer-representation-review-v1.json);
- [`apoly/residual_transfer_representation_cleanroom.py`](apoly/residual_transfer_representation_cleanroom.py)
  and [`evidence/residual-transfer-representation-cleanroom-v1.json`](evidence/residual-transfer-representation-cleanroom-v1.json).

The finite equivariant-kernel description is compatible with the established
homogeneous-space kernel viewpoint in
[Cohen–Geiger–Weiler](https://arxiv.org/abs/1811.02017). Weighted spans and
groupoid linearization are adjacent to
[Baez–Hoffnung–Walker](https://arxiv.org/abs/0908.4305), while groupoid
presentation invariance is correctly retained at the Morita level described
by [Clark–Sims](https://arxiv.org/abs/1311.3701).

> **Freeze evidence, not ontology.**

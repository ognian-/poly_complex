# Theory301 corpus — forward producers and addressed-observer guards

Advisory source-scoped packet; 2026-09-28. `automatic_promotions=0`.
Baseline: completed Theory300 closure `c065ac3cb`. The blind packet was frozen
before this lane and remains unchanged (hashes in the companion JSON).
The Theory301 plan was read only afterward. No corpus file was modified,
downloaded, extracted to disk, or managed by this lane.

## 1. Forward join: the cited source and the original paper

The mirrored `2609.27301/source/sections/s03.tex`, lines237–261, defines
concatenation of characters and gives a forward formula for the primitive
class of the geometric join. Its bibliography identifies
`franco2023periods` as Jorge Duque Franco and Roberto Villaflor Loyola,
*Periods of join algebraic cycles*, arXiv2312.17222. That source was not found
in the mirror. A read-only browser check examined official versions2 and4;
version4 is the primary version for this receipt.

The original theorem uses smooth same-degree hypersurfaces in disjoint
coordinate blocks, half-dimensional Chow cycles, and a decomposable ambient
equation. The associated residue polynomial of the join is the product of
the factor polynomials in the ambient Jacobian ring. The cycles and their
join are not required to be smooth. Zero-dimensional factors are explicit:
Example5.1 realizes linear cycles by joining points on binary Fermat
hypersurfaces. See [version4, Theorem1.2 and Example5.1](https://arxiv.org/html/2312.17222v4).

This supports forward support multiplication, with native input cycles and
the indicated geometric receiver. It does not produce a factor cycle from a
tensor decomposition alone. The source-normalized formula is not an absolute
coefficient calibration in the repository's Betti basis.

There is a normalization boundary worth retaining. The join article defines
its associated polynomial with a dimension-dependent signed residue
prefactor; the mirrored CI theorem below uses an interleaved Jacobian
determinant and a different displayed prefactor. Naively identifying these
polynomials obscures an overall sign. This lane does not settle that
convention translation or import an absolute scalar. Nonzero support
multiplication is unaffected; a direct CI calculation with a fixed order
avoids the translation entirely.

## 2. Complete-intersection residue theorem, including singular cycles

The mirror supplies `1812.03964v5`, *Periods of Complete Intersection
Algebraic Cycles*, Roberto Villaflor Loyola. Its archive was read by streaming
members, without extraction or mirror writes. `intro.tex`, Theorems labelled
`cycleclass` and `15.5.2018.2`, require:

- a smooth degree-d hypersurface `X={F=0}` in `P^(n+1)`, n even;
- a half-dimensional ambient complete intersection Z;
- its exact homogeneous ideal `I(Z)=(f1,...,f_(n/2+1))`;
- an identity `F=sum_i f_i g_i`, with homogeneous degree-compatible factors.

Writing `m=n/2` and `H=(f1,g1,...,f_(m+1),g_(m+1))`, the stated class is

    [Z] = (deg Z / d) theta^m
          - (m! / d) Res(det Jac(H) Omega / F^(m+1))^(m,m).

The theorem does not assume Z smooth. The introduction explains the
perturbation reduction, and `s3.tex` Proposition `cont` works on the parameter
set where X is smooth and Z remains a complete intersection. Its next
paragraph reduces the proof to a general smooth flag. Thus singularity of a
join is not alone a reason to reject this theorem; failure of the exact
ideal, codimension or regular-sequence hypotheses is.

The period formulation pairs an appropriate-degree polynomial P against the
Jacobian determinant modulo the Jacobian ideal of F, with the Hessian class
fixing the top-degree scalar. It is an actual cycle-class theorem for the
given Z, not a theorem that an arbitrary residue polynomial is algebraic.

### Proposed receiver-local adapter

For native CI factors in disjoint coordinate blocks, assemble their actual
equations and the identities `F_i=sum f_ij g_ij`. The combined ambient
equation is their sum. Before invoking the theorem, prove that the summed
ideal is the exact ideal of the intended join and has the expected
codimension; prime/saturated factor ideals and geometric integrality over C
are a sufficient route, but these are obligations, not consequences of a
matrix computation. With block-ordered coordinates and equations, the
Jacobian determinant is block diagonal and multiplies literally.

In the Fermat Jacobian quotient the variable blocks are independent, so a
nonzero tensor of reduced factor polynomials remains nonzero. The character
support concatenates. This produces a source-clean candidate adapter for
the Hodge agent's explicit seeds. It is conditional on their actual ideal
certificates and coefficients. Short Galois orbits must be projected with
their actual rank; no division of all character counts by phi(d) is licensed.

## 3. Two non-imported shortcuts

The deletion converse at `2609.27301` s03 lines263–276 divides by
`deg(Z intersect Z)` after taking Z to represent one character eigenclass.
For a non-self-dual character alpha, invariance of the intersection pairing
gives `<v_alpha,v_alpha>=alpha(g)^2<v_alpha,v_alpha>`; some g has
`alpha(g)^2 != 1`, hence that self-pairing vanishes. The displayed denominator
is therefore not generally available. This diagnoses that proof step; it
does not refute every possible deletion theorem. No deletion implication is
imported. A repair would need a nonzero dual pairing and an actual
correspondence argument with all variance and coefficient guards.

The earlier character-spanning proof in the same section also writes orbit
count times phi(d). This is not safe for imprimitive characters: in degree8,
`(4,4)` is a zero-dimensional Hodge character fixed by all four units, with
orbit size1. The Fourier-span argument can instead retain actual characters
and actual rational orbit sizes; the free-action count is not imported.

## 4. Orthogonal surprise: addressed target perturbations are not spectral scalars

The read-only metadata search screened eight boundary/spectral/tensor-related
records. Only `2609.19995v1`, Denis S. Grebenkov, *Encounter Propagator for
Multiple Targets: A Dirichlet-to-Neumann Spectral Formalism*, received a
bounded exact-source read. Its native setting is diffusion on a bounded
connected smooth domain, separated smooth target sets and a reflecting
remainder. It writes the target-resolved operator as

    R_p(q1,q2) = (M_p + q1 P1 + q2 P2)^(-1).

For `q1=q2`, the added term is scalar and the passive DtN eigenbasis works.
For independently addressed q1 and q2, the projectors need not commute with
M_p; the target blocks and their off-diagonal coupling must remain visible.
The source gives a block resolvent and switching expansion, with additional
positivity/separation/convergence guards in its analytic setting.

This suggests a typed hostile test, not a theorem transfer: use
`M=[[2,1],[1,2]]`, `P1=diag(1,0)` to see a nonzero commutator. A finite
active-observer constructor must keep the addressed basis and the full
resolvent; diagonalizing the passive operator does not make independent
perturbations scalar. The paper proves no finite-probe inverse geometry
theorem for the repository's triangle family, no numerical stability bound,
and no unknown-incidence reconstruction. Its PDE convergence claims are
not imported. Prefix localization received no source-backed connection from
this bounded metadata slice, so no forced connection was added.

## 5. Disposition and remaining debt

Forward joins and the CI residue theorem are source-verified, scoped inputs
for main adjudication. The block-CI construction is an adapter proposal until
the actual seed/join ideals and nonzero coefficients are checked. Deletion,
free-orbit counting, absolute cross-source normalization, arithmetic descent,
integral/effective cycle realization, unknown-incidence inverse recovery and
PDE-to-finite-model transfer are not imported.

The browser-only join source is version-pinned but not content-hash pinned:
no local source archive exists in the mirror, and this lane does not manage
downloads. A future hash-pinned original-source mirror would improve
archival provenance without changing this source-scoped verdict. All actual
mirrored archives/members read substantively are content-hashed in the JSON.
No atlas/grammar mutation or benchmark promotion occurred.

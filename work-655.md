# Work 655 — Residual-duality theorem, attacks, and clean room

Work 655 promotes 24 scoped theorem parts and matches each with one explicit
forbidden extension and reopening trigger. The central result is a typed
structure theorem, not a claim that every residual object is the same.

## Residual structure ladder

Let a computation or geometric presentation first expose a residual object:
a fibre, quotient groupoid, homology group, discriminant module, inverse
system, or arithmetic observer fibre. Further operations become available
only when their source structures are supplied:

\[
\boxed{
\mathcal R
\xrightarrow{S}
(\mathcal R,S)
\xrightarrow{\text{characters/duality}}
\widehat{(\mathcal R,S)}
\xrightarrow{\text{correspondence}}
T
\xrightarrow{\mu,\operatorname{tr}}
I.}
\tag{RD}
\]

Here \(S\) may be a perfect pairing, quadratic refinement, diagonal affine
action, algebraic presentation, primitive normal, marked transition kernel,
or compatible measure. None follows from the cardinality or abstract group
type of \(\mathcal R\).

The campaign finds two complete but complementary transfer spines:

\[
\begin{aligned}
L&\to(A_L,b_L,q_L)\to w_L\to\widehat w_L\to T_L,\\
\{C_{p^j}\}_j&\to(\mathbb Z_p,\mu)\to
\widehat{C_{p^j}}\to A_{p^j}\to\operatorname{tr}(A_{p^j}^k).
\end{aligned}
\]

The lattice spine supplies intrinsic self-duality and a canonical
nonconstant action. The profinite spine supplies compatible measure and
limit integration. They meet at character-diagonalized, source-derived
transfer; their objects are not identified.

## Promoted sectors

The 24 parts establish:

- the finite action-groupoid calculus of components, inertia, Burnside
  counting, function descent, and inverse-inertia mass;
- integral ETP coefficient change, the Bockstein, and the universal
  coefficient extension, while preserving the distinction between equal
  Ext/Tor orders and typed identifications;
- the affine \(X_A\) no-go for absolute point observers together with the
  positive relative-pair observer obtained by translation cancellation;
- lattice discriminant groups, perfect pairings, quadratic refinements,
  intrinsic nonconstant weights, and the complete-square Fourier law;
- actual algebraic inertia and the relative cotangent complex for weighted
  monomial quotients, yielding tame divisors and a distinct wild derived
  stratum;
- a conditional arithmetic reflection theorem: on primitive rank-two
  sublattices of \(\mathbb Z^3\) with
  \(\operatorname{Aut}(G)=\{\pm I\}\), Gram plus the signed primitive normal
  orbit classifies the marked embedding;
- normalized Haar cylinder integration on \(\mathbb Z_p\), continuous
  character orthogonality, natural marked transfer, periodic trace formulas,
  and normalized unitary quadratic transfer.

The coefficient argument is the ordinary integral Bockstein/UCT construction
([Stacks Project, Bockstein](https://stacks.math.columbia.edu/tag/0F7N)). The
discriminant-form sector is grounded in the classical integral-lattice
construction ([Nikulin](https://doi.org/10.1070/IM1980v014n01ABEH001060))
and finite quadratic-module Fourier theory
([Strömberg](https://arxiv.org/abs/1108.0202)). The cotangent claims use a
presented algebraic map, in the sense of the cotangent-complex deformation
formalism ([Stacks Project](https://stacks.math.columbia.edu/tag/08SM)); a
finite orbit table alone is not enough.

## Adversarial review

Every theorem part survives six attacks:

1. scope erasure;
2. proof-mechanism erasure;
3. source substitution;
4. converse inflation;
5. a first independent exact control;
6. a second independent exact control.

All \(24\times6=144\) attacks pass. The attacks preserve six constructive
reopenings: ETP source duality, the complete \(X_A\) action, a cross-lineage
algebraic moduli realization, broader arithmetic reflection, analytic path
integration, and external Ruelle/Lorenz-style dynamics. Ruelle's classical
transfer/zeta connection motivates the last frontier
([Ruelle](https://arxiv.org/abs/math/9404235)); the finite trace theorem does
not claim those analytic or hyperbolic hypotheses.

## Independent reconstruction

The clean-room checker imports no campaign module and executes no historical
Work. Standard-library arithmetic independently regenerates all 31,430
current literal records and checks 42 headline claims:

~~~text
finite affine actions                           546
integral ETP / coefficient records        1,226 / 13,486
XA affine panels                                135
discriminant / quadratic panels             120 / 120
algebraic quotient panels                       112
integral 2x3 matrices                         15,024
profinite bonds / characters                 20 / 425
trace / tower / quadratic-transfer records  88 / 8 / 120
total                                         31,430
~~~

It independently recovers the 1,440 nonzero Bocksteins, 592 torsion-\(H_2\)
complexes, 91 affine order splits, 120 flat quadratic Fourier panels, the
82/30 tame/wild cotangent split, all 1,920 matrices on the primitive rigid
locus with zero reflector collisions, 415 nontrivial profinite characters,
and the 8,752 closed-path trace total.

The certificates are:

- [`apoly/residual_duality_theorem.py`](apoly/residual_duality_theorem.py)
  and [`evidence/residual-duality-theorem-v1.json`](evidence/residual-duality-theorem-v1.json);
- [`apoly/residual_duality_attacks.py`](apoly/residual_duality_attacks.py)
  and [`evidence/residual-duality-attacks-v1.json`](evidence/residual-duality-attacks-v1.json);
- [`apoly/residual_duality_cleanroom.py`](apoly/residual_duality_cleanroom.py)
  and [`evidence/residual-duality-cleanroom-v1.json`](evidence/residual-duality-cleanroom-v1.json).

> **Freeze evidence, not ontology.**

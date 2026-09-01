# Work 637 — Property-only secondary-fibre tournament

Work 637 is the first campaign stage allowed to ask cross-family questions.
It loads the sealed Work 636 census, applies stated mathematical properties,
and uses lexicographic order only after a property class has qualified.

The primary outcome is not a common cardinality or universal group.  It is a
common sequence of constructions:

\[
\boxed{
\text{fine object}
\xrightarrow{\text{loss}}
\text{coarse object},\qquad
\text{computed fibre}
\xrightarrow{/\text{ symmetry}}
\text{descent groupoid}.}
\tag{IT.1}
\]

Secondary information is precisely information that does not factor through
the coarse map but is well-defined after the relevant symmetry quotient.

## Six property-selected witnesses

The tournament independently recovered the Work 631 ETP coherence pair: the
same nonzero (d_2=(0\;1)), cell ranks, operation graph, and two raw fillers,
but

\[
 d_3=0\quad\Rightarrow\quad H_2\cong\mathbb F_2,
\qquad
 d_3=(1,0)^{\mathsf T}\quad\Rightarrow\quad H_2=0.
\]

Its first EML jet collision is equally spare: over (\mathbb F_2), the zero
polynomial and (x^4) have the same zero-jet at the origin.  That fibre has
order (16).

The first Gram split is

\[
 (-3,0,0),\qquad(-2,-2,-1),
\]

again selected only by equal norm and unequal integral orbit/gcd.  A new
feature emerges from the same pair: their signed-permutation stabilizers have
orders (8) and (2).  Hence one real norm stratum contains arithmetic
groupoid points with different inertia.

The matching CRT property selects the two-component strata

\[
 (\text{achiral},\text{achiral})
 \quad\text{and}\quad
 (\text{chiral},\text{chiral}).
\]

The former has diagonal stabilizer order (2) and fibre degree (1); the
latter has trivial stabilizer and fibre degree (2).  This is the first exact
cross-lineage evidence that the CRT branch law and arithmetic metric strata
share an inertia mechanism.

Finally, the first (X_A) property witness is (N=2,a=0): certified cell
pinches reduce the raw eight-element Gamma lift torsor to a four-element
residual torsor.

## The five qualified relations

### 1. Loss–fibre–descent is the primary schema

Every participating adapter supplies all five required pieces: an explicit
map, a computed fibre, a certified symmetry or groupoid, a preservation/loss
law, and a counterexample to an unjustified converse.

- (X_A): attaching lift (\to) Hurewicz/cellular boundary; cell pinches
  reduce (\Gamma(M_A)^d) to (Q_A^{\mathrm{pinch}}).
- ETP: filler (\to) proof boundary (\to) operation graph; cycles and higher
  boundaries leave an (H_2)-torsor.
- EML: branch or polynomial (\to) invariant outer output or finite jet;
  deck and coefficient kernels are different fibres.
- Metric/factorization: integral realization (\to) real Gram geometry;
  arithmetic orbit and Fitting data refine the metric fibre.
- CRT/fold: global orientation (\to) local signed orientations; residual
  signs and stabilizers measure failed synchronization.

This is a typed schema, not an isomorphism between its fibres.

### 2. The derived-incidence triad

Three lineages map explicitly into chain-complex homology:

\[
\begin{array}{c|c|c}
X_A & \operatorname{Hom}(C_3,K)\to\operatorname{Hom}(H_3,K)
    & H^1=\operatorname{coker}\cong\operatorname{Ext}^1(B_2,K)\\
ETP & C_3\to C_2\to C_1 & H_2=\ker d_2/\operatorname{im}d_3\\
EML\text{ jets} & P_{\le4}\to J^r & H_1=\ker(j^r)
\end{array}
\tag{IT.2}
\]

Object-per-dimension has therefore gained a concrete role: the dimension and
variance of incidence determine where the residual group appears.  The
objects are related by the homology construction, not by erasing their
degrees, rings, or covariance.

### 3. Inertia controls branch strata

CRT and integral Gram quotients share the exact orbit--stabilizer mechanism.
This promotes *groupoid inertia* as a common relation.  It still does not
promote an algebraic ramification divisor.

### 4. Finite character descent

Finite residual torsors in (X_A), ETP, EML jets, and chiral CRT strata all
admit the Work 635 Fourier calculus, compatible with nested fold pushforward.
This relation is exact but conditional as a discovery tool: current (X_A)
and ETP semantics supply uniform weights only.  Their nontrivial character
sectors therefore cancel even when the fibre itself is nontrivial.

### 5. Metric/factorization refinement

Real Gram data are strictly coarser than arithmetic orbit and Fitting data.
The post-charter (2\times3) panel is used only now, after selection, as the
external nonclassification control: equal Gram and equal maximal-minor gcd
can still leave different integral orbits.

## Three rejected or live claims

The tournament rejects a canonical universal secondary group: chain
homology, cochain Ext, deck torsors, and homogeneous spaces are not one typed
object.  It keeps open—but does not assert—a universal nonconstant action
weight and an algebraic ramification divisor.  Both now have precise triggers:
an externally justified weight in the former case, and an algebraic moduli
map with local multiplicities in the latter.

The executable tournament is
[`apoly/secondary_fibre_intersection_tournament.py`](apoly/secondary_fibre_intersection_tournament.py),
with evidence in
[`evidence/secondary-fibre-intersection-tournament-v1.json`](evidence/secondary-fibre-intersection-tournament-v1.json).

> **Freeze evidence, not ontology.**


# Theory 46 — Orbital kernels and stratified residual-transfer representation

Status: promoted synthesis after Works 657–670. Date: 2026-09-01.

## 1. The question sharpened

Theory 45 established that a residual object does not automatically carry a
pairing, action, measure, or dynamics. The successor campaign asked a more
basic question beneath those enrichments:

> Once a symmetry action and a linear observable category are declared, is
> every equivariant operator representable as residual transfer?

The answer is yes in the finite permutation-linear category, and it has a
canonical form. The universal coordinate is not always a group element or a
character. It is a diagonal orbit—or **orbital**—in a product of source and
target residual objects.

This gives the new central ladder

\[
\boxed{
\text{typed action}
\longrightarrow
\text{orbital kernel}
\longrightarrow
\text{weighted correspondence class}
\longrightarrow
\text{linear transfer}.}
\tag{46.1}
\]

Regular convolution, torsor transfer, the $X_A$ relative algebra, root
monodromy, and degreewise chain transfer are instances of this ladder.
Fourier coordinates, self-duality, Weil phases, measures, and external
dynamics attach as additional typed structures.

## 2. Orbital Hom theorem

Let $H$ be a finite group, let $X,Y$ be finite $H$-sets, and let $R$ be a
commutative ring. The point bases identify an $R$-linear map

\[
T:R[X]\longrightarrow R[Y]
\]

with a kernel $K:Y\times X\to R$. Equivariance is the pointwise condition

\[
K(hy,hx)=K(y,x)
\qquad(h\in H).
\tag{46.2}
\]

Therefore the kernel is uniquely a function on the diagonal orbit set:

\[
\boxed{
\operatorname{Hom}_H(R[X],R[Y])
\cong R^{H\backslash(Y\times X)}.}
\tag{OK-1}
\]

No semisimplicity, field, or character table is needed. The indicator
kernels of the orbitals form a basis over any commutative coefficient ring.

For three finite $H$-sets $X,Y,Z$, composition is

\[
(L\star K)(z,x)=\sum_{y\in Y}L(z,y)K(y,x).
\tag{46.4}
\]

The result is again constant on diagonal $H$-orbits. In orbital indicator
bases, its structure constants are nonnegative integers counting compatible
middle points. Thus finite permutation modules form an **orbital-kernel
category**, and each endomorphism object is an orbital algebra.

The theorem distinguishes point observers from operators. Point invariants
are functions on $H\backslash X$; operator coordinates are functions on
$H\backslash(X\times X)$. A transitive action can therefore have only
constant point observers while retaining a large intrinsic transfer algebra.

## 3. Weighted correspondences present the orbital category

A finite weighted correspondence

\[
X\xleftarrow{p}S\xrightarrow{q}Y,
\qquad w:S\to R
\]

linearizes by

\[
(L_Sf)(y)=\sum_{s:q(s)=y}w(s)f(p(s)).
\tag{46.5}
\]

Its kernel entry is the total weight of the fibre over $(y,x)$. Every finite
matrix has a representative with one witness above each nonzero entry, but
linearization is not faithful: parallel weights add and may cancel.

If $X,Y$ are $H$-sets, require $S,p,q,w$ to be $H$-equivariant, with $R$
carrying the trivial action. Then fibre totals are orbital kernels, and every
orbital kernel has an equivariant normal representative. Hence

\[
\boxed{
\frac{\{H\text{-equivariant finite weighted correspondences}\}}
{\text{equal fibrewise total weights}}
\simeq
\operatorname{Hom}_H(R[X],R[Y]).}
\tag{OK-2}
\]

Fibre-product composition maps to orbital composition. This is the exact
relationship between complex geometry and operator semantics:

- the correspondence retains witness multiplicity, placement, and
  provenance;
- the orbital operator retains only the total coefficient on each symmetry
  class of input-output pairs;
- the quotient is full and compositional but deliberately lossy.

This is the appropriate role for the polyhedral complex: it can carry more
geometry than the represented map, while the transfer algebra records the
linear semantics that survive the quotient.

## 4. Fold, base change, and trace

For a finite map $f:X\to Y$, the additive fold is pushforward:

\[
(f_!a)(y)=\sum_{x:f(x)=y}a(x).
\tag{46.7}
\]

It is functorial under composition. On a cartesian square it satisfies the
finite Beck–Chevalley law; on a merely commutative square it need not. Thus
the topology of incidence controls the legality of moving a fold across a
pullback.

For an endocorrespondence with transfer $T$, iterated fibre products form
paths and pullback to the diagonal closes them. Folding gives

\[
\boxed{
\operatorname{tr}(T^m)
=\sum_{\substack{\text{closed length-}m\\\text{witness paths}}}
\prod\text{edge weights}.}
\tag{F-1}
\]

This identifies nested fold, finite path integration, and periodic trace as
three descriptions of the same finite operation. It does not create a
weight or an analytic measure.

## 5. Regular and torsor specializations

Let $X=H$ with the left regular action. A diagonal orbital in $H\times H$
is determined by relative difference. Equation (OK-1) becomes

\[
\boxed{
\operatorname{End}_H(R[H])\cong R[H]^{\mathrm{op}}.}
\tag{R-1}
\]

The isomorphism sends an operator to its value on the identity basis vector;
equivariance reconstructs the unique convolution kernel.

If $X$ is an unbased left $H$-torsor, the intrinsic statement is

\[
\boxed{
\operatorname{End}_H(R[X])
\cong R[\operatorname{Aut}_H(X)].}
\tag{R-2}
\]

A basepoint identifies the commuting automorphism group with
$H^{\mathrm{op}}$. Changing the basepoint conjugates the coordinate labels
but leaves the algebra unchanged. This is the correct basepoint-free meaning
of a residual group algebra.

For a root cover $y\mapsto y^n$ away from zero, the deck fibre is a
$C_n$-torsor and winding translates its sheets regularly. Its monodromy
commutant is therefore the same convolution algebra. Here the action is
intrinsic because the cover supplies it.

## 6. Spectral charts are not the representation theorem

For finite abelian $H$, Fourier inversion turns every convolution kernel into
a multiplier on the distinct dual group $\widehat H$. The dual is canonical;
an identification $H\cong\widehat H$ is not. It requires a source-supplied
perfect pairing.

For nonabelian groups, scalar irreducible characters see only central
kernels. Full matrix Fourier blocks recover every kernel. The $S_3,D_8,Q_8$
controls explicitly contain scalar collisions resolved by matrix
coordinates.

Thus Fourier analysis is a coordinate change on the regular orbital algebra,
not the source of its universality:

\[
\boxed{
\text{orbital representation}
\quad\text{first},\qquad
\text{spectral decomposition}
\quad\text{when supplied}.}
\tag{46.11}
\]

This order matters for ETP and $X_A$: their residual groups do not inherit
an internal Fourier transform merely from their cardinalities.

## 7. Groupoid stratum

For a finite $H$-action on $X$, characteristic-zero averaging

\[
P_X=|H|^{-1}\sum_{h\in H}\rho(h)
\]

is the idempotent onto invariant functions and has trace $|X/H|$.

The action groupoid carries more. A connected orbit with $n$ objects and
isotropy group $G_x$ has convolution algebra

\[
M_n(R[G_x]).
\tag{46.13}
\]

Changing an equivalent presentation may change $n$ and hence the literal
algebra. The stable object is its Morita class, with one isotropy group
algebra per component. Groupoid mass

\[
\sum_{[x]}|G_x|^{-1}=|X|/|H|
\]

is a separate inverse-inertia fold, not the trace of the invariant
projector. Orbital operator invariance and groupoid Morita invariance are
therefore adjacent but different categorical levels.

## 8. Profinite cylinder lift

Let $G=\varprojlim G_n$ be profinite and let

\[
C_{\mathrm{lc}}(G)=\varinjlim\operatorname{Fun}(G_n,R)
\]

be its locally constant observables. A translation-equivariant operator
preserves each finite-level subspace, hence has a unique finite kernel
$\nu_n$. These kernels satisfy quotient pushforward compatibility, and the
converse construction is well defined. Therefore

\[
\boxed{
\operatorname{End}_G(C_{\mathrm{lc}}(G))
\cong\varprojlim_n R[G_n]^{\mathrm{op}}.}
\tag{P-1}
\]

Continuous characters and their multipliers stabilize at finite levels.
This is exact universality on cylinder observables. Positivity upgrades a
kernel family toward a measure; variation bounds and topology are still
needed for $C(G)$, $L^2(G)$, arbitrary Fourier multipliers, or oscillatory
limits.

## 9. Orbital-derived object per dimension

Let $C_\bullet$ be a bounded chain complex of finite permutation modules
$R[X_n]$, with $H$-equivariant differential. Its graded equivariant
endomorphisms are

\[
\operatorname{End}_H^r(C)
=\prod_n\operatorname{Hom}_H(R[X_n],R[X_{n+r}]).
\]

By (OK-1), this is canonically

\[
\boxed{
\operatorname{End}_H^r(C)
\cong
\prod_n R^{H\backslash(X_{n+r}\times X_n)}.}
\tag{D-1}
\]

The usual differential

\[
\delta\phi=d\phi-(-1)^r\phi d
\tag{46.18}
\]

makes these orbital kernels into a dg algebra. Degree-zero cycles are chain
transfers; degree-zero boundaries are chain homotopies:

\[
\boxed{
H^0\operatorname{End}_H^\bullet(C)
=\frac{\{H\text{-equivariant chain transfers}\}}
{\{H\text{-equivariant chain homotopies}\}}.}
\tag{D-2}
\]

When each $X_n$ is regular, every bidegree kernel is a group kernel and the
cycle equation is the convolution equalizer of Work 666. For arbitrary
permutation cells, relative difference is replaced by the appropriate
cross-degree orbital.

This is the mature object-per-dimension law:

- objects in dimension $n$ carry $R[X_n]$ and their orbital coordinates;
- incidence maps are degree-minus-one transfer kernels;
- an allowed operation is a dg cycle, not an unrelated operator in each
  dimension;
- a one-degree-higher kernel witnesses homotopy between operations;
- coefficient change carries transfers into the Bockstein sequence by
  naturality.

For ETP this makes proof degrees and coefficient transport native. It still
does not supply a Poincare pairing or quadratic refinement. For the main
poly line it turns cellular incidence and symmetry-compatible operations
into one endomorphism object. For the Work2 topology line it gives higher
cells a precise role as transfer homotopies and coherences.

## 10. The $X_A$ line becomes an orbital algebra

For the proved affine envelope $Q\rtimes U$ acting on the $X_A$ residual
torsor $Q$, diagonal translation cancels:

\[
(y+c)-(x+c)=y-x.
\]

Units act on the remaining difference. Hence

\[
\boxed{
\operatorname{End}_{Q\rtimes U}(\mathbb C[Q])
\cong\mathbb C[Q]^U.}
\tag{XA-1}
\]

The signed-square difference classes previously found by direct search are
exactly its orbital basis. In the bounded panel, absolute point-invariant
ranks total 135 while orbital ranks total 845. The additive-order observer
is a 615-dimensional coarsening and is strictly refined in 91 panels.

This is a substantial positive consequence of the earlier transitivity
no-go. The absence of a nonconstant point invariant does not imply absence
of structure; it points toward relation- and operator-valued invariants.
The algebra is conservative for the affine envelope, but the complete
topological self-equivalence action is still required to identify the full
topological commutant.

## 11. Arithmetic transfer becomes a finite Weil package

For a finite discriminant quadratic module $(A,b,q)$, define

\[
(Sf)(x)=|A|^{-1/2}\sum_y e^{-2\pi i b(x,y)}f(y),
\qquad
(Tf)(x)=e^{\pi i q(x)}f(x).
\]

The certified even rank-two lattice sources satisfy

\[
S^2=J,
\qquad S^4=1,
\qquad (ST)^3=\gamma(q)S^2,
\qquad \gamma(q)=i.
\tag{W-1}
\]

Let $w(x)=e^{\pi i q(x)}$ and let $C_w$ denote convolution by $w$. Completing
the square gives

\[
\boxed{
S C_w S^{-1}=G(q)T^{-1}.}
\tag{W-2}
\]

The earlier quadratic action, flat spectrum, unitary convolution transfer,
and phase operator are thus one projective finite Weil representation.
Scalar $q$-isometries supply commuting averaging projectors.

This strengthens arithmetic but respects factorization. The entire package
is determined by the Gram/discriminant form and remains constant on every
embedding fibre with fixed Gram. It cannot repair the embedding collisions
left by Gram reflection. A classical Hecke algebra would require declared
correspondences between arithmetic objects; isometry averaging on one
discriminant module does not provide them.

## 12. EML branch transfer and its boundary

There are two distinct EML-adjacent branch phenomena.

For an $n$-th root, the relation, local elementary macro, and nonzero cover
can meet on branch charts. The cover supplies a finite deck torsor and hence
the regular transfer algebra. Monodromy belongs to the cover/lift adapter,
not to the untyped EML tree.

For logarithm, the deck fibre is the infinite torsor $\mathbb Z$:

\[
\operatorname{Log}_k y=\operatorname{Log}_0y+2\pi i k.
\]

The EML primitive has

\[
E(x,y;k)=E(x,y;0)-2\pi i k,
\qquad
dE=e^x\,dx-\frac{dy}{y}.
\tag{46.26}
\]

Its value sees the branch, positive derivatives do not, and the outer
exponential in $E(E(x,y;k),1)$ kills the full deck translation. Finite cyclic
controls verify these three observer types, but they do not replace the
infinite cover or classify its continuous operator completion.

EML therefore gains a precise role: it is a microscopic analytic chart whose
branch semantics can enter residual transfer after a cover is attached. It
is neither the universal carrier nor an automatic dynamical system.

## 13. Finite path and dynamical zeta

For a supplied finite transition correspondence with transfer matrix $T$,
the path fold gives $T^m$ and its closed sector gives
$\operatorname{tr}(T^m)$. The periodic data satisfy the formal identity

\[
\boxed{
\det(I-zT)^{-1}
=\exp\left(\sum_{m\ge1}\frac{\operatorname{tr}(T^m)}m z^m\right).}
\tag{Z-1}
\]

This is exact over formal power series and requires no analytic convergence.
It strengthens fold/path semantics and supplies a finite dynamical-zeta
adapter whenever the source provides $T$.

It does not prove that an arbitrary EML iteration, $X_A$ complex, or
polyhedral computation carries a natural external dynamics. Ruelle,
kneading, Lorenz, Fredholm, and continuum path-integral interpretations
require their own state spaces, transition correspondences, measures, and
analytic estimates.

## 14. What is universal

The Work 657 ladder can now be evaluated.

| level | promoted result | exact boundary |
|---|---|---|
| U0 typed | action, module, coefficient ring, and observable class declared | no untyped operator ontology |
| U1 representation | orbital Hom theorem; regular/torsor convolution | finite permutation-linear category |
| U2 spectral | abelian characters or nonabelian matrix blocks | a coordinate decomposition, not the source of U1 |
| U3 internal | discriminant pairing identifies object and dual | requires a source pairing |
| U4 correspondence | weighted-span quotient and fibre-product composition | witness provenance is forgotten |
| U5 groupoid | block algebras retained up to Morita equivalence | literal algebra depends on presentation |
| U6 limit | inverse-limit kernel algebra on cylinder observables | analytic operator completion separate |
| U7 derived | orbital endomorphism dg algebra and $H^0$ transfer classes | differential equalizer required |
| U8 lineage | $X_A$, Weil, root/EML, path/zeta, ETP, and poly adapters | each keeps an explicit missing gate |

The resulting theorem is **stratified universality**. There is a universal
kernel representation in each declared linear stratum, with functorial
changes of stratum. There is no evidence for a single untyped object in which
all analytic, topological, arithmetic, and computational semantics coincide.

Most importantly,

\[
\boxed{
\text{classifying all allowed transfers}
\ne
\text{selecting a preferred transfer from the source}.}
\tag{46.29}
\]

The left side is the orbital theorem. The right side is where quadratic
forms, marked edges, monodromy, physical actions, or external dynamics enter.

## 15. Discovery and evidence boundary

The candidate-free archive contains 23 typed families and 2,531 literal
panels. A six-condition, unweighted property query finds nine
representation-complete routes. Reflective r9 contains 35 proved
constructors and 19 promoted routes. Its eight candidate-only edges retain
distinct external checkers and never enter a theorem promotion.

The theory is packaged into 32 scoped parts. All 192 adversarial boundary
tests pass. A standard-library clean room, importing no campaign module and
reading no campaign evidence, independently passes 79 controls spanning the
finite orbital theorem, weighted spans, spectral and groupoid boundaries,
the profinite and derived lifts, the $X_A$ algebra, one finite Weil package,
branch monodromy, and finite zeta.

The primary mathematical adjacencies remain explicit:

- equivariant kernels on homogeneous spaces:
  [Cohen–Geiger–Weiler](https://arxiv.org/abs/1811.02017);
- span/groupoid linearization:
  [Baez–Hoffnung–Walker](https://arxiv.org/abs/0908.4305);
- groupoid representations and convolution:
  [Kališnik](https://arxiv.org/abs/0806.1832);
- Morita invariance of groupoid algebras:
  [Clark–Sims](https://arxiv.org/abs/1311.3701);
- finite Weil representations:
  [Strömberg](https://arxiv.org/abs/1108.0202);
- coefficient connecting maps:
  [Stacks Project, Bockstein](https://stacks.math.columbia.edu/tag/0F7N);
- transfer operators and dynamical zeta:
  [Ruelle](https://arxiv.org/abs/math/9404235).

## 16. Open frontier

The next frontier is no longer “is residual transfer universal?” It is to
find source mathematics that selects or enlarges the orbital representation:

1. compute the actual topological $X_A$ action and its orbital commutant;
2. derive an ETP pairing or prove the obstruction to one;
3. construct arithmetic correspondences between discriminant objects and
   determine whether a genuine Hecke action results;
4. complete the infinite logarithm deck action in a declared analytic
   operator category;
5. build an oscillatory path measure or a natural external hyperbolic
   dynamics with convergence/Fredholm control;
6. retain correspondence provenance through a categorified or higher
   transfer target; and
7. test whether any useful nonlinear natural operators admit an analogous
   orbit-kernel classification.

The governing rule remains unchanged:

> **Freeze evidence, not ontology.**

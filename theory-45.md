# Theory 45 — Residual duality, intrinsic actions, and two-key transfer

Status: promoted synthesis after Works 642–655. Date: 2026-09-01.

## 1. The question left by Theory 44

Theory 44 organized lossy representations by their strict or derived fibres
and symmetry groupoids. It deliberately left a harder question open:

> Once residual alternatives have been exposed, which further mathematical
> operations are actually intrinsic to them?

A finite residual group can always be *presented* using coordinates. That
does not canonically give it a self-pairing, a nonconstant weight, a measure,
a dynamics, or a ramification multiplicity. Theory 45 separates these extra
structures and proves when they arise from the source.

The resulting architecture is

\[
\boxed{
\text{residual object}
\xrightarrow{\text{source structure}}
\text{observer/action}
\xrightarrow{\text{duality}}
\text{character spectrum}
\xrightarrow{\text{correspondence}}
\text{transfer}
\xrightarrow{\mu,\operatorname{tr}}
\text{integrated or periodic invariant}.}
\tag{45.1}
\]

Every arrow is typed and independently gated. This is the principal theorem
of the campaign.

## 2. Residual action groupoids

For a finite action of (G) on (X), the quotient should first be retained
as the groupoid

\[
[X/G].
\tag{45.2}
\]

Its components are the orbits and its inertia at (x) is (G_x). Thus

\[
|\operatorname{Orb}(x)|\,|G_x|=|G|.
\tag{45.3}
\]

Two global formulas follow:

\[
|\pi_0[X/G]|=\frac1{|G|}\sum_{g\in G}|X^g|,
\qquad
\sum_{[x]}\frac1{|G_x|}=\frac{|X|}{|G|}.
\tag{45.4}
\]

The first is Burnside counting; the second is finite groupoid integration.
A function descends to (pi_0[X/G]) exactly when it is orbit-constant.

The complete bounded grammar contains 546 affine cyclic actions. Seventy-
three are free and 473 have nontrivial inertia. This verifies the formulas
across both regimes, but the formulas themselves are structural.

Most importantly, the groupoid calculus states what it does *not* supply.
Inertia is not a cotangent complex, groupoid mass is not an analytic path
measure, and the existence of invariant functions does not select one
preferred nonconstant function.

## 3. Integral ETP and the Bockstein residual

The earlier ETP controls were over fields. Theory 45 retains integral
incidence:

\[
C_3\xrightarrow{d_3}C_2\xrightarrow{d_2}C_1,
\qquad d_2d_3=0.
\tag{45.5}
\]

For the coefficient sequence

\[
0\longrightarrow\mathbb Z
\xrightarrow{N}\mathbb Z
\longrightarrow\mathbb Z/N
\longrightarrow0,
\tag{45.6}
\]

the connecting map is represented directly by

\[
\boxed{\beta([z])=[d\widetilde z/N].}
\tag{B-1}
\]

It is well defined, and the exact coefficient sequence gives

\[
0\longrightarrow
H_2(C;\mathbb Z)\otimes\mathbb Z/N
\longrightarrow
H_2(C;\mathbb Z/N)
\xrightarrow{\beta}
H_1(C;\mathbb Z)[N]
\longrightarrow0.
\tag{B-2}
\]

The full rank-at-most-two integer box contains 1,226 complexes and 13,486
coefficient records. It has 1,440 nonzero Bocksteins and 592 complexes with
torsion in integral (H_2).

Two controls isolate the two terms. For

\[
d_2=(2\;0),\qquad d_3=(0,1)^{\mathsf T},
\tag{45.9}
\]

integral (H_2) vanishes while mod-two (H_2\cong C_2) maps isomorphically
to (H_1[2]). For (d_2=0) and (d_3=(2,0)^{\mathsf T}), the mod-two class
comes from the tensor term and the Bockstein vanishes.

This strengthens object-per-dimension: coefficient change can move residual
information between adjacent homological degrees. It still does not produce
a perfect pairing. The numerical identity

\[
|\operatorname{Ext}^1_{\mathbb Z}(\mathbb Z/g,\mathbb Z/N)|
=|\operatorname{Tor}^{\mathbb Z}_1(\mathbb Z/g,\mathbb Z/N)|
=\gcd(g,N)
\tag{45.10}
\]

does not identify their variance or turn ordinary (mathbb Z)-module Ext
into the group-ring Ext defining (Q_A^{\mathrm{pinch}}).

## 4. Absolute and relative (X_A) observers

For the rank-one pinch residue, every proved affine shadow has form

\[
\lambda\longmapsto u\lambda+c.
\tag{45.11}
\]

The complete affine envelope permits all translations. It is therefore
transitive on a single torsor:

\[
\boxed{
\text{a bare }Q_A^{\mathrm{pinch}}\text{-torsor has no nonconstant
absolute point observer under the full envelope}.}
\tag{XA-3}
\]

This negative result exposes a positive relative construction. If the same
affine map transports an ordered pair, then

\[
(u\lambda_2+c)-(u\lambda_1+c)
=u(\lambda_2-\lambda_1).
\tag{45.13}
\]

Hence additive order of the difference descends, and signed-square orbits
can refine that order. The 135 bounded panels contain 91 such refinements.

The interpretation is precise: diagonal comparison cancels an unknown gauge
translation. It does not compute which translations or linear shadows are
realized by actual topological self-equivalences. The latter remains the
entry gate for an absolute (X_A) invariant.

## 5. Discriminant self-duality

Let (L) be a nondegenerate integral lattice with Gram matrix (G). Its
discriminant group is

\[
A_L=L^\vee/L\cong\operatorname{coker}G,
\qquad |A_L|=|\det G|.
\tag{45.14}
\]

The lattice supplies more than the abstract finite group. It supplies the
perfect pairing

\[
b_L(x,y)=x^{\mathsf T}G^{-1}y\pmod{\mathbb Z},
\tag{45.15}
\]

and therefore a canonical identification

\[
A_L\xrightarrow{\sim}\widehat{A_L}.
\tag{D-1}
\]

If (L) is even, it also supplies

\[
q_L(x)=x^{\mathsf T}G^{-1}x\pmod{2\mathbb Z},
\qquad
q_L(x+y)-q_L(x)-q_L(y)=2b_L(x,y).
\tag{45.17}
\]

The 120 positive-definite binary even-lattice panels contain 28 abstract
group signatures but 30 group-plus-quadratic signatures. Thus the abstract
finite group does not determine (q_L).

This locates the exact duality gate. Pontryagin duality canonically produces
(widehat A) from a finite abelian group (A); it does not canonically
identify (A) with (widehat A). Here that identification comes from the
lattice pairing. ETP torsion and (X_A) pinch groups do not inherit it merely
because an abstract group happens to be isomorphic.

## 6. The first intrinsic nonconstant action

The quadratic refinement supplies

\[
\boxed{w_L(x)=\exp(\pi i q_L(x)).}
\tag{Q-1}
\]

This is the first nonconstant finite residual weight in the project that is
both source-derived and basis-independent. It is nonconstant on every one of
the 120 nontrivial bounded discriminant modules.

Fourier transform with respect to (b_L) gives the complete-square law

\[
\boxed{
\widehat w_L(s)
=\exp(-\pi i q_L(s))G(q_L),
\qquad
|G(q_L)|^2=|A_L|.}
\tag{Q-2}
\]

Every character sector is nonzero and has magnitude (sqrt{|A_L|}). The
weight is canonical, but no preferred nontrivial mode is selected: the
entire spectrum transforms as one intrinsic object.

## 7. Algebraic inertia becomes ramification

To ask for ramification, a finite action table is replaced by an actual
algebraic quotient laboratory. Let (mu_m) act on (mathbb A^1) with
weight (w). Put

\[
g=\gcd(m,w),\qquad r=m/g.
\tag{45.20}
\]

Then

\[
k[t]^{\mu_m}=k[t^r],
\tag{45.21}
\]

generic inertia is (mu_g), and the origin has inertia (mu_m). The coarse
map (u=t^r) supplies the cotangent complex

\[
\boxed{
L_{k[t]/k[t^r]}
\simeq[B\xrightarrow{r t^{r-1}}B\,dt].}
\tag{R-1}
\]

If (operatorname{char}k\nmid r), its (H_0) has origin length (r-1),
giving

\[
R=(r-1)[0].
\tag{R-2}
\]

If (operatorname{char}k\mid r), the differential vanishes and (H_{-1})
persists. The tame divisor formula is not promoted into this wild regime.

Across 112 laboratories there are 82 tame and 30 wild records. Equal origin
inertia can have different ramification multiplicity; generic inertia and
the cotangent map are essential. This is the precise upgrade from the
earlier intrinsic ramification *analogy* to a genuine divisor in a scoped
algebraic model.

## 8. Conditional arithmetic reflection

For full-rank integer (2\times3) matrices (D), the Gram map

\[
D\longmapsto DD^{\mathsf T}
\tag{45.24}
\]

forgets the integral embedding. The 15,024-matrix panel has 34 split Gram
fibres. Smith invariants resolve 14 but leave 20 split fibres.

When the row lattice is primitive, its embedding in (mathbb Z^3) is the
kernel of pairing with a primitive normal (n_D). If additionally

\[
\operatorname{Aut}(DD^{\mathsf T})=\{\pm I\},
\tag{45.25}
\]

then any isometry of marked row lattices is only simultaneous sign. It
follows that

\[
\boxed{
(DD^{\mathsf T},[n_D]_{\pm S_3})
\text{ classifies the marked signed-permutation orbit of }D.}
\tag{AR-1}
\]

There are 1,920 matrices across 40 Gram types on this primitive rigid locus,
with zero classifier collisions. This is not an inference from the bounded
absence of collisions: the primitive-normal argument proves conservativity
on the stated subcategory.

The discriminant form cannot improve embedding separation inside a fixed
Gram fibre, because it is already a function of the Gram. This is a useful
negative bridge between factorization and lattice duality.

## 9. Profinite cylinder integration

For (p\in\{2,3\}), consider the projective system

\[
\cdots\to C_{p^3}\to C_{p^2}\to C_p.
\tag{45.28}
\]

Every reduction map has uniform fibres, so normalized counting measures are
compatible:

\[
(\pi_{kj})_*\mu_k=\mu_j.
\tag{45.29}
\]

They define normalized Haar probability on

\[
\mathbb Z_p=\varprojlim_j C_{p^j}.
\tag{45.30}
\]

For a cylinder function (f\circ\pi_j),

\[
\int_{\mathbb Z_p}f\circ\pi_j\,d\mu
=\frac1{p^j}\sum_{x\in C_{p^j}}f(x),
\tag{P-1}
\]

independently of the finer level used to evaluate it. Every continuous
finite character factors through one level and integrates to zero unless it
is trivial. The bounded panel has 20 bonding maps and 425 characters, 415
nontrivial.

This solves a restricted path-measure problem exactly. It does not yet give
an oscillatory or infinite-dimensional analytic path integral.

## 10. Source-derived transfer and traces

The marked cyclic group supplies the nearest-neighbour operator

\[
(A_nf)(x)=f(x+1)+f(x-1).
\tag{45.33}
\]

Its characters have eigenvalues

\[
\lambda_r=2\cos(2\pi r/n).
\tag{45.34}
\]

For every (2\le n\le12) and (1\le k\le8),

\[
\boxed{
\operatorname{tr}(A_n^k)
=\sum_r\lambda_r^k
=n\,\#\{(\epsilon_1,\dots,\epsilon_k)\in\{\pm1\}^k:
\sum_i\epsilon_i=0\pmod n\}.}
\tag{T-1}
\]

The operators intertwine under adjacent (p)-power pullbacks, and Haar is
stationary.

The discriminant action gives a second operator

\[
(T_Lf)(x)=\sum_y e^{\pi i q_L(y)}f(x+y).
\tag{45.36}
\]

Its eigenvalues are (widehat w_L(s)). Formula (Q-2) therefore proves

\[
\boxed{|A_L|^{-1/2}T_L\text{ is unitary}.}
\tag{T-2}
\]

These traces are exact periodic-path invariants. General dynamical zeta
functions, Fredholm determinants, hyperbolicity, kneading theory, and Lorenz
dynamics require an additional dynamical realization.

## 11. The two-key transfer theorem

The property-only tournament selects exactly two routes satisfying all of:

1. a typed residual object;
2. source-intrinsic extra structure;
3. a nonconstant observer;
4. naturality under the declared maps;
5. character calculus;
6. source-derived transfer or trace;
7. an explicit nonreflection boundary.

They are the discriminant-quadratic route and the profinite-character route.
No weighted score or tie-breaker selects between them.

Their conjunction yields the campaign's main conceptual theorem:

\[
\boxed{
\begin{array}{l}
\textbf{Action key: }\text{a source pairing/refinement produces an intrinsic
nonconstant kernel and its dual spectrum};\\
\textbf{Measure key: }\text{compatible finite measures and correspondences
produce integration, limits, and trace naturality}. 
\end{array}}
\tag{TK-1}
\]

Either key can exist without the other. A residual group alone supplies
neither. When both are present and compatible, the framework turns
alternatives into an analyzable evolution rather than merely a fibre.

## 12. Consequences across the lineages

### Poly/topological complex

The cellular complex is now the base of a residual tower rather than the end
of the representation. Its attaching-lift fibre can be quotiented by
certified pinches, compared relatively under affine transport, and tested for
additional duality or action structure. No chain observer is asked to recover
information it provably forgets.

### ETP

ETP now works integrally. Proof cells carry torsion and coefficient-change
operations; the Bockstein moves information between proof degrees. A route
to intrinsic character actions is visible, but it is gated by an actual
Poincaré or quadratic structure on the proof source.

### EML

EML remains the uniform analytic syntax and branch-aware function sector of
the typed complex. Theory 45 does not replace its branch and jet adapters.
It clarifies what an EML dynamics extension would require: a source-derived
correspondence or action, not merely convergence of a chosen iteration.

### Fold

A fold now has three readings:

\[
\text{quotient of alternatives},
\qquad
\text{integration over alternatives},
\qquad
\text{transfer of alternatives through time}.
\tag{45.39}
\]

Nested quotients give kernel sequences; nested integration gives Fubini;
compatible transfer gives intertwining and periodic traces.

### Factorization and metric geometry

Real Gram geometry is a coarse metric fold. Smith and normal data are
arithmetic refinements. The primitive rigid theorem gives the first
substantial conservative reflector from metric-plus-factor data back to a
marked integral realization. Discriminant data strengthen intrinsic lattice
actions but are blind to embeddings already identified by Gram.

### Object-per-dimension

Dimension controls more than where an object is stored. Incidence degree
determines kernels, cokernels, Bocksteins, cotangent homology, and the
placement of deformation or obstruction groups. Transfer adds an evolution
operator on the resulting spaces of sections or functions. Thus
object-per-dimension becomes a typed homological-and-dynamical placement
principle.

## 13. Reflective r8

Reflective r8 inherits 16 subjects and 18 constructors from r7, then adds 17
subjects and 21 constructors. Fifteen new constructors are externally
discharged and six are candidate-only. Across the combined graph there are
257 type-correct paths of length at most four, 151 containing a candidate
edge.

The open edges are deliberately consequential:

- ETP residual (dashrightarrow) quadratic module;
- (X_A) pinch torsor (dashrightarrow) complete topological action
  groupoid;
- residual groupoid (dashrightarrow) algebraic quotient;
- nonrigid Gram fibre (dashrightarrow) global arithmetic reflector;
- profinite cylinder system (dashrightarrow) analytic path system;
- finite/profinite transfer (dashrightarrow) external dynamics.

Search can compose each hypothetical edge with proved consequences and make
high-impact targets visible. Each edge has a distinct external checker and
cannot certify itself.

## 14. Maturity and easier reasoning

Several formerly separate questions now have short internal answers.

| question | framework answer |
|---|---|
| Does an observer survive a quotient? | test orbit/fibre constancy |
| Does a finite residual group have intrinsic Fourier coordinates? | only after a source pairing or retained character lines |
| Can a torsor have an absolute point invariant? | test the translation part of its action |
| Does inertia define ramification? | only after a moduli map and cotangent multiplicity |
| Can metric data classify an integral realization? | identify a conservative reflector and its exact locus |
| Does finite pushforward extend to a limit? | prove bonding-map measure compatibility |
| Is a transfer kernel meaningful? | derive it from source dynamics/correspondence |
| Do finite traces prove external dynamics? | no; they become inputs to a separately checked realization |

The framework does not answer these by analogy. It identifies the missing
constructor and the mathematics capable of discharging it.

## 15. Evidence and boundary

The candidate-free census sealed 13 typed families and 31,430 literal
records before the first property query. The promoted theorem has 24 parts
and 24 forbidden extensions. All 144 attacks pass. A standalone
standard-library clean room independently reconstructs all 31,430 current
literals and 42 headline claims without importing campaign code or replaying
historical Works.

The six live frontiers are not failed hypotheses. Their triggers are now
sharper:

1. derive a natural ETP perfect pairing and quadratic refinement;
2. compute the complete topological (X_A) action;
3. construct cross-lineage algebraic moduli and cotangent comparison;
4. extend arithmetic reflection beyond the primitive rigid locus;
5. prove analytic completion and oscillatory convergence for path integrals;
6. construct a natural dynamical realization and its hyperbolic or Fredholm
   theory.

Theory 45 therefore promotes neither a universal self-duality nor a universal
dynamics. It promotes the typed mechanism that explains when duality,
action, measure, and dynamics become available—and why they sometimes do
not.

> **Freeze evidence, not ontology.**

# Theory 44 — Secondary fibres, derived incidence, and descent groupoids

Status: promoted synthesis after Works 627–640. Date: 2026-09-01.

## 1. From observer collisions to structured fibres

Theory 43 ended at a precise loss boundary.  For the realized complex
\(X_A\), cellular chains and every fixed-chain metric observer are constant
on a large torsor of spherical attaching lifts.  The next campaign therefore
did not search for another supposedly universal observer.  It studied the
fibre of each nonreflecting map:

\[
\mathcal E\xrightarrow{F}\mathcal B,
\qquad
\operatorname{Fib}_b(F),
\tag{44.1}
\]

and kept four questions separate:

1. What kind of fibre is present?
2. Which certified symmetry group or groupoid acts on it?
3. Which observers factor through \(F\)?
4. Which residual operations descend through the symmetry quotient?

The resulting common architecture is

\[
\boxed{
\text{fine object}
\longrightarrow
\text{coarse object}
\quad+\quad
\text{computed fibre}
\quad+\quad
\text{symmetry/descent groupoid}.}
\tag{44.2}
\]

This is the strongest unification so far because it explains *why* the
lineages meet while retaining their different types.

## 2. The strict fibre calculus

Let \(f:E\to B\) be a surjective homomorphism.  Every nonempty strict fibre
is a torsor under \(\ker f\):

\[
f^{-1}(b)=e_0+\ker f.
\tag{44.3}
\]

For an observer \(O:E\to S\),

\[
\boxed{
O\text{ is constant on every fibre}
\quad\Longleftrightarrow\quad
O=\bar O\circ f
}
\tag{44.4}
\]

for a unique \(\bar O:B\to S\).  Fibre blindness is therefore a
factorization theorem, not a pattern inferred from collisions.

If \(E\xrightarrow f B\xrightarrow g C\) are surjective homomorphisms, then

\[
0\longrightarrow\ker f
\longrightarrow\ker(gf)
\longrightarrow\ker g
\longrightarrow0.
\tag{44.5}
\]

This is the exact algebra behind nested folds: the ambiguity of a composite
contains the ambiguity of the first stage, and the quotient is the ambiguity
of the second.

For a \(G\)-equivariant map, quotienting changes the fibre:

\[
\operatorname{Fib}_{[b]}(F/G)
\cong F^{-1}(b)/G_b.
\tag{44.6}
\]

The action groupoid \([F^{-1}(b)/G_b]\) retains stabilizers that the ordinary
orbit set forgets.

## 3. Affine descent

Let \(T\) be a torsor under an abelian \(G\)-module \(K\).  Choosing an origin
\(t_0\) writes a compatible affine action as

\[
g(t_0+x)=t_0+\rho_gx+c_g.
\tag{44.7}
\]

Associativity gives

\[
c_{gh}=c_g+\rho_gc_h.
\tag{44.8}
\]

Changing the origin changes \(c\) by a coboundary, so

\[
[c]\in H^1(G;K)
\tag{44.9}
\]

is intrinsic, and

\[
\boxed{
[c]=0
\quad\Longleftrightarrow\quad
T\text{ admits a }G\text{-fixed origin}.}
\tag{AD-1}
\]

This does not turn every quotient into group cohomology.  It applies only
after an abelian torsor and a compatible affine action have been supplied.
Homogeneous spaces with inertia remain action groupoids.

For \(C_r\) acting on \(C_n\) by a unit \(l\),

\[
H^1(C_r;C_n)
=
\frac{\ker(1+l+\cdots+l^{r-1})}
{\operatorname{im}(l-1)}.
\tag{44.11}
\]

The complete frozen panel contains 117 such actions; 51 have nonzero
\(H^1\).

## 4. The attaching-lift torsor

For the Theory-43 three-skeleton \(Y_A\), Whitehead's exact sequence gives

\[
0\longrightarrow\Gamma(M_A)
\longrightarrow\pi_3(\widetilde Y_A)
\xrightarrow{h}H_3(\widetilde Y_A)
\longrightarrow0.
\tag{44.12}
\]

Fixing the Hurewicz images of the \(d\) four-cell attaching maps leaves a
torsor

\[
\operatorname{Hom}_R(H_3,\Gamma(M_A)).
\tag{44.13}
\]

After origins and bases are chosen, a compatible automorphism has affine
form

\[
\lambda\longmapsto
\Gamma(P)\lambda V^{-1}+c.
\tag{44.14}
\]

The centralizer action determines the linear shadow.  The translation
cocycle and the full self-equivalence group are extra data.

Two superficially similar signs separate:

\[
\Gamma(-\operatorname{id}_{M_A})=\operatorname{id},
\qquad
V=-I\Longrightarrow\lambda\mapsto-\lambda.
\tag{44.15}
\]

The first is quadratic functoriality on the module; the second is
precomposition by reversal of the four-cell basis.

## 5. The cell-pinch quotient

Pinch the interior of a \(3\)-cell and map the resulting \(S^3\) through an
element of \(\Gamma(M_A)\).  This self-map is the identity on cellular chains
and a homotopy equivalence of the three-skeleton.  Its action on the lift
torsor is

\[
S_A^*:
\operatorname{Hom}_R(C_3,\Gamma(M_A))
\longrightarrow
\operatorname{Hom}_R(H_3,\Gamma(M_A)).
\tag{44.16}
\]

Therefore the certified pinch orbits form a torsor under

\[
\boxed{
Q_A^{\mathrm{pinch}}
=\operatorname{coker}S_A^*
\cong
\operatorname{Ext}^1_R(B_2,\Gamma(M_A)).}
\tag{XA-1}
\]

The Ext description follows from

\[
0\longrightarrow H_3
\longrightarrow C_3
\longrightarrow B_2
\longrightarrow0.
\tag{44.18}
\]

It says that a relative lift difference survives exactly when it does not
extend from \(H_3\) to all \(3\)-cells.

For rank one,

\[
\boxed{
Q_{N,a}^{\mathrm{pinch}}
\cong
\mathbb Z/(N\gcd(N,a)).}
\tag{XA-2}
\]

The deck action on this quotient is trivial.  Every unit \(a\) gives
\(\mathbb Z/N\).  In particular the \(N=12\) actions \(1,5,7\) all reduce
from 288 raw lifts to a twelve-element residual torsor.

A zero relative class constructs an explicit pinch equivalence.  A nonzero
class is not yet an absolute homotopy invariant: other self-equivalences may
still identify it.

## 6. Incidence decides whether a secondary class survives

The Hopf controls give opposite outcomes.

For \(Y=S^2\), no \(3\)-cell pinch is available.  The attaching maps \(0\) and
\(\eta\) produce \(S^2\vee S^4\) and \(\mathbb{CP}^2\), distinguished by
their cup squares.

For \(Y=S^2\vee S^3\), attaching by

\[
i_3+k\eta
\tag{44.19}
\]

has the same prescribed Hurewicz generator for every \(k\), and pinching the
\(S^3\)-cell absorbs all \(k\eta\).

Thus a secondary component is neither intrinsically genuine nor intrinsically
removable in isolation.  Its status depends on how the relevant homology
sits inside the available cells.  Formula (XA-1) is the incidence-sensitive
answer.

## 7. ETP proof fillers

For a proof chain complex

\[
C_3\xrightarrow{d_3}C_2\xrightarrow{d_2}C_1,
\qquad d_2d_3=0,
\tag{44.20}
\]

the fillers of a fixed boundary \(z\in\operatorname{im}d_2\) form a
\(\ker d_2\)-torsor.  Modulo higher proof cells, their classes form an

\[
\boxed{
H_2=\ker d_2/\operatorname{im}d_3
}
\tag{ETP-1}
\]

torsor.

The complete rank-at-most-two panel over \(\mathbb F_2,\mathbb F_3\) contains
944 complexes.  A minimal pair fixes the operation graph, proof cells, and

\[
d_2=(0\;1),
\tag{44.22}
\]

while changing only

\[
d_3=0
\quad\text{to}\quad
d_3=(1,0)^{\mathsf T}.
\tag{44.23}
\]

Two filler classes collapse to one.  The operation graph forgets the proof
boundary; the proof-boundary layer still forgets which cycles have higher
fillers.

## 8. The derived-incidence triad

Three lineages now map into the same *construction*:

\[
\begin{array}{c|c|c}
\text{lineage}&\text{typed complex}&\text{residual}\\
\hline
X_A&
\operatorname{Hom}(C_3,K)\to\operatorname{Hom}(H_3,K)&
H^1=\operatorname{Ext}^1(B_2,K)\\
ETP&C_3\to C_2\to C_1&H_2\\
EML\text{ jets}&P_{\le4}\to J^r&H_1=\ker j^r
\end{array}
\tag{DI-1}
\]

This is the strongest object-per-dimension result to date.  Cell or
operation degree is not decorative: it controls whether ambiguity appears
as a kernel, a quotient by higher boundaries, or a cochain extension
obstruction.

The table does not identify the three groups.  Over a field, the relevant
\(\operatorname{Ext}^1\) for vector spaces vanishes, while ETP \(H_2\) may be
nonzero.  Degree, variance, and arithmetic remain essential.

## 9. EML has two orthogonal fibres

For

\[
E(x,y;k)=e^x-\operatorname{Log}_k y,
\tag{44.25}
\]

the logarithm branches form a \(\mathbb Z\)-torsor and winding translates
\(k\).  The value changes by \(-2\pi i k\), while

\[
dE=e^x\,dx-\frac{dy}{y}
\tag{44.26}
\]

and every positive derivative are branch blind.

Separately, degree-at-most-four polynomials over \(\mathbb F_p\) with a fixed
\(r\)-jet form an affine torsor under the forgotten coefficient space:

\[
|\operatorname{Fib}(j^r)|=p^{4-r}.
\tag{44.27}
\]

Finite jet ambiguity can exist without monodromy, and monodromy can exist
while all positive jets agree.  Equal value, equal finite jet, equal germ,
and equal branch are different relations.

The nested EML tree supplies an exact quotient:

\[
\boxed{
E(E(x,y;k),1)
=
\frac{\exp(e^x)}{y},
\qquad y\ne0.}
\tag{EML-1}
\]

The outer exponential descends through the full internal logarithm torsor.

## 10. Metric fibres split arithmetically

For real matrices \(D,E\) of the same shape,

\[
\boxed{
DD^{\mathsf T}=EE^{\mathsf T}
\quad\Longleftrightarrow\quad
E=DQ\text{ for some }Q\in O(n).}
\tag{GM-1}
\]

The full Gram matrix therefore classifies the row configuration up to
ambient Euclidean isometry: all lengths, angles, and volumes are retained.

Over the integers,

\[
O(n,\mathbb Z)=
\{\text{signed permutation matrices}\}.
\tag{44.30}
\]

Integral points in one real fibre can split into several arithmetic orbits.
The first frozen row separator is

\[
(-3,0,0),\qquad(-2,-2,-1).
\tag{44.31}
\]

Both have squared norm \(9\), but coordinate gcds \(3\) and \(1\).  Their
signed-permutation stabilizers have orders \(8\) and \(2\).

For a \(2\times3\) matrix, Cauchy--Binet gives

\[
\det(DD^{\mathsf T})
=
\sum_I\det(D_I)^2.
\tag{44.32}
\]

The left side is Euclidean squared area; the common divisor of the minors is
arithmetic data erased by the sum.  Yet equal Gram and equal maximal-minor
gcd can still leave distinct integral orbits.  Fitting data detects some
arithmetic splitting but does not classify it.

## 11. Inertia is the common branch mechanism

For \(k\) chiral CRT components, local orientation choices modulo the one
diagonal global sign form

\[
(C_2)^k/\Delta C_2
\tag{44.33}
\]

of order \(2^{k-1}\) for \(k\ge1\).  At achiral points, reversal enters the
stabilizer and lowers the fibre degree.

The Gram pair (44.31) shows the same orbit--stabilizer mechanism in an
arithmetic metric fibre.  This promotes a common statement:

\[
\boxed{
\text{branch-degree changes are inertia jumps in quotient groupoids}.}
\tag{IN-1}
\]

It does not yet promote an algebraic ramification divisor.  That requires an
algebraic moduli map and local multiplicity theory.

## 12. Finite path integration

Let \(T\) be a finite abelian torsor, choose an origin, and let \(w:T\to
\mathbb C\).  Its character sectors are

\[
\widehat w(\chi)
=\sum_{t\in T}w(t)\overline{\chi(t)}.
\tag{44.35}
\]

Changing the origin by \(a\) multiplies this coefficient by \(\chi(a)\).
The trivial sector is an unframed scalar; nontrivial sectors are covariant
character lines.

\[
\widehat w(\chi)=0\quad(\chi\ne1)
\quad\Longleftrightarrow\quad
w\text{ is constant}.
\tag{44.36}
\]

For a finite quotient \(q:T\to B\),

\[
(q_!w)(b)=\sum_{q(t)=b}w(t),
\qquad
q_!q^*=|K|,
\qquad
(rq)_!=r_!q_!.
\tag{44.37}
\]

This is the path-integral form of the nested fold.  Cyclic convolution is
diagonal in the same sectors, giving a conditional bridge to transfer
operators.

Path integration does not manufacture information.  The present \(X_A\) and
ETP fibres supply uniform weights, so their nontrivial sectors cancel.  A
new path-integral invariant requires a source-derived nonconstant action,
not a diagnostic weight chosen to make a coefficient visible.

## 13. Candidate-free discovery and reflective r7

Before the intersection query, the campaign froze:

~~~text
typed families                         11
literal records                    11,119
ETP complexes                          944
EML jet records                      1,100
Gram rows                              510
cyclic affine actions                  117
finite binary weights                8,188
candidate / score / target       none / none / none
~~~

The property-only tournament selected five exact relations:

1. the loss--fibre--descent schema;
2. the derived-incidence triad;
3. inertia-controlled branch strata;
4. conditional finite character descent;
5. metric/factorization refinement.

It rejected a universal secondary group and retained the natural-weight and
ramification questions as live reopenings.

Reflective r7 contains 15 externally discharged constructors, three
candidate-only constructors, 13 promoted routes, and 72 type-correct search
paths.  The 27 paths containing a candidate edge remain visible but cannot
promote themselves.

The three open external checkers are distinct:

- compute the remaining \(X_A\) self-equivalence action and a nonconstant
  absolute invariant;
- derive a natural gauge-compatible nonconstant fibre weight;
- construct an algebraic moduli map with ramification multiplicities.

## 14. The unified theorem

The lineages now meet in the following diagram:

\[
\boxed{
\begin{array}{ccccc}
\text{poly/topological presentation}
&\to&\text{incidence complex}
&\to&\text{coarse semantics}\\
&&\downarrow&&\downarrow\\
&&\text{kernel/homology/Ext fibre}
&\to&\text{action groupoid}\\
&&&&\downarrow\\
&&&&\text{descended or covariant observers}.
\end{array}}
\tag{UT-1}
\]

Its realizations include:

\[
\begin{array}{c|c|c|c}
\text{lineage}&\text{loss map}&\text{fibre}&\text{quotient/observer}\\
\hline
X_A&\text{Hurewicz/cellularization}&\Gamma(M_A)^d&
Q_A^{\mathrm{pinch}},\ \text{remaining action open}\\
ETP&\text{proof boundary/operation graph}&\ker d_2&H_2\\
EML&\text{branch or jet forgetting}&\mathbb Z\text{ or coefficient kernel}&
\text{outer descent/jet semantics}\\
\text{metric/factorization}&\text{integral realization}\to\text{real Gram}&
O(n)\text{ fibre}&[X/O(n,\mathbb Z)]\\
CRT/fold&\text{global}\to\text{local orientation}&
\text{residual signs}&\text{inertia-stratified quotient}.
\end{array}
\tag{44.40}
\]

The common theorem is relational rather than ontological.  It says which
questions become uniform:

- identify a lossy map;
- compute its strict or derived fibre;
- identify the certified symmetry;
- distinguish orbit set from action groupoid;
- test observer factorization;
- retain covariant data when scalar descent fails.

## 15. Consequences for the individual lineages

The polynomial/topological line gains its first nontrivial secondary quotient
above the chain complex, with an Ext interpretation and a closed rank-one
formula.

ETP gains a semantic role for proof cells: higher cells do not merely record
rewrites; they quotient ambiguity between fillers.

EML gains a precise separation of branch topology and infinitesimal jet
geometry, plus an exact example where a larger EML context kills a branch
fibre.

Factorization becomes an arithmetic refinement inside a complete real metric
fibre, while its own nonclassification boundary is explicit.

The fold becomes both a quotient and an integration operation.  Nested folds
obey exact kernel sequences and Fubini; branch strata record inertia; Fourier
sectors record residual variation of supplied weights.

Object-per-dimension becomes a derived placement principle: residual
semantics occurs in the homological degree dictated by incidence.

## 16. The open frontier

The framework is now mature enough to ask sharper questions without
pretending they are answered:

1. Compute the full action of compatible self-equivalences on
   \(Q_A^{\mathrm{pinch}}\).
2. Find an absolute \(X_A\) secondary operation that varies on that quotient.
3. Build integral or torsion ETP models that meet the \(X_A\) Ext line more
   tightly.
4. Determine restricted arithmetic Gram categories on which Fitting or a
   richer invariant becomes conservative.
5. Construct algebraic moduli carrying the observed inertia strata.
6. Derive natural fibre actions from cup products, energies, indices, or
   transfer kernels.
7. Extend finite pushforward to analytic or path-integral settings with
   actual measures and convergence.
8. Let reflective search expose new adapter composites while external
   mathematics remains the only ingestion authority.

The campaign has therefore moved the project closer to a global theory in a
specific sense: many previously separate hard questions are now instances of
one exact method.  The method does not make their answers identical.  It
makes their differences computable.

> **Freeze evidence, not ontology.**

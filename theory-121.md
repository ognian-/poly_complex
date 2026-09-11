# Theory 121 -- Wonderful root residuals, explicit cycles, and genuine Tate gluing

Status: complete scoped theory pending independent final capstone.
Date: 2026-09-11. Works 3255--3318.

## Theorems 121.A--D -- root moduli and the wonderful collision receiver

Let `A_d=ker(sum:k^d->k)` in characteristic zero. Centering an ordered
squarefree affine root vector and projectivizing induces an isomorphism

\[
 \operatorname{Conf}_d(\mathbb A^1)/\operatorname{Aff}_1
 \cong
 M_d=\mathbb P(A_d)\setminus\bigcup_{i<j}\{c_i=c_j\}.       \tag{121.1}
\]

Equivalently this is the chart of `M_{0,d+1}` retaining the point at infinity.
Theory 120's centered-root sequence globalizes to the tautological sequence

\[
0\longrightarrow L=\mathcal O(-1)
\longrightarrow A_d\mathcal O
\longrightarrow Q_d\longrightarrow0.                      \tag{121.2}
\]

At `a`, its quotient is `k^d/span(1,a)`, hence exactly the complete
square-zero line-incidence residual. Full `PGL2` transports the evaluation
plane only after retaining its diagonal fiber trivialization; it does not
preserve the bare unweighted augmentation hyperplane. Thus (121.2) is
affine-natural and projectively framed, not canonically split.

If a collision partition has blocks `B_j` of weights `n_j`, weighted average
gives the exact sequence

\[
0\to\bigoplus_j\ker(k^{B_j}\xrightarrow{\sum}k)
\to A_d\to\ker(\sum_j n_jy_j)\to0.                         \tag{121.3}
\]

For `k` distinct collision values the complete incidence complex has only
`H^1`, of dimension `max(k-2,0)`; duplicate-label faces contract only when
all higher faces are retained. Weighted folds compose strictly along nested
partitions, and their successive kernels filter the direct collision kernel.

The type-A wonderful model supplies the boundary face category. Nested-set
and Bergman/tropical carriers describe the same support through the cited
subdivision comparison, but are not declared to have identical cell
structures. The boundary receiver therefore consists of a building-set
face, multiplicity data, the weighted fold, and its incidence residual.

## Theorems 121.E--F -- solder, metric, and the monodromy separator

With the label connection on `A_d O`, the tautological second fundamental
form sends a root velocity to its centered class modulo the root line. It
induces the solder isomorphism

\[
T_{[a]}M_d\xrightarrow{\sim}\operatorname{Hom}(L_a,Q_{d,a}),
\qquad Q_d\cong L\otimes TM_d.                             \tag{121.4}
\]

Over the complex numbers, the quotient residual norm is precisely the
Fubini--Study metric. Gauss--Codazzi expresses the curvature of `L` as the
negative square of the same second fundamental form, up to the standard
normalization. This is an intrinsic metric result, not an algebraic or
Gauss--Manin-flat splitting.

Tensoring the tautological sequences gives a canonical filtration by the
number of quotient factors. At `(m,d)=(2,7)` its associated-graded ranks are

```text
1, 15, 75, 125.
```

The label connection raises this filtration by the sum of the solder forms.
A simple transposition is the type-A reflection whose anti-invariant line is
exactly the simple collision-fold kernel; on the three-factor primitive
packet it has rank 36.

This finite reflection is not a limiting mixed-Hodge nilpotent. After the
base change ordering the roots, unipotent monodromy is the identity and
`N=0`. A semistable nearby-cycle comparison is still required to reach true
vanishing cycles. Separately, the Jacobian degree bound shows that every
split-family deformation annihilates the explicit factorization/plane
packet, while mixed deformations can act. This is a split-horizontal versus
full-variation separator, not universal IVHS vanishing.

## Theorems 121.G--H -- actual plane cycles and the split Hodge theorem

For

\[
X=\{\sum_{s=0}^{m}F_s(u_s,v_s)=0\}\subset\mathbb P^{2m+1},
\qquad F_s=\prod_{r=1}^{d}\ell_{sr},
\]

each root multi-index cuts out an actual `m`-plane `P_I subset X`. The map
from `(P^1)^(m+1)` to the Grassmannian by direct sums of kernels and the
pulled-back universal incidence variety produce a genuine
toric--Grassmannian Chow correspondence with these fibers.

Varying one label gives the Chow relation

\[
\sum_{i_s=1}^d[P_I]=h^m.                                  \tag{121.5}
\]

Consequently all mixed constant/augmentation tensor sectors vanish already
in rational Chow. The intersection of two planes depends only on Hamming
distance `r` and equals

\[
g_r=\sum_{j=0}^{m-r}(-(d-1))^j.                           \tag{121.6}
\]

The Hamming association scheme has nonzero eigenspaces only at the constant
and full-augmentation endpoints. Therefore the plane classes span a
nondegenerate space of rank

\[
1+(d-1)^{m+1},                                             \tag{121.7}
\]

with primitive part `A_d^(tensor(m+1))`. An alternating `(m+1)`-cube of
planes is an explicit integral primitive cycle with square
`2^(m+1)(-1)^m d^m`; at `(2,7)` it has square 392 and the primitive rank is
216.

The binary factorization is the Koszul stabilization of the plane module.
The comparison to its cycle class retains grading, Orlov chamber, mutation,
Todd/GRR, and primitive-projection guards. Under Lin--Zhang's independently
pinned theorem for the very general squarefree split family, the primitive
Hodge rank equals `(d-1)^(m+1)`. Hence the planes realize every rational Hodge
class in that stated family (primitive rank 216/full middle rank 217 at
`m=2,d=7`, and 1296/1297 at `m=3,d=7`). This is an explicit family theorem,
not the unrestricted or integral Hodge conjecture.

The surviving plane span has injective cycle class by nondegeneracy, so it
contains no internal Abel--Jacobi ambiguity. Interesting normal functions
must use cycles outside this packet or singular specialization data.

## Theorem 121.I -- genuine relative Tate and incidence Fubini

Let `k` be perfect of characteristic two, `A=k[e]/(e^2)`, and
`M=A tensor_k A` with factor exchange. Invariants, restriction inclusion,
and transfer `1+tau` form a coefficient Mackey/Green packet. Its genuine
Eilenberg--MacLane realization exists. The complete Tate resolution has the
same norm in every degree, with kernel rank three and image rank one, so

\[
\widehat H^*(C_2;M)
\cong A^{(1)}\otimes_k k[u,u^{-1}],\qquad |u|=1.           \tag{121.8}
\]

The pure square is the degree-zero Frobenius-twisted isomorphism. As a map of
`Hk`-modules it supplies the Tate gluing datum that reconstructs an actual
genuine `C2`--`Hk` module `G_A`. Multiplication recovers Frobenius in every
degree and kills the periodic nilpotent corner retained by Tate.

For the dual-number control,

\[
HH_0^\tau(M)=M/(e_1+e_2,e_1e_2)\cong A
\xrightarrow{\sim}\widehat H^0(C_2;M),                   \tag{121.9}
\]

where the nilpotent moves from the diagonal class to `[e_1e_2]`. This is a
finite top-orbit algebra adapter, not yet Mackey-natural, `THH`, or
cyclotomic. Nor is `G_A` identified with the genuine Eilenberg--MacLane object
of the coefficient Mackey functor or with a sphere-relative Tate diagonal.

For a bounded finite-dimensional incidence complex, Tate and incidence
totalization commute. Over `F8`, the seven-distinct-line panel has dimension
10 per Tate degree and a simple collision has dimension 8. This uses seven
actual `F8` slopes, not their aliased reduction to `F2`.

## Theorems 121.J--L -- reflection, assurance, and recursive closure

Answer-blind reflection over all 2,046 parent productions emits 1,087 routes
through exact, backward, observer, one-guard, one-adapter, orthogonal-S2,
neighborhood, source-diverse, stochastic, and meta-grammar passes. A
ninety-six-row shortlist is frozen before native adjudication. Five useful
interfaces are validated, a twisted-shadow/toric-index false friend is
rejected, and every route retains heuristic authority even when a narrower
native schema is promoted.

A clean-room implementation independently reconstructs the root, plane, and
Tate panels. Nineteen finite identities compile warning-free in Lean.
Twenty-six hostile controls block the principal frame, subdivision,
connection, monodromy, singular-boundary, Hodge, genuine/spectral,
characteristic, and search-authority overclaims.

The append-only grammar contains 2,153 productions. The pre-capstone atlas
contains 3,031 nodes, 4,192 edges, 3,552 higher cells, 124,401 proof routes,
and 1,739 residual signatures. It stores all 1,087 candidates with their
native, negative, partial, open, or unselected status; no parent entry is
rewritten.

## Verdict

Theory 121 turns the former augmentation quotient into a global geometric
object and follows it through four independent realizations:

\[
\text{root moduli/tangent metric}
\longleftrightarrow\text{weighted boundary incidence}
\longrightarrow\text{actual plane Chow cycles}
\longrightarrow\text{guarded split Hodge classes},
\]

with a characteristic-two coefficient refinement reaching genuine relative
Tate homotopy. The most important gain is not a universal identification but
a transport packet whose maps, receivers, and first losses are explicit.

The next decisive test is to transport this packet across a semistable
wonderful boundary: compare logarithmic residues, exit paths, nearby cycles,
specialized Chow cycles, and off-diagonal normal functions, while separately
testing the first cyclic coherence of the Tate adapter.

This is substantial progress toward a global theory of typed computational
complexes. It is not a proof of the unrestricted Hodge conjecture.

> **Freeze evidence, not ontology.**

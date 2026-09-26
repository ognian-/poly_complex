# Theory281 — a native scalar field, including the missing inverses

ADVISORY receiver-local proof at baseline
`72ab2b6acf701e90971006dad333dd08e0cc8ddf`.
`automatic_promotions=0`; only main adjudication changes the atlas.
The construction arose from the inherited native completion before new
literature intake. No mirrored source was needed or consumed.

## 1. Receiver and advance

Retain the actual algebraic solid category and specified constructions:

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad
E=\operatorname{Rlim}_m\iota(B/t^m),\quad R=E[1/t],
\quad C=\mathbb Z[[t]][1/t],
\]
\[
U=\operatorname{Rlim}_n E/2^n,\quad V=U[1/t],\quad
W\simeq\mathsf QV\ne0,\qquad
\mathscr D=\mathbb Z_2[[t]][1/2,1/t].                 \tag{1}
\]

Here quotients are native cofibers; the tower reductions are those in
Theory280, not multiplication maps in the wrong variance. The inherited
exact reflector Q kills every finite R-cell object. Theory280 and its
independent review supply the faithful coherent D action on W, compatible
with the specified Q2 action, and its lift to

\[
\mathcal A=\operatorname{RHom}_{\mathcal K_{\mathbb F}}(W,W),
\quad \mathbb F=\mathbb Q(\beta),\quad
X_r=(W^{\oplus r},\beta I+J_r),\quad r\ge1.          \tag{2}
\]

The new theorem is stronger than identifying units already in D:

\[
\boxed{\text{Every nonzero }d\in\mathscr D\text{ acts invertibly on }W.}
\tag{3}
\]

Consequently the given action extends coherently and faithfully to

\[
\boxed{\mathscr L=\operatorname{Frac}(\mathbb Z_2[[t]])
=\operatorname{Frac}(\mathscr D)
\ \lhook\joinrel\longrightarrow\ H^0(\mathcal A).}  \tag{4}
\]

In particular the missing inverse of `1-t/2` in Theory280 is now an actual
native map. It is obtained by a finite-cell cofiber argument, not by summing
its unbounded-denominator series inside the old native completed algebra.
We neither compute all of A nor prove L central in A. Its embedding in
Q2((t)) is proper, and no arbitrary Q2((t)) action or geometric/perfectoid
realization is supplied.

## 2. Derived completion lemma with its actual maps

For an object X in the inherited stable algebraic category, put

\[
T_2X=\operatorname{Rlim}(\cdots\xrightarrow2X\xrightarrow2X),
\qquad\Lambda_2X=\operatorname{Rlim}_n X/2^n.
\]

The quotient-reduction tower fits into a tower of triangles whose domain
transition is multiplication by 2 and whose target transition is identity.
Taking limits gives the actual natural triangle

\[
T_2X\longrightarrow X\longrightarrow\Lambda_2X.       \tag{5}
\]

If `2^N=0` on X, then T2X=0. Indeed its product model is the fiber of
`1-S` on the product of copies of X, with `(Sx)_j=2x_{j+1}`. Here S^N=0,
so `1+S+...+S^(N-1)` is a two-sided inverse of `1-S`. This argument uses
the actual annihilation of the object, not merely annihilation of its
observed sections. Since limits commute, it follows that

\[
X=\operatorname{Rlim}_m X_m,\quad
2^{N_m}X_m=0\quad\Longrightarrow\quad
X\xrightarrow\sim\Lambda_2X.                         \tag{6}
\]

No common bound on N_m is needed. The comparison in (6) is the unit map
in (5), so it can be used in a commuting diagram of native quotients.

## 3. A finite-cell cofiber supplies genuinely new inverse maps

Let

\[
c(t)\in\mathbb Z[[t]],\qquad c(0)=2^v,
\quad v\in\mathbb Z_{\ge0}.                           \tag{7}
\]

The action of c on E is the actual multiplication from its section
algebra, and on the m-th quotient it is multiplication by its truncation
c_m. Since `1+t` is already a unit modulo t^m,

\[
A_m=B/t^m=\mathbb Z[t]/t^m.
\]

In the basis `1,t,...,t^(m-1)`, multiplication by c_m is triangular with
diagonal 2^v. Its determinant is `2^(vm)`, so it is injective and its
cokernel H_m is a finite 2-primary group, killed by `2^(vm)` by the
adjugate identity. For v=0 the cokernel is zero. The ordinary derived
cofiber is exactly H_m in degree zero; its native algebraic realization
is therefore the native cofiber of that multiplication. This uses the
inherited exact realization iota, not a section-conservativity assertion.

Finite cofibers commute with limits in a stable category. All quotient
maps and multiplications are the actual compatible ones; hence

\[
E/c\simeq\operatorname{Rlim}_m\iota(H_m),\qquad
E/c\xrightarrow\sim\Lambda_2(E/c)                     \tag{8}
\]

by (6). This accommodates arbitrary infinite c; no monicity, finite
polynomial presentation, or unjustified exchange with t-localization is
used. Commuting only finite cofibers with the 2-completion limit gives

\[
\Lambda_2(E/c)\simeq(\Lambda_2E)/c=U/c.               \tag{9}
\]

The composite (8)--(9) is induced by the canonical map E->U. Now localize
at t, an exact operation, to obtain the actual comparison equivalence

\[
\boxed{R/c\xrightarrow\sim V/c.}                     \tag{10}
\]

The source of (10) is the cofiber of a map R->R, hence is finite R-cellular.
Applying Q shows `cofib(c:W->W)=Q(V/c)=0`. Thus c acts invertibly on W.
Compactness or any conservation property of sections is unnecessary in
this new step; the faithfulness input remains the reviewed Theory280 proof.

The smallest nontrivial example is `c=2-t`. Here H_m=Z/2^m, with the
ordinary reductions obtained by evaluation t=2. Thus E/(2-t) is its
native inverse limit, and V/(2-t) is exactly the finite R-cell R/(2-t).
On W, `2-t`, and therefore `1-t/2`, is an equivalence. On V it is not an
equivalence: its cofiber R/(2-t) has nonzero sections Q2. The new inverse
belongs to the invisible quotient; it is not falsely lifted back to V.

## 4. An elementary integral associate for every 2-adic series

Here is the needed all-coefficient fact with an explicit recurrence;
no Weierstrass preparation or nonconstructive coefficient approximation
theorem is invoked.

Let `f=sum f_n t^n` lie in Z2[[t]], with f0 nonzero, and write
`f0=2^v a` with a in Z2^times. Set

\[
q_0=a^{-1},\qquad c_0=2^v.
\]

Suppose q_0,...,q_(n-1) have been defined in Z2. Put

\[
s_n=\sum_{i=1}^n f_iq_{n-i},\quad
c_n\in\{0,1,\ldots,2^v-1\},\quad c_n\equiv s_n\pmod{2^v},
\quad q_n=(c_n-s_n)/f_0.                               \tag{11}
\]

The residue representative exists uniquely, and q_n belongs to Z2 since
the numerator is divisible by 2^v. For v=0, the representative set is
`{0}`. Coefficient comparison, including n=0, proves

\[
\boxed{f(t)q(t)=c(t),\quad
q\in\mathbb Z_2[[t]]^\times,\quad
c\in\mathbb Z[[t]],\quad c(0)=2^v.}                  \tag{12}
\]

This is an infinite exact recursive construction, not a finite oracle
for arbitrary 2-adic inputs. It only uses finite coefficient sums at each
stage. The resulting integral coefficients after the constant term even
belong to one finite digit set; no archimedean convergence is needed.

By (10), c acts invertibly on W. The supplied D action already makes q
invertible, since its inverse is in Z2[[t]]. Thus f=c q^(-1) acts
invertibly. A general nonzero d in D can first have its finite t-pole and
bounded 2-denominator cleared, and then its lowest nonzero t-power removed.
The remaining f has nonzero constant term. The removed powers of 2 and t
already act invertibly. This proves (3) for every nonzero d.

## 5. Coherent field action, strictness, and a retained growth guard

The original object is a coherent ordinary D-module in the algebraic
native category. By (3), it is local for multiplication by every nonzero
element of D. The universal property of ordinary ring localization gives
a coherent L-module structure restricting to the given one. Equivalently,
use the derived localization tensor; its unit on W is an equivalence
precisely because all these multiplication maps already are equivalences.
This justifies simultaneous action and all fraction relations, not only
individually chosen inverse homotopies. In the nonzero object W the unital
field map is faithful; alternatively clear a denominator and apply the
inherited faithful D action. The joint action commutes coherently with the
specified F action, so it lands in H^0(A) as in (4).

The usual formal Laurent expansion is an injective field map
`L -> Q2((t))`. The inverse

\[
(1-t/2)^{-1}=\sum_{n\ge0}2^{-n}t^n                     \tag{13}
\]

is in L but not D, because its coefficients have no uniform lower
2-adic valuation bound. This proves strict enlargement. Expression (13)
describes the field element under the formal embedding; it is not the
construction of its native inverse.

There remains an exact separator from the full formal Laurent field.
Every element of L has coefficients whose valuations admit an affine
lower bound, after a finite Laurent shift. To see this, write it, after
such a shift, as f/g with f,g in Z2[[t]] and g0 nonzero, and set
`k=v_2(g0)>=0`. If `g^(-1)=sum b_n t^n`, its recurrence gives

\[
v_2(b_n)\ge-(n+1)k                                   \tag{14}
\]

by induction: `b0=g0^(-1)` and
`b_n=-g0^(-1) sum_(i=1)^n g_i b_(n-i)`. Multiplying by integral f
preserves the displayed lower bound. Clearing a finite scalar or Laurent
power changes only the affine constants. Consequently

\[
\sum_{n\ge0}2^{-n^2}t^n\in\mathbb Q_2[[t]]
\setminus\mathscr L.                                 \tag{15}
\]

An affine bound is only a necessary condition here; its sufficiency is
not claimed. Formula (15) excludes this series from the constructed scalar
field, not from the unknown full native endomorphism algebra.

## 6. Scalar jets now have an exact native unit criterion

The coherent field action supplies faithful maps, compatible with the
inherited arithmetic filtration,

\[
\mathscr L[u]/u^r\ \lhook\joinrel\longrightarrow\
H^0\operatorname{RHom}_{\mathcal K[z]}(X_r,X_r),
\qquad u\longmapsto J_r.                              \tag{16}
\]

Faithfulness is detected by each superdiagonal after forgetting
z-equivariance, using (4); joint action supplies coherent equivariance.
For `a(u)=a0+...+a_(r-1)u^(r-1)`, the actual native map is an equivalence
if and only if a0 is nonzero. If a0 is nonzero, write `a=a0(1+n)` with
n nilpotent and use the finite inverse

\[
a^{-1}=a_0^{-1}\sum_{j=0}^{r-1}(-n)^j.                \tag{17}
\]

If a0=0 the map is nilpotent, so it cannot be invertible on the nonzero
object W^r, even in a larger uncomputed endomorphism algebra. Thus this is
an exact native equivalence criterion for the supplied scalar jet maps,
not just a criterion for invertibility within the smaller subalgebra.

The centralizer of J_r inside the supplied scalar matrix algebra M_r(L)
is exactly the upper Toeplitz algebra L[J_r]. Indeed `HJ=JH` recursively
forces zero entries below the diagonal and equal entries on each
superdiagonal, leaving r free parameters. This classifies only those
underlying maps whose entries are in the supplied L. It does not classify
all native maps, eliminate higher maps or internal negative degrees of A,
or assert L centrality in A. The Theory279 compositional dg model retains
its unknown native coefficient algebra.

## 7. Evidence, hostile controls, and successor

`apoly/theory281_solid.py` and `test_theory281_solid.py` provide exact
finite companions: the integral-associate recurrence on rational 2-adic
inputs; triangular multiplication, its determinant and adjugate annihilator;
nilpotent tower inverses; the t=2 quotient comparison; missing-in-D inverse
prefixes; scalar-jet units and centralizers; and valuation growth separators.
The design is frozen before its receipt. These are one mathematical family,
not independent examples of a native category or a proof by sampling.

The main proof depends on actual cofiber diagrams. Equal section groups
would not prove (10). Replacing a native limit by a discrete ordinary
module, commuting t-localization across completion, demanding a finite
degree polynomial c, or promoting finite truncations to arbitrary 2-adic
or native truth are explicitly rejected shortcuts.

Root owns independent reconstruction, source and halo lanes, trajectory
assessment and admission. No source mirror mutation, atlas mutation,
historical replay, model training or benchmark discharge is performed by
this lane. Fixed-E outer exchange and the geometric receiver gap remain
unchanged. The sharp successor is now the centralizer of the actual L
action in A, or a genuinely new class of endomorphisms outside it, rather
than reasking whether a nonzero element of D has an inverse.

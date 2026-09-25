# Theory267 — central support is not a lossless receiver

Authority: mathematical arguments below, with exact polynomial/matrix checks;
not a proof of the Hodge conjecture or of nonvanishing of the Theory266 central
Chow image. The original split-octic family is retained throughout.

## A projective counterexample and the lost exceptional class

Consider the projective quadric family
\[
 Q_s=\{xy-z^2+s^2w^2=0\}\subset\mathbf P^3\times\mathbf A^1_s.
\]
For s≠0, the lines L±={x=0,z=±sw} are in opposite rulings. Their difference
A=L+−L− is primitive and nonzero: on the smooth quadric, each ruling has
self-intersection zero and their mutual intersection is one, so A²=−2.
The coordinates a=z−sw, b=z+sw give the trivialization xy=ab over Gm;
monodromy on the ruling difference is therefore the identity. The
decomposable higher cycle Xi=A·{s} has Kummer branch [A]≠0 in nearby
coinvariants (up to the explicitly chosen Tate/positive-loop normalization).

Both flat line closures specialize to the same line L0={x=z=0} in the quadric
cone Q0. Hence the localization boundary of Xi on this original model is
literally L0−L0=0 in CH1(Q0). This is not merely a zero numerical observer.
The total space has an isolated conifold singularity at ([0:0:0:1],0).
Consequently nonzero nearby Kummer branch does **not** imply nonzero Chow
boundary on a singular original central fibre.

The defect can be recovered explicitly. Blow up the coherent ideal
I=(x,z−sw) of the Weil divisor closure of L+. This is projective; away from
the conifold that divisor is Cartier and the blowup is an isomorphism. Near
the vertex, set w=1 and a=z−s,b=z+s. The proper blowup charts are

\[
 x=au,\quad b=uy,\quad s=(uy-a)/2;
 \qquad a=xv,\quad y=vb,\quad s=(b-xv)/2.
\]

These are smooth three-dimensional affine charts, and the map to s is
smooth in each chart. The exceptional fibre E is a projective line; the
central surface is the minimal resolution F2 of the quadric cone.
In the first chart the strict L+ surface is a=0, whose central divisor
uy=0 is the sum of the strict transform of L0 and E, with multiplicity one
each. The strict L− surface is u=0, whose central divisor is only that same
strict transform of L0. Thus

\[
 \partial\widetilde\Xi=[E]\ne0,\qquad \pi_*[E]=0\in CH_1(Q_0).
\]

Nonvanishing is algebraic: a relatively ample line bundle of this projective
blowup has positive degree on E. Equivalently E²=−2 on F2. This is a
**native exceptional-support residual** of the contraction, not a formal
filler, and not a fractional-dimensional cell. The nearby smooth fibres
and the Kummer class were unchanged. A receiver which retains only the
coarse central pushforward loses exactly the displayed example.

The same obstruction occurs in the benchmark's numerical bidegrees without
changing the argument: take Q_s×P² and the external product A×h, with h the
hyperplane divisor on P². Its Kummer product lies in CH³(fourfold,1), its
nonzero nearby class lies in H⁴, its coarse central boundary is zero, and
its resolved boundary is E×h≠0. Künneth and a product ample intersection
detect nonvanishing. This matches the indices (p,n,d)=(3,1,4), but is **not**
the split octic or a proof that its particular boundary vanishes.

The smooth-total-space hypotheses of regulator specialization theorems
therefore matter independently of smoothness of punctured fibres. The
source review in `theory267-hodge-source-review.md` records the exact scope;
the explicit counterexample does not depend on extending those theorems.

## The actual octic: sixteen lines and 128 distinguished points

Use the signed version of Theory248 equation (10), inherited by the plane
cover and join constructions:
\[
 F_t=x_0^8+x_1^8+t x_0^4x_1^4-x_2^8
     +x_3^8+x_4^8-t x_3^4x_4^4-x_5^8.
\]
The all-plus version differs by fixed eighth-root rescalings, not by a new
deformation. At t=2, the spatial gradient vanishes exactly when

\[
 x_2=x_5=0,\quad x_0^4+x_1^4=0,\quad x_3^4-x_4^4=0.
\]

Indeed the two derivatives in the first block are 8x_i³(x0⁴+x1⁴), and
similarly in the second block. If both block coordinates vanish its quartic
also vanishes, so this argument misses no endpoint. Each block supplies
four distinct projective points. Their joins are sixteen distinct lines,
meeting only at the eight block endpoints, with incidence graph K4,4.
This graph is an incidence summary, **not** the homotopy type of the union
of complex projective lines and not a chain model for the octic itself.

For the original t-family, the additional total-space derivative is
C=x0⁴x1⁴−x3⁴x4⁴. On a line write x1=λ,x4=μ; then C=−λ⁸−μ⁸. It is nonzero
at either endpoint and has eight simple zeros in the interior. The original
total space therefore has exactly 128 singular points over t=2, not the
whole central singular locus. The other collision t=−2 is separate.

After the *actual* Theory265 cover R⁸=1−t²/4, t is an analytic function of
R near t=2. Set A=x0⁴+(t/2)x1⁴ and B=x3⁴−(t/2)x4⁴. Exactly,

\[
 F_t=A^2+B^2-x_2^8-x_5^8+R^8(x_1^8+x_4^8).
\]

On each line interior x1=1, with η=x4≠0, the quartic coordinates are étale
locally invertible. With U=A+iB,V=A−iB,z=x2,w=x5 the completed local model is

\[
 UV-z^8-w^8+R^8(1+\eta^8)=0.
\]

All sixteen lines are now in the singular locus of the covered total space
over R=0. The 128 points η⁸=−1 have a vanishing coefficient and must not be
treated as generic line interiors; the eight endpoints need other charts.
At a generic interior point the coefficient is a unit and can be absorbed
into R after a local choice of eighth root. That normalization is unavailable
at those distinguished points. This supplies concrete strata for the next
ambient resolution/support calculation, not that resolution itself.

## A reusable finite-dimensional support-descent test

Let c:V→W and ℓ:V→Q be *supplied rational linear maps*. A detector ℓ descends
to im(c) precisely when ℓ vanishes on ker(c). Necessity follows by applying
any descended detector to c(v)=0. Conversely define barℓ(c(v))=ℓ(v);
the kernel condition proves independence of the lift. An extension from
im(c) to all W exists over Q but is not canonical.

The exact producer computes a kernel basis, the residual row ℓ|ker(c), and
either an explicit lost witness or a chosen extended detector whose product
with c is checked. For F2, in basis (E,F), the contraction has row (0,1).
A detector with nonzero value on E cannot descend to this coarse row.
This linear kernel is useful for prospective support adapters, but **does not
compute Chow groups, nearby cycles or a geometric specialization map**.

## Consequences and successor

Theory266's nonzero nearby class is intact. The hoped-for implication to
its coarse central Chow boundary is invalid without extra geometry. The
correct next object should retain exceptional support, together with its
proper pushforward and nearby comparison, rather than silently discarding
the kernel of contraction. For the actual octic, resolve the three distinct
local strata above and track the actual joined divisor through them.
No claim is made that its central boundary is zero or nonzero, or that this
one split-family class spans the Hodge classes of a general octic.

# Theory314 — invariant does not mean Kähler-realizable

The Fogarty source2609.21043 concerns the difference between Kähler and
reflexive differentials at finite-quotient singularities. A representation
free AWAY FROM the origin is not an everywhere-free action. This exact
fixture corrects wave40's overbroad wording and its identification with an
unrelated logarithmic-sheet response.

Let mu2 act on A2 by(x,y)->(-x,-y), over Q or C. The quotient ring is
Q[u,v,w]/(uw-v^2), with u=x^2,v=xy,w=y^2. Give x,y,dx,dy weight1.
All four weight2 forms x dx,y dx,x dy,y dy are invariant. Quotient Kähler
differentials have weight2 image spanned by

    du=2x dx, dv=y dx+x dy, dw=2y dy.

Only constant coefficients occur in this weight, so this is the FULL image,
not an arbitrary submodule truncation. It has rank3. The invariant
eta=x dy-y dx lies outside it: the linear functional(-coefficient(y dx)
+coefficient(x dy)) vanishes on the image and evaluates to2 on eta.
Thus the weight2 cokernel is one-dimensional.

On the smooth locus of this normal quotient eta descends, and its reflexive
extension exists; the obstruction is specifically realization by Kähler
differentials at the singularity. Moreover d eta=2 dx wedge dy, so eta is
not closed and is NOT itself a de Rham or Hodge cohomology class.

In fact the missing condition is exact in this small receiver. A general
weight2 invariant form a x dx+b y dx+c x dy+d y dy is closed precisely when
c=b, which is also precisely its Kähler-image condition. When this holds,
the descended form is d(a u/2+b v+d w/2). Thus closedness restores native
realization in this weight. It does not prove the analogous statement in
higher weights or for arbitrary quotient singularities.

For comparison, A1/mu2 is smooth: every invariant polynomial one-form
x^(2k+1)dx equals u^k du/2. On Gm/mu2 the same identity holds for all integer
k; the action there is genuinely free and the quotient is finite étale.
These are native positive controls for descent, not exceptions hidden by
the word invariant. The finite computation is independent of the source's
general quotient-singularity theorem and does not compute all higher-weight
cotorsion or all possible singularities.

The active finite and quotient receipts are their `-v2.json` files. Earlier
development receipts are preserved; v2 additionally exposes the exact
closedness/image law and uses rational polygon area arithmetic.

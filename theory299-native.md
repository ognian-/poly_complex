# Theory299 native packet — moved faces, conormal localization, nonformal receiver

Advisory work at `f6fd138c5e17d24dfd21a8561d6e4bf4207ba5cd`.
`automatic_promotions=0`. The actual native fields/algebra/receivers and the
integral cubical sign convention are inherited from Theories291–298.

## 1. A genuinely moved integral product, with its unpaid comparison exposed

Let C=(t,((t+1)/(t-1))²), and set

    C'=(t,((t+2)/(t-2))²).

These are actual integral graph curves in (P1 minus {1})². With affine cube
coordinate x=z/(z−1), their equations are respectively

    P(x,y)=y((2x−1)²−1)−(2x−1)²,
    Q(x,y)=y((3x−2)²−(2−x)²)−(3x−2)².

The product C×C' is admissible for the full affine four-cube staircase:
every simplex-face pullback meets the codimension-two product properly.
More generally, the same exact check proves this for the four-member family
C_m×C'_n, 1≤m,n≤2, where C'_n=(t,((t+2)/(t−2))^(2n)). No all-power
admissibility assertion is inferred from this bounded family.
The exact companion exhausts the 151 different affine face-identification
patterns: 16 vertices, 65 one-variable, 55 two-variable, 14 three-variable,
and one four-variable pattern. A staircase face sets coordinates to 0, 1,
or equal free parameters in ordered blocks. Renaming those blocks does not
change complex-algebraic dimension, giving precisely the tested patterns.
For two nonconstant polynomials, a common irreducible factor is exactly the
height-one obstruction; a nonzero constant gives the empty intersection.
The companion therefore tests coprimality, with the zero/constant cases
handled separately. It is not a sampled real-point test. Coefficients and
multiplicities stay integral; no alternating denominator is inserted.

This pays a **bounded admissible moved input**, not the original monoidal
comparison. Its faces show precisely why. At first-coordinate 0 or infinity,
the second coordinate is 1 and the face is removed. The second zero/pole
faces give

    dC=−2[−1],       dC'=−2[−2]+2[2].

The pole at t=2 is no longer the removed t=1. Hence C'−C is not closed, and
there can be no integral H with dH=C'−C: applying d would contradict the
nonzero displayed divisor. The desired comparison needs explicit boundary
corrections and compatible homotopies, not just a generic-position graph.
No new W or retraction is asserted.

A tempting weaker move fails even at admissibility: replacing f(t) by
2f(t) leaves the staircase edge (r,0,r,0) meeting both factors at r=1/2.
More generally this same edge defeats every nonzero output scaling and
every positive power because the common zero t=−1 does not move. The old
full-diagonal defect is therefore not the only obstruction. The code
retains this new failed repair alongside the successful input stretch.

## 2. A strict enlargement inside the actual right-H closure

Put J=I/I² and retain e=[theta,B], u=1−2theta, b in H, s in L,
g=s+bu. Theory298 gives the injected left-H module N=H[Y]e with right
b acting by Y, right theta by 1−theta, and right s by g.
Let K0=F(s,theta) be the **actual subfield** of L and K=K0(b)⊂H.
Let beta be the inherited field conjugation fixing T, so beta(s)=g and
beta(theta)=1−theta. Inverses extend the generator action to K0 because
right multiplication by each nonzero element of H is invertible on J.
Thus every right k in K0 acts on N by the left scalar beta(k).

Since b is transcendental over L, it is transcendental over K0. For every
nonzero q in K0[Y], right q(b) acts as the nonzero polynomial beta(q)(Y).
The actual right-K closure of N is therefore exactly

    N_K = S^(-1) H[Y] e,
    S = beta(K0)[Y] minus {0}.                         (1)

Surjectivity here is onto the specified closure, not all J. Injectivity
is proved by multiplying a finite relation by a common right denominator
and using Theory298's H[Y] injection. This is not arbitrary H[Y]
localization; S is the displayed smaller coefficient-field set.

The enlargement over Theory298's F[Y]-localization is strict. The actual
class e·(b−s)^(-1) corresponds to e/(Y−g). It cannot lie in
H[Y]_(F[Y] minus {0})e. Otherwise a nonzero q in F[Y] would be divisible
by Y−g in H[Y], so q(g)=0. But g=s+bu is transcendental over F, since
b is transcendental over L and s,u∈L with u nonzero. Contradiction.
Consequently that old rational submodule is NOT right-H stable. This is
an exact missing-direction certificate, not a full right-H presentation.
No conclusion about elements of H outside the displayed K is needed.

## 3. A new infinite second-layer family and a parity relation

Define z_i=e B^i e, i≥0, in I². In the actual level-two source-automorphism
receiver rho_lambda from Theory291, which kills the WHOLE I³,

    rho_lambda(z_i)_(0,4)=lambda² (b−lambda/u)^i.       (2)

There is just one two-step ideal path 0→2→4. Each e entry on that path
is lambda, and the intervening diagonal B entry is b−lambda/u. A left
H coefficient acts at index0 by the actual coefficient itself. For a
finite relation sum a_i z_i∈I³, (2) vanishes for every nonzero lambda∈F.
Its highest lambda coefficient is a_M(−1/u)^M, so descending induction
kills every a_i. Therefore

    direct_sum_(i≥0) H[z_i] -> I²/I³

is injective. In particular these are genuine nonzero second-layer
products, not formal tensors of first-layer symbols. This does not show
the multiplication map J tensor_H J -> I²/I³ is injective on everything.

There is also a native right-action parity change. Since
etheta=(1−theta)e exactly and [B^i,theta]∈I,

    z_i theta−theta z_i = −e[B^i,theta]e ∈ I³.         (3)

Right theta is theta on these second-layer classes, whereas it was
1−theta on the first-layer module. A proposed coefficient-central
presentation ignoring degree parity therefore loses actual multiplication
data. The code checks (2) for i=0,…,5 and its resulting lambda degrees
2,…,7; the polynomial argument proves all finite relations. The receiver
proof, not a finite numerical matrix model, supplies native authority.
Ordinary I-adic continuity is inherited; analytic coefficient continuity,
solid realization, whole-algebra faithfulness and a full PBW table remain
unpaid.

## 4. A continuous receiver with a nonzero Massey product

This is a new real receiver, not a relabelling of the torus or native H.
Let M be R³ modulo the integral Heisenberg transformations

    X(x,y,z)=(x+1,y,z+y),
    Y(x,y,z)=(x,y+1,z), Z(x,y,z)=(x,y,z+1).

Their central commutator is Z. The action is free, properly discontinuous
and cocompact; a fundamental cube has these literal twisted face gluings.
The global forms

    a=dx, b=dy, c=dz−x dy,       da=db=0, dc=−ab

are invariant under X,Y,Z (in particular X*c=(dz+dy)−(x+1)dy=c).
They give a finite eight-dimensional real exterior DGA A with dimensions
(1,3,3,1), differential ranks (0,1,0), and Betti numbers (1,2,2,1).
The inclusion A→Omega^infinity(M;R) is a continuous strict DGA map.
It is a quasi-isomorphism without requiring a blanket appeal to a model:
pi1(M) has abelianization Z², hence H¹ has basis [a],[b]; oriented compact
three-manifold duality gives dim H²=2 and dim H³=1. The actual tori y=0
and x=0 pair independently with ac and bc, while integral_M abc=1.
Thus every one of the displayed cohomology bases maps isomorphically.
These standard topological inputs are separate from the finite code.

Take primitives U=−c, V=c, so dU=ab and dV=ba. With convention
representative aV+Ua, the triple product is

    <[a],[b],[a]> = {2[ac]}.                            (4)

It is closed, and its integral over the actual y=0 xz-torus is 2.
The indeterminacy [a]H¹+H¹[a] is zero because a²=b²=0 and ab is exact.
This detects a genuine nontrivial higher product in the continuous receiver,
not merely a nonzero gauge coefficient on an otherwise formal torus.

There is an explicit finite contraction of A onto its cohomology:
projection retains 1,a,b,ac,bc,abc and kills c,ab; inclusion chooses those
representatives; H(ab)=−c and H vanishes on all other basis elements.
Then dH+Hd=1−ip and the side conditions hold. Homotopy transfer followed
by A→Omega(M) gives a continuous finite-arity A-infinity comparison. In
the unshifted convention
m3(x,y,z)=p(H(xy)z−(−1)^|x| xH(yz)) on this closed triple,
m3(a,b,a)=2[ac]. No identification with the older stored shifted gauge
has been made without a sign adapter.

Give Omega(M) its usual complete C-infinity Frechet topology and each
fixed finite tensor length the COMPLETED projective tensor topology.
Take the locally convex DIRECT SUM over lengths, then the product over
nonnegative h coefficients. Wedge, differential, and each finite-arity
map above extend continuously to the relevant completed tensor powers
because their targets are complete. Each finite input length still
produces only finitely many output lengths; coefficientwise h completion
therefore preserves these maps and identities. This specifies analytic
tensor completion at fixed length, unlike the previous algebraic-tensor
receiver, but permits neither an infinite-word product nor h=1 evaluation.

The supplied finite complex is the eight-dimensional DGA with explicit
geometric twisted-face realization. A literal globally ordered simplicial
triangulation and evaluation of the older face-natural cochain gauge on
that triangulation remain unpaid. This is not an atlas cast from the new
smooth receiver to the old simplicial client. Neither native H nor its
I-adic filtration is identified with these real coefficients or central h.

## 5. Validation and authority

The exact companion and four tests check all151 face patterns for each of
the four power pairs (m,n) in {1,2}², retain
both hostile unmoved/output-scale products, check second-layer formulas,
and reconstruct the finite exterior DGA and twisted-face invariance.
The source-automorphism extension, cubical multiplicities, topological
cohomology comparison and functional-analytic extension have the separate
written arguments above. No code receipt is advertised as a proof of
source analytic theorems. Corpus sources are pinned in theory299-corpus;
their moving lemma concerns semialgebraic chains, not algebraic cycle
homotopies, and their nonformality discussion supplies a useful guard,
not automatic authority for this independently computed receiver.

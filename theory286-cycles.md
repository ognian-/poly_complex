# Theory286 — a relative three-surface primitive and its exact collision defect

ADVISORY receiver-local integral cubical calculation for independent review.
Baseline `602b9d734`; design frozen before finite experiments;
`automatic_promotions=0`. The receiver is the SAME rational surface pencil,
not the octic. Coefficients below are integral; inherited Lambda claims
remain rational and no reverse comparison is used.

## 1. The family on the entire admissible parameter locus

Set B=Spec C[a,b,1/(a-b)], c=a-b, and S_B=P1_u x P1_t x B. The maps

    x=u/c^2, v=(t-a)/(t-b),
    u=c^2 x, t=(bv-a)/(v-1)                          (1)

are an algebraic B-isomorphism with P1_x x P1_v x B. The determinant
of the second fractional-linear map is a-b, a unit on B; every projective
chart is included. Therefore the exact Theory285 surfaces

    Gamma=graph(x,v),
    W1 on {x=infinity}, z=v,
    W2 on {v=0}, z=x,
    W_C: w=(s-1)/(s-z)                               (2)

form products over B in these coordinates. They are flat, and their
intersections with every cube face are products of the complete
Theory285 face calculations. Thus (2) is a fibrewise admissible RELATIVE
two-cube chain, not a merely fibrewise existence result. With
partial=partial_s^0-partial_s^infinity-partial_w^0+partial_w^infinity,

    partial(Gamma+W1+W2)=Z
      =[u=0,v]+[u=infinity,1/v]+[t=a,c^2/u]+[t=b,u/c^2]  (3)

modulo degenerates. Before quotient the difference is

    -2[{u=infinity,t=b} x square]
    -2[{u=infinity,t=a} x square].                   (4)

The two sections in (4) are distinct on B. No inverse graph is replaced
by a negative graph in a free chain group. Formula (3) bounds the literal
corrected chain throughout the whole finite a!=b parameter locus.

## 2. Close the SAME family across c=0

Let y=t-b, retaining b as a spectator, and extend to c in A1. It suffices
to write the equations over M=P1_u x P1_y x A1_c; taking the product
with A1_b changes no face dimensions or coefficients. Write
u=[U0:U1], y=[Y0:Y1], s=[S0:S1], w=[W0:W1]. In square=P1\{1},
S0-S1 and W0-W1 never vanish. Put

    A=W0*S0-W1*S0+W1*S1.

The schematic closures of the SAME three generic cycles are

    Gbar: U0*S1-c^2*U1*S0=0,
          Y0*(W0-W1)+c*Y1*W1=0;
    W1bar: U1=0,
           Y0*(S0-S1)*(W0-W1)+c*Y1*W0*S1=0;
    W2bar: Y0-c*Y1=0,
           c^2*U1*A-U0*W0*S1=0.                    (5)

There is no added vertical component in these closures. For Gbar the
second equation uniquely determines y as a projective point from c,w;
the first is the primitive graph equation u=c^2 s. For each Wi the
remaining equation is primitive and linear in the homogeneous base-curve
coordinate over C(c,s,w), with coprime coefficients: for W2,
gcd(A,W0*S1)=1, and for W1 the excluded cube divisors are units. The
generic graph is integral and the polynomial has no factor supported at
c=0. These are integral closures, flat over C[c] because their coordinate
modules have no c-torsion (indeed no nonzero C[c]-torsion).

Flatness does not imply relative Bloch admissibility. The special fibres
below retain every component and its multiplicity.

## 3. Exact flat special fibres: no cancellation of the bad faces

Let P0=(u=0,y=0), Pinf=(u=infinity,y=0), and define two surfaces

    V_s={y=0,s=infinity} x P1_u x square_w,
    V_w={y=0,w=0} x P1_u x square_s

inside S_0 x square^2, with the redundant coordinate notation interpreted
as fixing only the displayed y and cube coordinate. At c=0, (5) factors as

    Gbar_0: U0*S1=0, Y0=0;
    W1bar_0: U1=0, Y0=0;
    W2bar_0: Y0=0, U0*W0*S1=0.

All factors are distinct and simple at their generic points. Consequently

    Gbar_0=P0 x square^2 + V_s,
    W1bar_0=Pinf x square^2,
    W2bar_0=P0 x square^2 + V_s + V_w,
    Bbar_0=2(P0 x square^2)+(Pinf x square^2)+2V_s+V_w.  (6)

The point-times-square^2 terms are admissible degenerate cycles. V_s and
V_w are each contained in a codimension-one face, and have dimension two
there instead of the allowed one. Their coefficients in (6) are +2,+1;
they do not cancel. They are NOT elements of the Bloch group on S_0 at
all, so cannot be discarded as degenerates in that group. This is the
exact collision face-excess residual of the specified family.

For comparison the flat closure of the one-cube chain Z has fibre

    Zbar_0=3(P0 x square)+(Pinf x square)
       +[y=0,z=0] x P1_u+[y=0,z=infinity] x P1_u.    (7)

The last two curves lie wholly in faces and again fail fibrewise
admissibility. Formula (7) is a flat cycle limit, NOT a Bloch chain on S_0.
It is invalid to claim partial(Bbar_0)=Zbar_0 in that complex.

## 4. The total-space cycles ARE admissible, with a vertical raw residual

There is nevertheless a stronger, different valid extension. Consider
(5) as codimension-two cycles on M x square^2, where dim M=3. They have
dimension three. All single faces have dimension at most two and all
double faces at most one, even at c=0. The following full divisor table
also computes the otherwise easily missed multiplicities.

Let V={c=0,y=0} x P1_u x square be the vertical one-cube cycle on M.
Let D_b={u=infinity,y=0} x A1_c x square and
D_a={u=infinity,y=c} x square. All three are genuine degenerate cycles
on M, pulled back from codimension-two curves in M. Write bars for the
closures of the indicated one-cube graphs; X_a is graph(x) on y=c and
X_b is graph(x) on y=0. Then

| total surface | s=0 | s=infinity | w=0 | w=infinity |
|---|---|---|---|---|
| Gbar | bar[u0,v] | bar[uinf,v]+2V | X_a | X_b |
| W1bar | bar[uinf,1/v] | D_b | D_b | bar[uinf,v] |
| W2bar | bar[y=c,1/x] | D_a+2V | D_a+2V | X_a |

For example Gbar at s=infinity has equation c^2*U1=0, so its vertical
component is multiplicity TWO, not one. W2bar has the same c^2 factor
on each of its middle faces. This table follows from the homogeneous
equations; nothing is inferred solely from generic points.

The double faces of Gbar impose u=0 and y=c or0, or impose y=c or0
and c^2 U1=0. Their components are curves. W1bar's double faces impose
u=infinity and y=0 orc, again curves. W2bar's double equations are
c^2 U1, -U0, -c^2 U1, c^2 U1 for the ordered pairs
(s,w)=(0,0),(0,infinity),(infinity,0),(infinity,infinity).
Each defines curves on {y=c}, with the c=0 multiplicity two retained.
Thus EVERY face is proper on the total space M.

Applying the signed differential to the complete table gives, before the
degenerate quotient,

    partial Bbar - Zbar = -2D_b -2D_a -6V.            (8)

The -6V is the precise vertical raw-boundary correction: one -2V from
Gbar and two -2V from W2bar. It vanishes in z^2(M,1), because V is a
degenerate cycle ON M. Hence

    partial Bbar=Zbar in z^2(M,1), [Zbar]=0 in CH^2(M,1). (9)

This does not contradict (6)-(7). Total-space admissibility allows a
vertical face component of dimension two; fibrewise admissibility would
require dimension one. A cycle can belong to the total-space Bloch complex
without lying in the subcomplex on which literal fibre restriction is
defined and commutes with faces. The two distinct coefficient patterns
(6) and (8) are both necessary; flat-special-fibre multiplicity one does
not remove the c^2 face-intersection multiplicity two.

## 5. Authority, falsifiers and successor

The source `2311.07567v2/source/main.tex:105-112`, read after blind
release and pinned read-only, supplies the proper-face/degenerate cubical
definition. Lines804-811 supply only the ONE-WAY Bloch-to-Lambda map;
no inverse or conjectural quasi-isomorphism is used. The integral face
identities, flat family, component factorization and -6V calculation are
new receiver-local derivations, not results quoted from the rational source.

The exact SymPy companion checks the homogeneous faces, factorization,
parameter determinant and raw-chain coefficient arithmetic. The written
argument separately supplies integrality, flatness, dimensions and the
geometric meaning of all degeneracies. Falsifiers include a missing
infinity component, losing a factor c^2, confusing total and relative
admissibility, or treating V_s/V_w as degenerate Bloch cycles on S_0.

The remaining task is a different relative moving/correction family whose
special fibre meets every cube face properly, with an explicit comparison
to (5) and its vertical term. No canonical chain specialization, modulus
adapter, regulator nonvanishing or alteration of the old inadmissible
graph(ell,f) is asserted. An abstract specialization on higher-Chow
homology is not ruled out; the displayed class is already zero. The
obstruction here is to the literal uncorrected fibre chain, with its
complete exact excess and total-space boundary now visible.

# Theory295 — an all-arity contraction constructor and its completion obstruction

Baseline `c4996fefc4a6a92a3be6655652651d16dc997d08`. Advisory receiver-local
proof packet; main adjudication alone changes the atlas. Coefficients are Q;
`automatic_promotions=0`. The frozen blind packet predates this work.

## 1. Result and scope

There is an explicit strictly unital, identity-linear A-infinity isomorphism
from the transferred Whitney structure to the ordered Alexander-Whitney (AW)
structure on interval and triangle cochains, at **every finite arity**. It
extends the literal Theory294 components f1,...,f5 and their inverses. It is
natural under increasing face inclusions and therefore glues on each named
finite ordered complex with pure interval or triangle facets, including the
already realized tetrahedral real sphere. No new arity-specific linear system
is solved. The constructor kills a normalized obstruction with an explicit
chain contraction.

The resulting maps are inverse differential coalgebra maps on the full
direct-sum tensor coalgebra, including its empty word. They preserve every
vertex augmentation, hence restrict to the corresponding reduced augmented
bar coalgebras. The infinite-product completion is a different question:
the interval map is **not continuous for the decreasing word-length
filtration**, by the exact obstruction in section 6.

No arbitrary simplex dimension, vertex-permutation naturality, geometric
partial-cochain comparison, enriched colax realization, strict magma-law
transport, algebraic-cycle map, or standing benchmark discharge is asserted.

## 2. Close the inherited all-polynomial contraction gap

Theory290 checked the triangle operator identities only through polynomial
degree three. That finite certificate is not an all-polynomial theorem. Here
is a direct reconstruction for the exact implemented operator.

Write lambda_i for barycentric coordinates on the oriented triangle, W_ij
for lambda_i d lambda_j-lambda_j d lambda_i, and let h_i integrate a form
along the vertex-to-point path v_i+t(x-v_i). Put

    H = sum_i lambda_i h_i - sum_(i<j) W_ij h_j h_i.

The fundamental theorem along a path gives d h_i+h_i d=1-evaluation_i.
For a polynomial one-form alpha, write A_i=h_i alpha and
c_ij=integral_[v_i,v_j] alpha. Stokes on the oriented triangle [v_i,v_j,x]
gives

    h_j h_i(d alpha) = A_j-A_i+c_ij.                    (1)

The barycentric identity

    sum_(i<j) W_ij(A_j-A_i) = sum_i d lambda_i A_i

then gives (dH+Hd)alpha=alpha-sum W_ij c_ij=alpha-WI alpha.
For a polynomial two-form alpha, put B_ij=h_j h_i alpha. Now
d B_ij=h_i alpha-h_j alpha, and oriented decomposition into the triangles
[0,1,x], -[0,2,x], [1,2,x] gives

    B_01-B_02+B_12 = integral_[0,1,2] alpha.             (2)

Expanding dH, the d lambda_i h_i terms cancel the W_ij d B_ij terms, leaving
alpha-2 dx wedge dy integral alpha=alpha-WI alpha. For a zero-form a,
H da=sum lambda_i(a-a(v_i))=a-WI a. These statements hold on the geometric
triangle by integration and hence as polynomial identities over Q, not only
up to a fixed polynomial degree.

Restriction to a face kills every lambda_i and d lambda_i outside that face;
remaining radial paths stay in the face. Thus H is face-natural in all
polynomial degrees. This proves IH=0: H of a one-form vanishes at vertices,
and H of a two-form restricts to zero on each edge. On Whitney edge forms,
h_l W_ij=delta_li lambda_j-delta_lj lambda_i, so HW_ij=0. On the Whitney top
form 2 dx wedge dy, the two sums vanish directly using
(B_01,B_02,B_12)=(lambda_2,-lambda_1,lambda_0) and
lambda_2 W_01-lambda_1 W_02+lambda_0 W_12=0. Hence HW=0 in every cochain
degree. Finally,

    d H^2-H^2 d = (1-WI)H-H(1-WI)=0.

For a two-form H^2 alpha is a closed zero-form and vanishes at the vertices,
so it is zero; in lower degrees it is automatically zero. This proves H^2=0.
The interval identity follows from
H(g dt)=integral_0^t g-t integral_0^1 g. Stokes and the displayed Whitney
forms also give IW=1 and the two chain-map identities.

Thus the native polynomial contraction, including side conditions, is now
established for all polynomial degrees in dimensions one and two. The 72
new exact monomial checks in degrees 4,5,6 independently test (1), (2) and
the operator signs; they are validation, not the source of the quantifier.

## 3. All-arity Whitney operations with the exact shift

Retain |sa|=|a|-1, b1=-d and T(A,B)=(-1)^|A| A wedge B. Put

    L1(a)=Wa,
    Vn(args)=sum_(i=1..n-1) T(Li(first block),L_(n-i)(last block)),
    Ln=H Vn,       b_n^W=I Vn                 (n>=2).      (3)

Every fixed n has finitely many planar binary trees; no polynomial truncation
occurs. On shifted forms D=-d, the same H satisfies DH+HD=WI-1. This is
precisely the contraction convention for the rooted-tree transfer theorem;
the shifted binary product is the T in (3). The unital side conditions just
proved apply. Consequently (3) defines a strictly unital A-infinity structure
at all arities, natural under increasing faces. The code reuses the inherited
unbounded `vertex` recursion but removes the public arity-five restriction.

The transfer input is verified against Cheng–Getzler,
[math/0610912v2](https://arxiv.org/html/math/0610912v2), Theorems 6 and 10,
with the shift conversion above. The source was browsed in its pinned version;
no corpus copy was downloaded or changed. Our polynomial proof avoids relying
on a finite local test or an unconverted printed homotopy sign.

AW has b1=-d, its signed ordered cup product b2, and b_n=0 for n>2.
Its associativity and Leibniz rule follow directly by evaluating the same
front/middle/back face sums. We use both genuine square-zero coderivations.

## 4. Construct every comparison component

Suppose f1,...,f_(n-1) are defined, strictly unital and face-compatible, and
the morphism equations hold below n. Let D be the unary tensor differential
on (sC)^tensor n. For a homogeneous multilinear map U define

    delta U = b1 U-(-1)^|U| U D.

The arity-n equation is delta f_n=R_n, where

    R_n = sum_(k=2..n,j) (-1)^(shifted prefix degree)
              f_(n-k+1)(...,b_k^W(...),...)
          -sum_(i=1..n-1) b2^A(f_i(...),f_(n-i)(...)).     (4)

Only lower f-components occur. Prescribe t_n on every proper face by the
already constructed lower-dimensional f_n; set its top coefficient to zero.
For an interval this is zero. For a triangle its degree-one edge values are
the three actual interval values, and its higher degree-zero output is zero.
All intersections are vertices and agree. Define O_n=R_n-delta t_n.

Three facts about O_n are essential:

1. It is delta-closed. If E=B^A F_<n-F_<n B^W, then
   B^A E+E B^W=0 because both coderivations square to zero. All lower errors
   vanish. Projecting arity n to tensor length one yields delta R_n=0,
   and delta^2 t_n=0.
2. Its output restricts to zero on every proper face, because there (4)
   is the already solved lower-dimensional equation. Thus it lands in the
   top relative cochain line J=C^d(Delta^d,partial Delta^d).
3. It vanishes when any input is the unit. In (4), higher operations on a
   unit vanish. The two binary insertions adjacent to an interior unit
   cancel, with the shifted unit degree -1. At an endpoint the remaining
   insertion cancels the target binary product with f1(unit). Other terms
   have a unit input to a higher f and vanish. The boundary t_n is also
   normalized, and delta preserves that condition because d(unit)=0.

Here n>=6, so all lower normalized identities start from the frozen checked
seed. No claim is made that a lower arbitrary, non-unital seed extends.

Let epsilon evaluate a zero-cochain at vertex 0 and be zero otherwise. Put
q=1-1 epsilon. The explicit cochain cone contraction is

    (s a)[j0,...,j_(p-1)] = a[0,j0,...,j_(p-1)] if 0 is absent,
                            0 otherwise.                 (5)

An alternating-face calculation gives ds+sd=q, s^2=0, s(1)=0, and epsilon s=0.
On the shifted normalized tensor complex (s ker epsilon)^tensor n set
K_n=-s on its first tensor factor. The other-factor differential terms
cancel by the Koszul sign, while the first factor gives

    D K_n+K_n D=1.

Since O_n is normalized, it factors through this complex. Since |O_n|=1
and delta O_n=0,

    delta(O_n K_n)
       =b1 O_n K_n-O_n K_n D
       =-O_n(D K_n+K_n D)=-O_n.

The required component is therefore the explicit formula

    f_n = t_n-O_n K_n.                                    (6)

In desuspended code its top coefficient is
O_n(s q a1,q a2,...,q an); all lower coefficients are the prescribed boundary.
Equation (6) is normalized, leaves every face unchanged, and solves (4).
Induct first in arity, and at each arity from interval to triangle. This
proves existence and termination at every finite arity. The construction is
not unique: it specifies vertex 0 and the first input factor as contracting
choices while preserving the already frozen lower components literally.

## 5. Full direct-sum coalgebra, inverse, augmentation and gluing

On a finite tensor word sum over ordered partitions and apply f to each
consecutive block. Cutting an output word is exactly cutting between blocks,
so the resulting F preserves deconcatenation. It is identity on length one
and its other terms strictly lower length. Therefore F-1 is locally nilpotent
on each finite length, and the finite geometric inverse is a two-sided
coalgebra inverse G. Its Taylor recursion is

    g1=id,
    g_n=-f_n-sum_(2<=k<n, n1+...+nk=n) f_k(g_n1,...,g_nk).  (7)

This agrees with the frozen g1,...,g5. The arity equations imply B^A F=F B^W
on every finite word; multiply by G to obtain the reverse equation. Include
the empty word with F(1)=G(1)=1 and B(1)=0. All sums remain finite on each
element of the direct sum. This is an actual full direct-sum differential
coalgebra isomorphism, not merely a compatible list of bounded receipts.

Every higher f or g has zero degree-zero output, so every vertex augmentation
is preserved. The operations also preserve the augmentation ideals, by their
face restriction to that vertex. Hence F and G restrict to the reduced
augmented bar coalgebras, with their coaugmentation and counit. No assertion
of shuffle-product preservation is needed or made.

Face naturality makes local outputs agree on intersections of the named
ordered facets. Exact gluing checks common values and rejects a mismatch;
joint injectivity of facet restrictions gives all global identities. The
tetrahedral sphere client retains its old radial triangulation and orientation;
only its simplicial Q-cochain comparison now extends to arbitrary finite arity.

## 6. Interval generating series and an exact completion obstruction

On the interval every higher f_n is zero unless all inputs have degree one.
Write f_n(u,...,u)=lambda_n u and beta_k u=b_k^W(e1,u,...,u). Put p1(t)=t
and p_r=H(p_(r-1)dt). The only surviving tree splits in this input shape give
beta_k=integral_0^1 p_(k-1). For P(z,t)=sum_(r>=1) p_r(t)z^r and
C(z)=integral_0^1 P(z,t)dt, the interval formula for H gives

    partial_t P=z+z(P-C),       P(z,0)=0,
    P=z(e^(zt)-1)/(e^z-1),     C=1-z/(e^z-1).              (8)

All these are formal power series over Q, so no analytic convergence enters.
In (6), s(u)=e1. Equation (4) now gives
lambda_n=sum_(k=2..n) beta_k lambda_(n-k+1). The target binary term vanishes
because e1 cup u=0. With lambda1=1 and L(z)=sum lambda_n z^n,

    L-z=C L,        L=e^z-1,        lambda_n=1/n!.          (9)

The inverse scalar series is log(1+z), giving
g_n(u,...,u)=(-1)^(n+1)u/n. Thus the old sixth zero-extension hostile is
repaired by f6=u/720, but no eventual zero extension is possible.

Let F^N be the subspace of words of length at least N. For every N, the word
u^tensor N lies in F^N but its F-image has nonzero length-one projection
u/N!. Hence no N sends F^N into F^2. F is not continuous for this decreasing
word-length topology and cannot extend continuously to the naive product
completion with the same restrictions. Writing an arbitrary infinite tuple
of words into F would require undefined infinite sums in a fixed output
coordinate. This is an exact obstruction for that topology, not a claim that
no differently filtered or analytic completion can work.

An independent naturality hostile survives: under interval reversal r,
r^*f2(u,u)=-u/2 whereas f2(r^*u,r^*u)=u/2. Thus increasing-face naturality
cannot be relabelled as arbitrary vertex-permutation naturality.

## 7. Exact validation, callable boundary and remaining debt

Six tests in `tests/test_theory295_coherence.py` passed in 40.962 seconds.
The companion JSON separates the written all-arity proof from finite tests:
all interval tuples at arities 6 and 7 (729 and 2187), both morphism directions
and both inverse equations; 30 triangle fixtures at each of those arities,
including dense rational inputs, obstruction closedness, B^2 and all edges;
strict units; complete cone basis identities; finite-word bar identities with
empty words and length eight; interval coefficients through arity ten;
native sphere gluing; 72 higher-degree polynomial kernel checks; and receiver,
coefficient, budget, orientation and face-mismatch hostiles.

Nonzero triangle examples from the new constructor are

    f6(u01,u01,u01,u01,u01,u012) = 443/129600 u012,
    f7(u01,u01,u01,u01,u01,u01,u012) = 42223/93312000 u012.

These values are consequences and stress tests of (6), not the theorem's
definition or an exhaustive triangle census. The service accepts literal
homogeneous interval/triangle cochains, an explicit direction, and a declared
integer arity cap from 1 to 12. It verifies the full local equation for the
supplied tuple. The cap is an operational bound, not the mathematical arity
bound. Growth of trees, partitions and rational arithmetic is not constant
cost. The library recursion has no built-in mathematical arity cutoff.

Authority: independently reconstructed receiver-local proofs using the pinned
transfer theorem, plus exact finite computational checks; not Lean verification.
The mirrored papers supply guard challenges, not native ports. Their
all-length transversality domains, colax coherence and augmentation data remain
missing from a geometric-cochain adapter. No completion theorem, enriched
Theorem A application, condensed Kan realization, rigid quotient-ideal theorem,
or benchmark hard gate is inferred from the new bar isomorphism.

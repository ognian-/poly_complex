# Theory316 — actual common-field cycle-class descent

Baseline `09d57415f6b1b75cc084197b85fd40bf785db37b`. The paired blind
packet was frozen before this work or corpus exposure; its Markdown SHA256 is
`a34a255f612eea1d2214e09d46aa77abb97258d0ee1e91b4607d50454360791d`.
This is a receiver-local mathematical derivation with exact companions,
pending main-agent adjudication. `automatic_promotions=0`.

## 1. Result, and the receiver that actually descends

Let K be a number field containing a supplied primitive eighth root zeta,
write i=zeta² and h=zeta-zeta³, so h²=2. Take two actual Theory315 supplied
maps, with every coefficient embedded in K, from the smooth compact curves

    J_u: y²=x³+8x²+8(1+u)x

to smooth cubics with j1728. Let L/K be a supplied finite Galois extension
containing both normalization roots ell_s,ell_t below. On the **literal**
smooth projective fourfold

    X_K = J_us × J_ut × T,
    T: A⁸+B⁸-C⁸-D⁸=0,

there is a pair of actual rational codimension-two cycles B,g*B over L.
Their classes have Gram `4096 d_s d_t I_2` and span the middle rational
Hodge space of the rank-eight H1×H1×N2222 receiver.

The smallest intermediate field of L/K over which any nonzero rational
linear combination of these two classes can be represented by a rational
cycle is exactly

    F = K(ell_s ell_t).                                  (1)

Every combination has an explicit representative over F, obtained by proper
pushforward divided by [L:F]. Over an intermediate field not containing F,
no nonzero combination has such a representative. This is a statement about
realizing these **cycle classes**, not equality of individual Chow generators.
Over K the realizable subspace is therefore either the whole two-dimensional
span or zero. No accidental one-dimensional invariant subspace occurs.

This receiver deliberately precedes the old native quotient X_s,t. Its
extra parameters s,t,c_s,c_t, normalization roots sqrt(c_s),sqrt(c_t),
degree16 curve channels and degree64 resolution are not supplied over K by
this packet. Their descent is not inferred. The numerical agreement with
the old native Gram scale is not an identification of the two carriers.

## 2. All fixed correspondence geometry is defined over K

The necessary inherited Theory313 correspondence is retained as actual
geometry, not reconstructed from its Gram. On

    Q: x⁸-y⁸=z⁸, Q': u⁸-v⁸=w⁸,
    p: Q -> E, q=h x²y²/z⁴, R=(x⁸+y⁸)/z⁸,
    E: R²=1+q⁴,

and analogously on Q', both maps have degree16. The resolved Fermat-product
map is the inherited degree8 map

    chi: Q×Q' --> T, [A:B:C:D]=[xw:zv:yw:zu].

Its base ideal and blowup are defined over K (indeed over Q before the
elliptic maps). The coefficient in p is h; no separate eighth root of4
is needed here because the old expression used that root only through its
square. The pointed H1 projector on E may use the K-rational point (0,1).
The complete-orbit surface projector p_N for

    N={(2,2,2,2),(6,6,6,6)}

has rational character-sum coefficients and uses diagonal maps defined over
K, since zeta is supplied. Thus Theta_N, represented by
`(p×p')_* Gamma_chi^* p_N` and the two pointed H1 projectors, is a rational
Chow cycle on E×E×T over K. The surface map g is A-scaling by zeta and is
also defined over K.

The necessary proved Theory313 inputs are

    Theta_N²=4096, Theta_N.g*Theta_N=0,
    (g*Theta_N)²=4096,

and its two nonzero cohomological tensor terms

    H01(E)⊗H01(E)⊗H20(T)_N,
    H10(E)⊗H10(E)⊗H02(T)_N.                             (2)

The eigenvalues of g* on the surface slots are i,-i respectively. These
identities are necessary inputs to the new proof, not a replayed historical
test suite or a newly formalized surface theorem.

## 3. Literal normalization maps and their root covariance

A validated quotient map supplies rational functions z=V(x), Y=yW(x),
target coefficients a,b,c and lambda !=0 such that

    W² f = V³+aV²+bV+c, V'=lambda W,
    p=b-a²/3 !=0, c-ab/3+2a³/27=0.

Put D=V+a/3 and choose ell⁴=-p in L. The normalized quartic map is literally

    q = y Q(x), Q=W/(h ell D),
    R = (D²-p)/(2 ell² D).                               (3)

For verification, `Y²=D(D²+p)`. Consequently

    R²-q⁴ = ((D²-p)²-(D²+p)²)/(4 ell⁴ D²)
           = -p/ell⁴ = 1.

These formulas agree with `k=ell², x0=D/k, y0=Y/ell³`, followed by
`q=y0/(h x0), R=x0-q²`. They are rational maps of smooth projective curves,
so extend uniquely at their apparent poles. Their degrees are the supplied
quotient degrees d, since the final normalization is an isomorphism.
The directly checked differential identity is

    b_ell*(dq/R)=(lambda ell/h) dx/y !=0.                 (4)

If sigma fixes K, write sigma(ell)/ell=i^a. This is a fourth root of unity
because ell⁴ belongs to K. Equations (3), not a degree comparison, give

    b_ell^sigma = alpha_a b_ell,
    alpha_a(q,R)=(i^(-a) q,i^(-2a) R).                   (5)

The alpha_a are actual degree-one automorphisms of E and
`alpha_a*(dq/R)=i^a dq/R`. In particular the root choice is visible in the
map and differential, even when degree, kernel and Gram stay unchanged.

## 4. Actual cycles, character and class minimal field

Define the rational Chow cycles over L

    B=(b_s×b_t×id_T)^*Theta_N, B1=g*B.                  (6)

The map in (6) is finite flat of degree d_s d_t; hence the projection formula
gives the Gram in section1. No order64 averaging or degree64 division is
present in this receiver. The nonzero classes follow from the positive Gram.
The Künneth receiver has rank8 and Hodge profile `(1,2,2,2,1)`, by adding
the two elliptic H1 types to the two non-Tate surface types. Thus its middle
Hodge space has complex dimension2; the two independent rational classes
span its rational Hodge subspace on these supplied-map fibres.

Write `sigma(ell_s)=i^a ell_s`, `sigma(ell_t)=i^b ell_t`. Because Theta_N
and g are defined over K, (5) and (2) show

    [sigma B] = (g*)^(-(a+b)) [B],
    [sigma B1] = (g*)^(-(a+b)) [B1].                    (7)

On the first term of (2), the two antiholomorphic factors contribute
`i^(-a-b)`; on the conjugate term they contribute `i^(a+b)`. These are
precisely the indicated powers of the actual surface action. In the marked
basis `([B],[B1])`, g* has matrix

    G = [[0,-1],[1,0]], G²=-I.

Thus the representation is `sigma -> G^(-a-b)`. It is derived from actual
map covariance and the inherited correspondence, not selected from an
invariant positive Gram matrix. We assert (7) in cohomology, not in CH².

The product character is exactly the action on beta=ell_s ell_t. Its kernel
H fixes beta, so the fixed-field theorem gives `L^H=K(beta)`. Each nonidentity
power of G has no nonzero fixed vector over Q. Consequently H is the
stabilizer of **every nonzero rational vector** in this class span.

For any intermediate E, set `pi:X_L -> X_E`. On rational Chow groups,

    pi* pi_* Z = sum_(sigma in Gal(L/E)) sigma Z.        (8)

This identity follows by base-changing pi: the fibre product of the finite
Galois field extension is the disjoint union of its automorphism graphs,
and flat pullback/proper pushforward are computed on those components.
Accordingly

    D_E = pi_*(a B+b B1)/[L:E]                          (9)

is an actual rational cycle over E. If E contains F, all terms in (8) have
the desired class, so (9) realizes `a[B]+b[B1]`. This does not require the
individual generator B to be invariant as a Chow class. For E=K with a
nontrivial product character, the sum of the matrices is zero, so the
Galois trace is homologically zero. Its Chow class need not be zero.

There is also an obstruction to **any alternative E-defined representative**,
not merely failure of this trace recipe. Suppose D is a cycle over E and
its complex class v lies in our two-dimensional span. Intersection degrees
are preserved by a field automorphism fixing E, hence

    deg(D.B)=deg(D.sigma B),
    deg(D.B1)=deg(D.sigma B1).

Using (7) and the nondegenerate Gram, v is fixed by the representation of
Gal(L/E). If E does not contain F that image has a nonidentity power of G,
forcing v=0. This proof uses ordinary algebraic intersection degrees and
explicit conjugate cycles; it does not invent a canonical action of arbitrary
field automorphisms on Betti cohomology. Together with (9), this proves (1).

## 5. Three actual arithmetic pilots, and positive rebasing

The examples are literal coefficient packets consumed by the checker.

1. **Two degree-one maps.** K=Q(zeta8), u_s=u_t=7/9,
   `ell_s=ell_t=ell`, `ell²=8/3`, L=K(ell)=K(sqrt3).
   Its nonidentity automorphism changes both roots by -1. Thus a=b=2,
   the product character is trivial, and both traced cycles descend to K
   with their original classes and Gram4096 I_2. Each individual elliptic
   map changes by `(q,R)->(-q,R)` and need not descend. The positive result
   is about the coupled cycle class, not individual map or generator descent.

2. **Degree one against degree two.** Keep K=Q(zeta8), h=sqrt2 and
   `ell_s²=k1=8/3`. Use the actual degree-two new-branch certificate with
   `u_t=(-57-352h)/441`, and choose
   `ell_t²=k2=32(1+2h)/21`. Then L=K(ell_s,ell_t) is biquadratic and its
   independent sign changes give a nontrivial product sign. No nonzero
   rational combination is realized over K. The exact minimal field is

       F=K(beta), beta²=256(1+2h)/63.

   Both traced classes do descend over F and retain Gram8192 I_2. For an
   elementary independence check, in Q(h) the norms of k2 and k1 k2 are
   negative. Neither is a square nor the negative of a square there, hence
   neither becomes square in Q(h,i). Also k1 is nonsquare in K. These are
   independent quadratic classes. The absolute-field irreducibility and all
   four actual automorphisms are checked independently by exact arithmetic.

3. **Actual degree three against degree one.** Put K=Q(zeta8,sqrt3),
   `r=-5/3+sqrt3`, the root of `9r²+30r-2`, and use the supplied degree-three
   map at `u_s=-7sqrt3/12`. Its depressed coefficient is `p_s=-18sqrt3`,
   so choose `ell_s⁴=18sqrt3`. The right degree-one root
   `ell_t=(2/3)h sqrt3` already lies in K. Now L=K(ell_s) is cyclic quartic.
   The product character has full order4, and every nonzero class needs L;
   equivalently `beta⁴=128sqrt3`. The Gram is12288 I_2.

   To justify degree4 without numerics, let F0=Q(sqrt3). The norm of
   `18sqrt3` to Q is negative. Multiplying by any of 1,-1,2,-2 preserves
   this negative sign, so none can be a square in F0. The kernel of
   `F0*/F0*² -> F0(i,sqrt2)*/F0(i,sqrt2)*²` is generated by -1 and2,
   by the elementary successive quadratic square test. Thus 18sqrt3 is
   nonsquare in K. Since K contains mu4, K(ell_s)/K is Galois with degree
   dividing4; degree1 or2 would force ell_s² in K and make 18sqrt3 a square.
   Its degree is therefore4. The literal degree32 number field and four
   automorphisms provide exact computational corroboration.

`minimal_field_packet` constructs a new literal base field K(beta), embeds
all old map coefficients, restricts the actual automorphism list, and sends
the result back through the checker. The mixed1/2 and mixed3/1 packets both
become positive after this exact rebasing. No flag named “descends” is trusted.

## 6. Executable guards, evidence and source challenge

`apoly/theory316_hodge.py` exposes `receive_packet`, `example_packet` and
`minimal_field_packet`. It accepts canonical rational arrays, monic
irreducible absolute fields of degree at most32, relative Galois degree at
most4, an actual base embedding, a primitive eighth root, two raw map
certificates and their base-field embeddings, both normalization roots,
and two rational class coordinates. It checks every automorphism, base
fixing, distinctness, cardinality and closure. The full automorphism count
equals [L:K], so the list proves the declared Galois scope instead of merely
sampling a few conjugates. All normalized q and R functions are retained.

The minimal-field polynomial is the product over distinct conjugates of
beta, with its coefficients solved back into the supplied K basis. Literal
rebasing uses at most16 candidate primitive elements eta+c beta. Exhaustion
would be a declared implementation bound, not a mathematical no-field result.
Input node/depth/string/list budgets are explicit in the code; no arbitrary
expressions, floating approximations, inferred embeddings or forged derived
receipts are accepted. Return inputs and cached fixtures are copy-isolated.

The 16 tests cover both positive traces, both obstruction orders, exact
minimal-field rebasing, changed root phases, the zero vector, missing or
duplicate automorphisms, a genuine automorphism not fixing K, failed map
embeddings, wrong roots, same-j substitutes, wrong receiver/coefficient,
Boolean/float/tuple aliases, malformed fields and cache isolation.

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly \
    TMPDIR=/home/ogi-agent/.cache/poly-complex-t316.qmLBq9 \
    /home/ogi-agent/.local/bin/glibc-local-run \
    /home/ogi-agent/.local/sage-10.9/bin/python \
    /home/ogi-agent/github/poly_complex/tests/test_theory316_hodge.py -v

All16 passed. `theory316-hodge.json` retains the five exact receipts, including
the two rebased positive cases. Geometry in this proof is not formalized by
the arithmetic checker. Source intake is separately pinned in
`theory316-corpus-hodge.md`: 2609.23238 contributes a useful trace/monodromy
guard, not a theorem supplying our arithmetic descent.

## 7. Unchanged clients and strongest successor

Rational coefficients in CH²(X_L) do not mean cycles defined over Q.
Representing a class over K(beta) does not assert an effective cycle,
integral saturation, equality of original Chow generators, absolute period
markings, generator descent to Q, or any generic Hodge conjecture. The old
uniform10635/complement4072 bookkeeping and all broad benchmark gates remain.

The strongest successor is to compare the product-root character with the
**actual full field of definition of the degree16 native curve channels**,
including c and sqrt(c), before transporting (9) through the degree64
resolution. Those fields can identify or kill apparent independent root
characters. Neither the normalized proof nor a positive Gram substitutes
for that missing same-native-object comparison.

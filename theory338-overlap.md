# Theory338 — signed actual cover towers and secondary AW coherence

Parent closure: commit `3355aa3a`. The prospective Theory338 questions and
source deck were committed at `67ddc9b8` before these constructors. The fresh
blind packet `theory338-blind-halo.json` froze at SHA-256
`9e469cf3e26d1efe08f2ae9c00196d77d91fa612c23aea54a77e355ece64c833`.
This native derivation and executable construction precede mirrored source
inspection. This is an advisory native packet; `automatic_promotions=0`.

## 1. Three actual carriers and signed chain maps

Let M,N>=3 and p,q,r,s positive integers. Define actual rectangular lattice
tori, each with the retained positively diagonally triangulated unit mesh,
integer lifts and its own global row-major ordered simplex bases:

    X0 = R^2/(M Z cross N Z),
    X1 = R^2/(pM Z cross qN Z),
    X2 = R^2/(rpM Z cross sqN Z).

Their native orientations are dx wedge dy. The genuine maps
`X2 --g--> X1 --f--> X0` are induced by the identity on R^2; let h=fg.
The degrees are rs, pq and pqrs. These are lattice inclusions on actual
different source/intermediate/base meshes, not same-grid maps designated as
coverings by their homological determinant. Identity stages remain legitimate
controls; every nontrivial example explicitly reports its carrier dimensions.

For an ordered source simplex sigma, its signed projection is
`f_*(sigma)=epsilon_f(sigma) f(sigma)`, with the target simplex put in its
own vertex order. The actual transfer is

    T_f(tau) = sum_{sigma over tau} epsilon_f(sigma) sigma.

Exactly pq native simplices lie over each tau. Keep their signed incidence and
sheet addresses based at the source preimage of tau's least vertex. The upper
cover analogously has rs sheets. An address at an upper simplex's own least
vertex is not silently identified with an address at the composite base's
least vertex: those vertices can differ at periodic seams. The literal
constructor retains the actual intermediate simplex and both actual signs
for every composite sheet, independently of an assumed digit concatenation.

Theory337's sheet/incidence proof applies with unequal base axes M,N: a
simplex has no collapsed vertices, actual oriented face occurrences lift
uniquely, and summing every lift respects the boundary. Thus f_*, T_f, g_*,
T_g, h_*, T_h are native integral chain maps in degrees 0,1,2. Each cover
satisfies `f_* T_f=pq Id` and `T_f f_*=sum_deck gamma_*`, and similarly
for g,h. The deck actions are actual signed translation maps on native
simplex bases. These are chain-array identities, not just homology ranks.

For an X2 simplex sigma, put eta=g(sigma), tau=f(eta), both in their
respective ordered bases. Permutation signs multiply:

    epsilon_h(sigma)=epsilon_g(sigma) epsilon_f(eta).       (1)

Every lift sigma of tau determines one actual intermediate lift eta; conversely
each intermediate eta and its upper lifts give exactly these sigma, once.
Together with (1), this proves on every actual basis simplex

    h_* = f_* g_*,                 T_h = T_g T_f.           (2)

No global splitting of the deck-group extension is required. In particular
`Z/(pr) -> Z/p` is not being assumed to be the product `Z/p cross Z/r`.
The fiberwise lift enumeration, not a fictitious group splitting, proves (2).
The fundamental chains have the corresponding positive degrees.

Dualizing, write P_f=f_*^* and t_f=T_f^*. Then in all native degrees

    P_h=P_g P_f,                   t_h=t_f t_g.             (3)

For closed one-cochains the actual lifted horizontal/vertical loops give
`periods(P_h a)=(pr A_x,qs A_y)` and
`periods(t_h b)=(qs B_x,pr B_y)`. These are checked from the native arrays;
they are not the definition of transfer. Rational normalized transfers also
compose, since the genuine degrees multiply. Integral divided-degree
transport retains Theory337's nonintegral winding-period obstruction.

## 2. The canonical AW filler has a strict tower law

Fix closed integral a in C^1(X0) and b in C^1(X2). Each carrier uses its own
ordinary ordered front/back AW product, with no antisymmetrization. For any
one of these covers u, put

    H_u(P_u a,b)([v,w]) = -I_u([v,w]) (P_u a)([v,w]) b([v,w]),
    K_u(a,b)=t_u H_u(P_u a,b),

where v<w in the source's order and I_u is 1 precisely when the images
reverse the target order. Theory337's six-permutation local argument gives

    D_u(a,b):=t_u(P_u a cup b)-a cup t_u b = delta K_u(a,b). (4)

Its proof is local on the actual triangle and so remains valid for these
rectangular meshes. The cup with target-induced order is strict; ordinary AW
generally has a nonzero defect D_u. Thus (4) does not assert raw AW naturality.

The two-stage defect satisfies, using actual (3),

    D_h(a,b)=t_f D_g(P_f a,b)+D_f(a,t_g b).                 (5)

Hence any direct minus two-stage filler is closed. For the specifically
chosen edge-local fillers, a stronger, strict equality holds:

    K_h(a,b)=t_f K_g(P_f a,b)+K_f(a,t_g b).                 (6)

Full signed edge proof. Take an ordered X2 edge e=[v,w], v<w. Let eta be
its ordered image edge in X1, let j=I_g(e), i=I_f(eta), and let
epsilon_g=1-2j. The composite reverses precisely when one stage reverses,
so

    I_h(e)=i XOR j = j+epsilon_g i.                        (7)

Write x=(P_h a)(e). Then `(P_f a)(eta)=epsilon_g x` and the coefficient
with which e enters the direct target transfer is
`epsilon_h=epsilon_f epsilon_g`. Its contribution to the direct filler is
`-epsilon_h I_h(e) x b(e)`. Its contribution to `t_f K_g` is
`-epsilon_h j x b(e)`. Expanding the actual signed sheet sum in
`K_f(a,t_g b)`, its contribution is
`-epsilon_h epsilon_g i x b(e)`. Equation (7) makes the sum exactly the
direct contribution, edge by edge. Every e is counted once. This proves
(6) over Z without fitting a primitive, dividing by the cover degree, or
merely checking that the residual has zero periods.

The algebra proving (6) does not use closedness: the bilinear edge formula
K itself composes on arbitrary integral one-cochains. Nevertheless (4), its
interpretation as the AW projection filler, still requires closed inputs.
No full nonclosed projection homotopy is inferred from this stronger edge
composition identity. In particular the differential-input terms of a
graded AW homotopy remain a distinct obligation.

## 3. Genuine closed/exact secondary residuals survive other filler choices

The strict result concerns the specified K, not every possible integral
filler. Let z_f in Z^1(X0), z_g in Z^1(X1), z_h in Z^1(X0) be arbitrary
closed filler gauges for this entered a,b, and choose

    K'_f=K_f+z_f, K'_g=K_g+z_g, K'_h=K_h+z_h.

Each remains a valid filler of exactly the same defect (4). The secondary
coherence residual is the actual native one-cochain

    R = K'_h-t_f K'_g-K'_f = z_h-t_f z_g-z_f.               (8)

It is closed, but need not vanish or be exact. Its two actual loop periods
are

    R_x=(z_h)_x-q(z_g)_x-(z_f)_x,
    R_y=(z_h)_y-p(z_g)_y-(z_f)_y.                          (9)

Theory334's native integral period/potential construction yields the full
decomposition, with base vertex potential fixed to zero,

    R = R_x alpha_X0 + R_y beta_X0 + delta F.               (10)

Therefore a native integral secondary zero-cochain filler exists if and
only if both (9) vanish. In that case the displayed actual F is a chosen
primitive. If either period is nonzero, no exact gauge change can remove
it, because a coboundary evaluates to zero on every native closed loop.
This is an exact obstruction in this receiver, not bounded no-path rhetoric.

For the default 3x4 -> 6x4 -> 6x8 tower, the canonical R vanishes strictly,
while the raw direct AW defect is nonzero. Changing only the composite
filler by alpha_X0 preserves its AW boundary and creates R with periods
(1,0): it has no integral or rational zero-cochain primitive. Changing it
by delta of an entered vertex potential instead gives a generally nonzero
but exact R. The literal receiver retains the residual entries, periods
and potential in all cases; it never substitutes a zero residual merely
because the canonical choice exists.

## 4. Literal runtime and authority guards

`NativeTorusCoverTowerInput-v1 -> NativeTorusCoverTower`
is a strict literal receiver. Public entry points are fixture, analyze,
receive_packet, execute, certificate and _certificate, with reconstructible
rectangular_cover, tower, local_filler and secondary_comparison helpers.
Modes are chain-tower, projection-tower and gauge-residual. Every
mode checks all native equations, and reports its declared profile.

The mathematical proof permits arbitrary base axes >=3 and positive stage
sheet counts. Executable literal bounds are each base axis in {3,4}, each
stage sheet axis in {1,2}, and each entered closed cochain/gauge edge value
in [-64,64]. The input supplies the actual three lifted carrier models;
reconstruction rejects altered incidences, winding, lifts, sign/order rules,
coefficients, bool/float lookalikes, unknown fields and promotion claims.
Gauges and a,b must be closed. Derived values are not reparsed under the
entered edge bound. Returned structures do not alias the caller.

The companion checks chain squares, actual signed deck identities, signed
projection/transfer composition, fundamental degree and actual periods.
Compact derived receipts retain map, sheet and composition digests instead
of repeating entire source-cell arrays. Independent tests reconstruct sheets
by translating target integer lifts, compare the two-step signs and check
the AW residual without calling the implementation's filler constructor.
Unsigned and missing-sheet variants fail native incidence/degree equations.

Fourteen independent tests pass. In addition to native tower/gauge cases,
the rational normalized transfers are checked in every native degree, and a
fourfold horizontal tower rejects a falsely split `Z/2 cross Z/2` deck group:
its actual composite generator has order four. A post-native source challenge
reconstructs only the inspected representation-sphere proof's elementary C2
signed kernel calculation; it is not a new representation-sphere adapter.
The separate `theory338-corpus-overlap.md/json` pins the source passages and
their exact authority, including the distinct-cell-structure/native-map guard.
An additional exhaustive bounded geometry pass checks all 64 combinations
of the two base axes in {3,4} and four stage-sheet axes in {1,2}; all native
maps, deck/degree identities and strict canonical filler laws pass. This
bounded receipt is separate from the all-parameter proof above. The canonical
JSON certificate digest is
`39bba03beb879b0c70ed623ccb5f50d5083fbcfff1bcc2117c044a33889df102`.

This supplies unrestricted written receiver-local combinatorial proofs with
bounded exact companions and independent reconstruction, not a Lean-kernel
proof, automatic atlas promotion, arbitrary-cover functor, all-subgroup
Mackey/Green package, coherent-sheaf realization, algebraic-cycle producer,
solid/derived comparison or standing hard-gate discharge. Theory337 and
earlier claims remain unchanged. The strongest next native frontier is the
full differential-compatible graded/nonclosed AW projection homotopy, then
its higher coherence; the all-subgroup/double-coset receiver requires new
objects and checks, not only this coherent single lattice tower.

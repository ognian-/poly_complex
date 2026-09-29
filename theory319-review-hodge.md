# Theory319 independent Hodge review — changed isogeny, Chow and class quotient

Advisory conditioned review by the RDIC/fold agent, not the Hodge author.
Baseline `1d72a693f0d4f70f5b0ef6819bb10860c16190ac`.
Automatic promotions = 0. The only file written by this review is this
packet; no atlas, geometry, proof, service or test implementation was edited.

## Verdict

Accept the reviewed receiver in its stated scope. No blocking mathematical
or interface issue was found. In particular, the four-channel formula is
an actual rational Chow identity, whereas its two-generator reduction is
correctly restricted to cohomology. The changed root c->ic is not treated
as a fixed-B Galois action. The inherited full-source-image and pointed
origin guards remain explicit. All eight current Sage tests pass.

The review read Theory319's proof, service and tests, and the necessary
Theory317/318 native maps, class-plane transport and prior corrected origin
review. It did not replay the old geometry suites or claim to reprove the
entire inherited rank10836 source-image theorem. Those are pinned necessary
premises, not newly promoted source authority.

## 1. Literal degree-two maps and root choice

For `Y²=X(X²+8cX+8(c²+s))`, the quotient by (0,0) has coefficients
`-16c` and `32(c²-s)`. Scaling its x,y coordinates by r²,r³ with
`r=(1-i)/2` gives x² coefficient `8ic` and linear coefficient
`8(s-c²)=8((ic)²+s)`, exactly the changed cubic. The reverse scale
`r'=(1+i)/2` similarly gives the old cubic. The differential factors
1/r=1+i and 1/r'=1-i multiply to 2, consistent with the actual checked
dual composition [2], not an identity adapter.

The changed normalized quotient has
`V=x+8+16/(9x)`, target coefficients `(-16,512/9,0)`, and depressed
coefficient `p=-256/9`; direct depression also gives zero constant term.
Its normalized source parameter is -7/9, not 7/9. The service checks these
literal rational functions before accepting the named branch.

For gamma'=(1-i)gamma,
`(gamma')^4=-4 gamma^4=-64ih`, which agrees with
`-(ic)^2*(-256/9)`. All quantities lie in the same L. The production
function-algebra checks verify the changed composite equals the old
quartic map after psi on both native channels, and reject the omitted
two-torsion translation. These are literal rational-map identities on a
nonconstant native curve, not equality inferred solely from differentials.

## 2. The translations really cancel in the specified pointed group

Let lambda be the origin-preserving group isomorphism underlying the old
degree-one quartic map e, so `e=lambda+P`. The native formula sends the
cubic identity to the infinity P with R/q² tending to +1, and sends
T=(0,0) to O=(0,1). Hence lambda(T)=-P. The quartic involution
`(q,R)->(-q,R)` fixes O, negates its holomorphic differential, and therefore
is [-1]; it fixes P as well. Thus 2P=0 and lambda(T)=P.

Writing the checked native channel sums as
`psi f'_+=f_+-f_-+T`, `psi f'_-=f_++f_-+T`, substitution gives

    e psi f'_+ = (e_+-P)-(e_--P)+P+P = e_+-e_-,
    e psi f'_- = (e_+-P)+(e_--P)+P+P = e_++e_-.

Thus the cancellation uses both the actual translation T and the actual
pointed origin. A differential-only proof would have omitted exactly this
possible constant. The selected gamma' branch in the literal composite
identity is essential; another fourth-root choice can compose an additional
quartic automorphism and change the marked matrix.

## 3. Why the four-channel identity is in Chow

The normalized divisor
`P=Delta_E-[O x E]-[E x O]` is a Poincare biextension divisor in the
declared convention. Its restriction at either zero section is trivial.
The biextension identity on E x E x E is

    (addition x id)^* P = pr13^*P + pr23^*P

in the divisor Chow group. Pulling this identity back by (f,g,id) gives
the asserted additivity for arbitrary maps from the same smooth curve;
no assumption that those maps preserve a curve origin is needed.
Inversion supplies the corresponding minus sign. This is an identity of
line bundles/divisor correspondences, not an inference from Betti classes.

Theta_N is projected by this pointed pi1 in each elliptic slot. Therefore
the correspondence identity applies to its pullbacks, and the inherited
average and proper pushforward are linear on rational Chow. This proves

    C'_left = C_(++) - C_(-+),
    C'_right = C_(++) - C_(+-),
    C'_both = C_(++) - C_(+-) - C_(-+) + C_(--).

Here the third line means the four separate terms with coefficients
(+1,-1,-1,+1); it does not combine a surface automorphism with an
unproved Chow relation. Smooth-variety graph/intersection pullback and the
degree64 normalization remain the inherited operations. Neither a
cohomological projector nor a one-sided push-pull inverse is substituted
for the actual cycle or the full source-image hypothesis.

## 4. Independent complete matrix quotient check

Order the four channel symbols as (++,+-,-+,--). Their inherited
cohomology reduction to the marked plane is the matrix

    P=[[1,0,0,-1],[0,1,1,0]].

This P is a *class* quotient, not an asserted map imposing relations in
Chow. Put `G=[[0,-1],[1,0]]` and `U=I-G=[[1,1],[-1,1]]`.
An independent Fraction calculation checked all columns of

    P(U tensor I)=UP,       P(I tensor U)=UP,
    P(U tensor U)=U²P,      U²=-2G,       U^t U=2I.

Thus either changed side gives I-G and both changed sides give -2G on
the whole marked plane, not only on the first chosen generator. There is
no factor-swap operation and therefore no additional inter-factor Koszul
sign. Applying the inherited Gram4096 I gives Gram8192 I for one side
and Gram16384 I for both. Determinants 2 and 4 are nonzero over Q, so
the rational plane is unchanged; they do not determine integral saturation.

The residual `C'_both+2g^*C_++` is indeed homologically trivial by this
calculation. The proof correctly leaves its actual Chow vanishing open.
The ordinary Abel-Jacobi test cannot decide it on this smooth octic
fourfold: weak Lefschetz gives H³(X,Q)=H³(P5,Q)=0. This is a zero-target
observer, not evidence for rational equivalence.

## 5. Fixed-field boundary and inherited minimality

Since `c²=9ih/4` is nonzero and belongs to B, every B-automorphism of L
must preserve c². But `(ic)²=-c²`. Thus c->ic is not such an automorphism,
even though ic and the changed normalization root both belong to L.
This is parameter/adapter transport on one native fibre, not a new
Galois character on that fibre.

The class matrices are rational invertible maps of the unchanged plane.
Consequently the already proved actual trace sufficiency over K=B(c) and
intersection-degree obstruction over B still apply to every nonzero class
in the changed basis. Only the zero vector is representable over B within
this plane. The statement remains relative to intermediate fields of L/B;
it does not assert absolute field minimality or descent of the original
Chow generator. The service preserves all these scope flags.

## Execution and pins

Executed the current 8-test file with the repository's Sage10.9-compatible
glibc runner and apoly-audit4 Python environment, PYTHONDONTWRITEBYTECODE=1:
all8 tests passed, including native curve/addition/composite identities,
wrong translation/root/adapter controls, all class/Gram cases, and copy
isolation. The additional full four-channel quotient calculation used
ordinary Python Fraction arithmetic independently of production matrices.
No external source was newly read or promoted in this review.

```text
0f5d83aded6a6980324f0dde245143a21c0781e9e5fefff81c2db0d72475115c  theory319-hodge.md
dbb35ab16f4c48c7ef2173939f9c52b3673b87c6a301f4e6f89b8a3a95f0ca3a  apoly/theory319_hodge.py
78335c11b1dd383c8833731a5441acf8a466f67e416e274c3cdff928ee231fd8  tests/test_theory319_hodge.py
bf99e2363e1486cf26720281561b2fa28c5648e2bd158b9027b8428316594104  theory318-hodge.md
8d4114ea740a0b004d396875d8e71e6e18ea9c364962ca694b66a08b25e81236  theory318-review-hodge.md
a29d0e4eef4197f88caf857f80fb658fd5904e0084f10f22ca876cff5b845fb4  theory317-hodge.md
```

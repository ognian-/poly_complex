# Theory315 independent skeptical review — two-coordinate geometry

Scope: the written argument in `theory315-geometry.md`, its implementation,
the literal hostile simplex, and the forward algebraic graph comparison.
The reviewer did not rerun the full finite-carrier census, the complete test
suite or Lean build. This is an independent sign/support/geometry review,
not a new formal-verification receipt. `automatic_promotions=0`.

At-read pins:

```text
72dead6337c55093d8b3675ce0d312b93f5c57a34dcb2dd62605e37c62628060  theory315-geometry.md
68df7c451f98a4334529bc0040e17a41b629a1ecbfd1b3ca874bee2774c6f6b3  apoly/theory315_geometry.py
ffd590ce2d858311ceafd2866bfae21834cdae61fdcaadc57bdf69175c6d06a9  theory315-geometry.json
```

Verdict: the corrected two-coordinate differential and relative support
argument are sound, as is the supplied forward graph-boundary comparison.
One explicit grading clarification is required for the phrase “chain map”
from the higher-Chow subcomplex; it does not invalidate the boundary identity.

## 1. Homotopy, signs and the relative quotient

The stated cup-one convention for closed degree-two cochains gives
`dH=alpha cup beta-beta cup alpha`. With the FRONT cap convention, ordinary
boundary satisfies

    partial(H cap c)=-(H cap partial c-dH cap c).

Thus `partial h+h partial=dH cap`, with a plus on the left because h has odd
degree-3. Also `(alpha cup beta) cap=beta_cap alpha_cap`. These conventions
yield exactly `partial h+h partial=beta_cap alpha_cap-alpha_cap beta_cap`;
there is no hidden sign reversal in passing from cups to caps.

The cubical face signs give f² in that same order: the path fixing axis0 then1
has sign+, and the path fixing axis1 then0 has sign-. For delta=(-1)^p partial,
closed even caps imply delta f+f delta=0. The two-step h raises p by2, so
delta h+h delta has no extra parity sign. Therefore

    (delta+f-h)²=f²-(partial h+h partial)=0.

The omitted products f h,h f,h² vanish only because there are exactly two
coordinate directions and h is supported on the initially unfixed component.
No third-direction coherence theorem follows, and the manuscript retains
that restriction. Degree bookkeeping also agrees: ordinary boundary changes
k by-1, f changes(k,p) by(-2,+1), and h by(-3,+2), all lowering k+p by1.

Terminal support is used in both summands of H, not only at its last alpha
factor. In the second summand beta(012) places v2 in beta's face, and the
ordered-terminal property carries this to v3 and the entire suffix. Every
image is a literal simplex in the face intersection. Since suffixes of a
simplex in a subcomplex remain in that subcomplex, each operator separately
preserves the relative denominator. The quotient is consequently well-defined
on all integral chains, not only representatives that happen to be admissible.
This is an actual receiver extension, not proof of a general moving theorem.

## 2. Independent local hostile calculation

Write the underlying ordered original vertices of the hostile flag as

    S0=(0,0), S1=(0,1), S2=(0,4), S3=(1,4), S4=(4,4),

and its barycentric vertices as tails `s_i=(S_i,...,S4)`. The transported
Thom evaluations use each tail's first original vertex. Alpha sees first
coordinates; beta sees second coordinates; a nonzero front triple is(0,1,4).

- Alpha on the first three vertices sees(0,0,0), hence its first cap is0.
- Beta on those vertices sees(0,1,4), leaving(s2,s3,s4). Alpha there sees
  (0,1,4), leaving the positive corner vertex v=s4.
- H on the hostile4-simplex is0. On its boundary, only the face deleting
  index2 contributes: the second H term has alpha=beta=1, hence H=-1.
  This face's ordinary boundary sign is+1, so `h partial s=-[v]`.

Thus the uncorrected square is really-[v], and the homotopy cancels it.
The singleton corner is the centre of the derived star, not in the literal
boundary subcomplex, so passing to the relative quotient cannot hide this
counterexample. This computation uses five local vertices, not the global
80,644-case census. The need for correction is structural and concrete.

## 3. Actual forward algebraic comparison and the grading note

For a!=b, `(x-a)/(x-b)` is a degree-one Möbius map of P1. Its graph equation
has nonzero determinant a-b. The zero at x=a and pole at x=b are simple;
its unique value1 is x=infinity. Removing z=1 therefore removes exactly that
graph point. The graph is an admissible integral codimension-one cubical
cycle, with the stated zero-minus-infinity boundary[a]-[b]. No numerical
period or formal algebraic label is used to manufacture it.

The outward-oriented octahedron and `z=(X+iY)/(1+Z)` have compatible complex
orientation: near north, the differential in(X,Y) is positive scaling by1/2.
The Möbius inverse remains holomorphic even when a-b is negative, so its
real orientation is preserved. The northern/southern triangle coefficients
are+1/-1 and the two Thom values are+1/-1, giving both point caps with
coefficient+1. Their cubical difference is exactly[a]-[b]. Relative to the
deleted equatorial vertex, the same boundary comparison remains valid.

Grading clarification: in ordinary Bloch homological indexing, W has cube
degree1 and its point faces degree0. Their displayed target chains have
total degrees2 and1 under k+p. Thus the comparison as written is not a
degree-zero chain map into that unshifted target. One can explicitly use the
free two-term generator complex in degrees2 and1 with differential
`W -> [a]-[b]`; its map is then degree-zero and preserves the displayed signs.
Equivalently a conventional suspended-complex formulation needs its usual
sign adjustment. Merely saying “shift” without fixing that convention would
leave a preventable ambiguity. This issue was reported to the parent.

With that declaration, the construction is a genuine forward comparison on
the specified graph/point generators. It gives no inverse for arbitrary PL
chains, no Chow class attached to the non-product ball, no global moving
operation, and no general homology identification. Those nonclaims are
correct and necessary. No standing benchmark gate is discharged by this
local construction.

## Post-review grading clarification acknowledged

The main agent added an explicit source grading in section4: W is placed
in degree2 and its point faces in degree1, with the displayed boundary
unchanged. The paragraph distinguishes this unsigned free-generator
regrading from ordinary Bloch degrees1,0 and from conventional signed
suspension. I inspected that wording; it resolves the sole clarification
reported above without changing the forward boundary identity or claiming
a map on arbitrary higher-Chow classes. No runtime code was changed by
this acknowledgment.

Final inspected geometry-document SHA256:
`05630b03dd11e8eff62656c7b0fbd688154c7aa9e1911748d7ecc347125761bd`.
The earlier pins remain the actual first-review snapshot. The grading issue
is now resolved, and the bounded mathematical verdict is positive.

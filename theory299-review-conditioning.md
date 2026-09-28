# Theory299 independent bounded conditioning review

Advisory review at baseline
`f6fd138c5e17d24dfd21a8561d6e4bf4207ba5cd`;
`automatic_promotions=0`. Reviewed the conditioning proof, implementation,
receipt and tests. No external PDF or corpus was reread by this reviewer.
The source reader owns the pinned source intake; this review reconstructs
the actual local geometry and numerical response.

**Verdict:** accept the stated five-point computational comparison for main
adjudication, with its exact/numerical split intact. No mandatory repair
was found. The best tested value is mu1, not a global optimum.

## Exact anchor and chamber guards

For the anchor I independently formed the original two squared-circle
equations from

```
D=2/3, W=sqrt(64/279), R=sqrt(5/124), tau=-1/2,
U=(D+W)/2, V=(W-D)/2,
X=((tau²+tau-2)W-2)/4.
```

I used the literal half-angle unit vectors, subtracted the circle equations
to solve for h, substituted into the first equation, removed the designed
z factor and normalized the resulting quintic. This did not call the
submitted elimination_coefficients or exact_anchor helper. The resulting
coefficients are exactly

```
P=-1/2, Q=1/16, S=+sqrt(5)/8,
```

with zero fourth and second coefficients. Thus the fixed target and signed
scale1 anchor are independently confirmed geometrically, including the
constant sign, not only by matching squared invariants.

The exact chamber checker uses rational quadratic root isolation followed
by Fraction interval arithmetic. I inspected all interval operations:
Horner evaluation encloses the polynomial, multiplication takes all four
endpoint products, division rejects an interval containing zero, and the
printed decimal-rational bounds are rounded outward. Hence the asserted
0<D<2 and positive R²,W² are exact finite guards at these five mu values.
This does not promote the non-anchor target coefficient matches from
high-precision evidence to exact identities; the proof correctly keeps
that distinction explicit.

The unique-target-root claim also checks out. The critical values are
sqrt(5)/8 twice and121sqrt(5)/1000,129sqrt(5)/1000, all positive.
The polynomial tends to opposite infinities and is strictly increasing
outside the extreme critical points, with a sign change between-1 and-1/2.
The same unique real root is therefore being followed throughout.

## Independent Jacobian and condition-number reconstruction

For each returned placement, I reconstructed both circle residuals using
trigonometric directions, rather than differentiating the half-angle
elimination polynomial or calling the submitted analytic Jacobian:

```
v(theta)=(cos(theta),sin(theta)),
n(theta)=(-sin(theta),cos(theta)),
F_i(theta,h)=|R n(theta)+(h+i)v(theta)-C_i|²-r_i²,
i=0,1.
```

At120 decimal digits I formed central differences in theta and h with
epsilon=10^-35. The largest absolute entry discrepancy from the submitted
Jacobian across all five rows was below3.079e-72. The independently
evaluated circle residuals were below6.147e-115.

I then computed the condition number without SVD. For the finite-difference
matrix J, set T=sum of its four squared entries and d=det J. The ratio is

```
kappa2 = sqrt((T+sqrt(T²-4d²))/(T-sqrt(T²-4d²))).
```

This independent reconstruction agrees with the submitted SVD ratios to
relative discrepancy below1.664e-71. The reproduced values are

| mu | independent kappa2 |
|---:|---:|
| 1 | 13.839418074385764801316612870341 |
| 2 | 42.541616590884786484406744124653 |
| 4 | 145.25531375012900160005367184139 |
| 8 | 598.69505641459105032322392910327 |
| 16 | 2828.2653064026692263115592616759 |

The finite-difference calculation is a numerical cross-check, not a rigorous
error interval; it is not described as one. Its parameter values come from
the submitted guarded constructor, while circle residuals, differentiation
and the singular-value ratio formula were independently reconstructed.
The anchor reconstruction above is separate and exact.

## Scope and validation

The metric convention is essential: Euclidean norms on(theta in radians,
h in unit mark spacings) and the two **unrescaled squared-circle equations**.
The review checked that convention directly. Rescaling coordinates,
constraint equations or physical error weights changes kappa2. This is
neither an intrinsic geometric invariant nor a full ruler-motion algorithm.

Mu1 is smallest among the five displayed choices. The finite list does
not prove monotonicity elsewhere, a global optimum, universal parameter
inversion or exact non-anchor target equality. The proof and JSON retain
all of these boundaries and do not equate precision repetition with a
certified singular-value enclosure.

All six submitted conditioning tests pass in1.123s. The independent probe
was executed with bytecode disabled in the same audited interpreter. Its
first harness attempt tried matrix-minus-list subtraction for the stored
center vectors and stopped before producing a receipt; converting those
centers explicitly to matrices repaired that review harness only. No failed
mathematical conclusion was promoted. Reviewed hashes and all independent
numerical discrepancies are frozen in the JSON companion.

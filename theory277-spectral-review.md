# Theory277 — independent review of weighted-root spectral law and constructor

ADVISORY independent reconstruction at campaign baseline
`c94227d06f53c51fafcf741b5cd1ff0f49ddc5b5`.
`automatic_promotions=0`. The reviewer did not author the spectral proof,
spectral code, or supplied-input constructor. Their hashes and the later
exact-sign correction are pinned in the review JSON. No source mirror,
author proof or authoritative atlas/grammar record was changed by this
review.

## Verdict

No blocking defect was found in the printed positive-integer weighted
Z[Z²] receiver. The positive beta-product construction genuinely proves
the probability law from integer moments. The complex Mellin formula is
not being inferred by unlicensed interpolation. The critical double pole,
its leading logarithm, and equal-total determinant separators survive
independent reconstruction.

The supplied native constructor honestly returns a bounded exact integer
Gram/Laurent certificate, not an analytic theorem or a native building,
Chow, or arbitrary geometric binding. One exactness-hygiene issue in an
author test was reported and repaired with historical evidence retained;
it does not change a result or proof.

## 1. Source and parameter audit

I opened [DLMF 16.4.5](https://dlmf.nist.gov/16.4#E5) directly. Put
A=min(am,bm,cm) and name the other entries B,C. Its parameters are
n=2A, b=-A-B, c=-A-C; the lower parameters become 1+B-A,1+C-A,
strictly positive integers. The shift j=-A+k gives precisely the printed
prefactor and terminating series. The gamma ratios at the nonpositive
integers have removable limits: rewrite each ratio as a finite
Pochhammer product or its reciprocal before substitution. The resulting
sign (-1)^A cancels the prefactor's sign and the factorial ratio is (1).
The m=0 case is the unit moment. Only this classical terminating
summation is source-scoped; the probability and spectral arguments are
separate local deductions.

The independent companion computes the finite 3F2 by exact rational term
recursion, without using its gamma evaluation. It also expands the
boundary d^m directly and sums squares of its integer coefficients by
Parseval. Thus its moment check does not reuse the author's Laurent
convolution implementation or factorial function.

## 2. Sorted beta coupling and law, with its positivity guard

The numerator and denominator shape lists each have 3S entries. I
reconstructed their cumulative-count difference by separating the three
integer and fractional parts: all integer parts cancel. The remainder is
the printed expression with the number n of fractional parts at least
1/2. For n=0 every pair is below 1; for n=3 all three pairs reach 1.
For n=1, two reaching pairs force total fractional part strictly above 1.
For n=2, at least one pair reaches 1 and if all three do, the total is at
least 1. This proves nonnegativity including endpoints; the counts agree
at 1. Therefore the sorted matching U_i<=V_i is valid for all positive
integer weights, not just those sampled.

Each strict inequality gives a genuine positive beta distribution, with
the printed U_i as its first shape and V_i-U_i as its second. Equality
gives the constant 1, not an illegal beta variable with zero second
shape. Gauss multiplication applied to its moments yields the factorial
ratio with exactly the stated kappa. The product and lambda are both
supported in a common compact interval of [0,infinity). Polynomial
density determines their finite probability measures from all moments.
This is the required bridge to complex powers. It proves equality in
law, not independence of the three original torus characters.

Every denominator slope is below D=max(S,2M), hence every denominator
shape exceeds 1/D. The minimal numerator shapes therefore cannot be
cancelled by a constant beta factor. Their inverse-power moments are
finite exactly for Re(s)<1/D, proving the sharp domain of (3). The
product support reaches kappa arbitrarily closely, so the claimed
essential maximum also follows without a stationary-point guess.

## 3. Pole order, a separately computed coefficient, and contour bounds

There is a single largest numerator slope unless S=2M. On that wall the
largest weight is unique and D occurs exactly twice. No denominator
gamma factor is singular there. Thus the leading poles have orders one
or two, and exactly the critical wall produces a leading log.

I separately reduced the wall coefficient, rather than numerically
evaluating the author's formula. Set a=b+c, D=2a and theta=pi*b/(2a).
After removing the two leading poles, the numerator gamma product is
Gamma(b/a)Gamma(c/a)=pi/sin(2theta). The denominator is
pi*Gamma(b/(2a))Gamma(1-b/(2a))
   *Gamma(c/(2a))Gamma(1-c/(2a))
=2*pi^3/sin(2theta).
The pole scaling is D^-2. Consequently B=1/(8*pi^2*a^2), giving
Gamma(1/4)/(32*pi^2) at weights (2,1,1), as claimed.

The numerator and denominator slope sums both equal 3S; the gamma
factor counts are four and six. Uniform Stirling estimates on a bounded
vertical strip therefore leave Z(s) with vertical power -1, and the
extra heat Mellin factor Gamma(s) supplies exponential decay. The
fundamental strip 0<Re(s)<alpha separates the heat gamma poles from
the positive spectral poles. A line just right of alpha and left of
the next pole gives the printed leading residue. At a double pole the
constant term of order t^-alpha accompanies the logarithm; the author
correctly excludes it from an O(t^(-alpha-epsilon)) remainder unless it
has also been included explicitly.

The local blowup provides an independent analytic mechanism: the
exceptional radial exponent tests Ss<1, while the three strict transforms
test 2as,2bs,2cs<1. The equalities coincide at one exceptional/strict
crossing on the critical wall and give two independent local Mellin
denominators. This is consistent with the exact gamma pole and does not
silently replace the measure Jacobian by a one-dimensional one.

## 4. Independent finite spectra and a stronger explicit separator

On the N=3 cover only character pairs (1,1) and (2,2) avoid all three
zero circles. Each squared chord factor is 3, so the nonzero spectrum
is {3^S,3^S}; at S=6 the pseudo-determinant is 531441 and normalized
trace is 162. This calculation is independent of the author's Gram
characteristic polynomial. At N=4 use the exact squared chord lengths
(0,2,4,2); the resulting equal-S=6 spectra are:

| Weights | Nonzero spectrum at N=4 | Normalized trace |
| --- | --- | --- |
| (2,2,2) | 256 with multiplicity 6 | 96 |
| (3,2,1) | 128,256,512 each with multiplicity 2 | 112 |
| (4,1,1) | 128 with multiplicity 4; 1024 with multiplicity 2 | 160 |

All have rank 6, nullity 10 and pseudo-determinant
281474976710656=4^24. Thus even an explicit small-cover spectrum already
separates these examples after rank/pdet forgets them. Independently
expanding the infinite group-ring boundary gives first moments
90,120,168. The finite N=3 trace 162 is not any of these infinite traces;
aliasing has not been overlooked.

For arbitrary N the zero union has cardinality 3N-2, and each nonzero
value of each of u,v,uv occurs N-2 times on its complement. The product
of nonzero squared Nth-root chord lengths is N^2. These observations
reconstruct (5), including empty positive spectrum and pdet=1 for N=2.
The ordinary determinant remains zero. The infinite log integral is the
sum of three integrable circle log integrals and is zero; no character
independence is used to obtain determinant 1.

## 5. Constructor and execution boundaries

`weighted_root` first requires exactly weights,N,coefficient, then the
literal coefficient label Z, three actual integers in 1..6, and an
actual integer N in 2..5. Booleans are excluded. It constructs the
finite boundary and integer Gram matrix, checks rank and its
characteristic-polynomial pseudo-determinant, and independently compares
the Laurent constant coefficient with the integer moment formula.
The finite trace includes every exponent divisible by N in both
coordinates. The sufficient alias-free bound N>max(a+c,b+c) correctly
excludes all nonzero such exponents from the first-moment Laurent support.

The output explicitly denies runtime proof of the analytic law and
native building/Chow binding. The inherited object registry validates
supplied occurrence IDs, raw types and payload digests; this constructor
does not fabricate a producer for absent inputs. Its extra rule/interface
is a real bounded constructor, giving native totals 80/86; those totals
must not replace the separate frozen 54-section catalogue count.

Both author suites passed independently in the audit4 interpreter:
7 spectral tests and 3 constructor tests. Plain system python lacks
SymPy; this environmental failure is not a failed mathematical check.
The standalone review companion requires only Python's standard library,
imports no author module, and passes 942 exact checks: 256 moment samples,
64 beta-shape samples and 15 exact small-cover spectra. These remain one
mathematical family, not independent training examples or proofs of
analytic assertions.

The test-only sign expression (-1)**j produced floats for negative j.
The original bounded values remain exactly representable, so there was
no changed result. The author replaced it by an integer parity sign,
preserved the original code and receipts, and recorded the amendment in
`theory277-spectral-exactness-correction.md`. The native constructor
never called that test expression. The revised spectral suite was rerun.

The standing geometric/building and global benchmark gaps remain.
This review supports the explicitly supplied weighted abelian receiver,
not extensions to noninteger weights, nonabelian groups, arbitrary
positive traces, or geometric incidence realizations. Main adjudication
alone owns admission.

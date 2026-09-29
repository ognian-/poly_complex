# Theory318 independent review — ruler, source transfer, overlap and corners

Reviewer: the RDIC lane author, independent of the ruler/source and root
overlap/corner authors. Advisory mathematical and scoped implementation
review; root alone adjudicates. `automatic_promotions=0`.

Disposition: accept the ruler's stated local theorem, the narrowly declared
native formal results, and the guarded source-method transfer. No ruler
correction was required. Accept the overlap and four-corner mathematics
after the overlap normalization clarification recorded below. This is not
a final audit of the campaign's as-yet-unreviewed native-service wrapper.

## 1. Sharp quartic and all-points local inequality

Independently reconstructed the least-squares problem with the 3-by-2
transverse Jacobian A. The exact minimizer is
`-(A^T A)^(-1)A^T r=(-3/14,-5/14)`, and the residual is `(6,2,4)/7`,
whose half squared norm is 4/7. The arbitrary third correction component
adds precisely the kernel direction (0,1,1); fixing s removes this gauge.
The positive transverse Hessian is [[6,2],[2,10]], so the stated local
implicit-function branch and its quartic leading coefficient follow.
This does not convert the obstructed tangent into an exact motion.

The all-variable elimination identity has the correct inverse matrix and
signs. On the full radius-d box, the estimates for x0,y0 and both linear
identity coefficients hold because s>=1-d>0 and 2s-1>0. The bound on
`g(s)/(s-1)^2` is minimized at s=1+d, exactly giving the displayed k.
Cauchy--Schwarz then proves the all-points inequality without stationarity.
The limiting constant is 4/7 and the explicit corrected curve establishes
its asymptotic sharpness. No optimal fixed-box constant is claimed.

Equality in the inequality plus the original first two constraints forces
the one actual local zero. The reconstructed marks have separation one and
the correct positive circle radii. The second zero (-1,0,-1) really defeats
the corresponding positive global bound. The energy conventions are kept:
exact equation elimination gives leading coefficient 2, not the minimizing
4/7, and variable redundant-presentation metric transport is required to
preserve the full energy. The local least-squares energy is not silently
promoted to canonical physical geometry.

## 2. Exact repair and executable authority

The coefficient map sends a symmetric Gram to (q00,2q01,q11); the stated
right inverse repairs all three coefficients exactly. Symmetry is essential
to bounding the quadratic form by the maximum absolute row sum. The two
positive leading minors of Qhat-mu I prove the claimed strict floor, and
eta<mu preserves a positive reserve. In the native example eta=1/500,
so the retained lower floor is 999/500. A residual or approximate inverse
without this reserve would not justify the same conclusion.

The receiver enforces the fixed native parameters, actual box, rational
data, positive floor, symmetry and exact repair. It retains the global
and sphere-kernel nonclaims. The matrix repair is a native three-coordinate
operation, not an imported 99-by-99 source certificate.

Independently ran all 12 ruler tests successfully in the pinned audit Python
environment. Added a fresh manual least-squares reconstruction and 125
rational points in the new radius-1/7 box; every bound passed. This grid is
only corroboration of the written universal argument.

Re-ran the actual native Lean file successfully. Its four declarations
`jet_sos`, `jet_lower_bound`, `jet_equality`, and `obstruction_pairing` report
only propext, Classical.choice and Quot.sound. Source inspection confirms
that none is a placeholder or an assertion of the analytic box theorem,
the implicit-function theorem, source certificates or full geometry.

Operational note: the local glibc wrapper changes the working directory,
so the successful ruler test command used its absolute file path. The Lean
wrapper is at the repository root. Two initial invocation errors were
corrected; they are not failed mathematical checks.

## 3. Direct source verification and preserved boundaries

Read the pinned TeX itself, including minorant/three-point sections,
equality reconstruction, exact correction and positivity, large-exponent
rigidity/localization, the CM potential and its slow/fast estimates, and
the formal-source report. The mirror digest matches the intake packet.
No source mirror file or source companion repository was modified,
downloaded or executed.

The 13 interpolation conditions, repeated-index accounting, 36 pair
occurrences, and 12-times energy identity match the source. The positivity
of the moment matrices comes from actual projected complex coordinates,
not arbitrary Gram labels. The correction's 102 rows, 192 coordinates,
99-row selection, omitted dependencies, a1!=1/3 guard, and 2^-38 reserve
are correctly retained. The source's finite Gram table counts and
orthogonal reconstruction are reported as source-scoped, not independently
verified enumeration in this campaign.

The source separates family stationarity, rotation-free rigidity, packing
localization, and eventual convexity. Its CM construction defeats every
antiprism without identifying the global minimizer. The ruler correctly
does not call its obstructed zero mode a rotation symmetry, nor import a
sphere three-point kernel or global packing theorem.

The source's completed Lean report covers four stated results: logarithmic,
Coulomb, sufficiently-large Riesz, and the first CM example. Its all-exponent
companion extension and other CM variants are outside that reported set.
The intake accurately keeps this source-reported authority distinct from
the native Lean file actually checked here.

## 4. Root overlap review and addressed normalization correction

The two slit charts intersect in two components; their logarithm difference
is 0 above and 2 pi i below. A primitive correction with derivative fixed
is constant on each connected chart. Hence the constant-correction Cech
matrix [[-1,1],[-1,1]] is correct; its nonzero squared singular value is 4,
and its cokernel is the addressed overlap difference. Its harmonic residual
has energy `||r_minus-r_plus||^2/2`.

Requested that the normalization be explicit, so a defect (0,p) and the
matrix correction share the same units. Root resolved this in
`theory318-overlap.md`: normalized primitives are p Log_i/(2 pi i), and
the unnormalized corrections are multiplied by 2 pi i. The append-only
active receipt is `theory318-overlap-v2.json`; the earlier receipt remains
historical. Re-read this correction and accept it.

The independent coefficient variable matters: these are constant modules
in the spatial z direction, not a false module-linear derivative over
L-infinity of z. In particular this is not an assertion about arbitrary
holomorphic sheaf cohomology. Characteristic-zero pullback multiplies
the actual residue/period by the cover degree, and does not kill it.
All four overlap tests passed independently.

## 5. Root four-corner review

The first q-balancing quotient reduces the raw coefficient tensor from
dimension 16 to 4, and the last reduces it to 1. Independently computed
the ranks of the two separate relation spaces as 12 and 12, and their sum
as 15. Intermediate scalar-corner balancing adds no new relation. The
surviving addressed diagonal maps to E00, proving the coefficient map is
an isomorphism, not merely equal-dimensional.

Four octonion factors consequently leave dimension 4096 before the law
map, and each parenthesized map is onto dimension 8 by unit insertions.
Extending to pM multiplies the copy counts by the actual normalized trace
1/4, giving (1024,2,1022). These are not products of unspecified corner
trace ranks. The phi identity is the correct grade-wise coboundary
pentagon, not ordinary associativity of the ungraded multiplication.

Independently reconstructed the 64 octonion basis products by the separate
Cayley--Dickson implementation, matched them against the pinned table,
and checked the five parenthesization signs at all 4096 grade quadruples.
All four corner tests also passed. The nonzero coefficient witness retains
the actual associator, while a zero coefficient path correctly annihilates
all five addressed values without proving associativity.

Runtime boundary: the direct corner function caches its inherited table.
The final native wrapper must live-pin that source and the complete runtime
closure before every call, including warm-cache calls. Root acknowledged
this requirement; this review does not claim to have audited the final
wrapper before it exists. No change to the mathematical corner claims is
needed.

## SHA256 pins at review

```text
e2d0f1e3f3fbcc180e88b47e6157a7f004778db242ae799026107c60dd1cdea8  theory318-ruler.md
36dcb585438f7c4aa757fac63b35cddf0449f4a392314a9c8f4b206f0d944df2  theory318-ruler.json
fca3070ddfb3c117efc75381511aa69bb8cc84688519c3118d063a653e94666f  theory318-corpus-metric.md
c5feb4d377a7d98e030c98a97359ed3e05b7bb865212f6b7eb3fcb87ba15b331  theory318-corpus-metric.json
7d309a02cdd90bdc298e24f5dc4578b9ec156b4db9fb2606c8e37ba10ac7c4ea  apoly/theory318_ruler.py
9d44bb96dba4e001dfd5ef44e23fed1ce5a988e876d2abedfa45b066e78de273  tests/test_theory318_ruler.py
c05929a9b84bfe04c5c6c67d95f535a5f45e6dc1a6883a2f527fcc72436e2804  env-lean/EnvLean/Theory318Metric.lean
d4bc3e53c12f0163e220e91bfc78ff8c9153d4d9f4ef6b0169a03d2adc636414  ../poly-assist/sources/arxiv/2609.22077v1/source/paperThomson__2_.tex
317e946ae2e1add9f29c1a683be17b05e30791c0b2e388107813a1062d8db04f  theory318-overlap.md
66986f26de38c8d5cdfd8dfe3d2e72949be898298a5676eaf8104815145617e1  theory318-overlap-v2.json
c01ea226a90ed3ce81c1c1813222acbb92992a7d6e611fe7b83944ec5d3728ea  apoly/theory318_overlap.py
6d1939f386523b3c2a178596dfb0df0915b5a480f1674b45edba5ce7b372ca9f  theory318-corner.md
898726d4b58f3b52aecf9fbd658195db3bb7154c37f4384bdf1d6fc32f6e35de  theory318-corner.json
53856f42c939f1357cfb5f38f0971fb90f0c471fed324435e1cbe333829db792  apoly/theory318_corner.py
3b2b069dcb387a046b75875612cb6dee08837eea6f60e9324dca5b956b887113  tests/test_theory318_overlap.py
c86547a2ec221a7816b2f572e23cec2598e407e620e5acfcdf78f6be2ab48b5d  tests/test_theory318_corner.py
```

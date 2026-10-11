# Review correction: top-degree coefficient rounding

The constants 17 and 46/15 in the primary source19 adapter are valid upper
bounds produced by the declared source mechanism. They are not competitive
coefficient bounds on this receiver. The reason is the literal absence of C4.

For any rational or real 3-cochain f on the marked original X3, define
J(e)=floor(f(e)+1/2) on each marked 3-cell. Then J is integral,
|f-J|_infinity <= 1/2, and delta J=delta f=0 because C4=0. This argument needs
neither an integral cohomology section nor a primitive. The half-open centered
representative f-J lies in [-1/2,1/2). For each class in H3(X3;F/Z), choose any
representing cochain and lift its values to centered elements of F. Every such
lift is a cocycle. Therefore the lifting volume L3^F(X3) is at most 1/2 for every
subfield F of R. This does not assert that L3 is exactly 1/2.

The uniform coefficient-correction constant 1/2 is sharp whenever the family
contains a cochain with a half-integral value on at least one marked cell:
for that cell every integral J has error at least 1/2. This criterion holds even
for the actual fixed-period positive-half-square family. At
(a,b)=(161/324,0), addressed 3-cell 271 has value

    -1/324 - a = -1/2.

Here -1/324 is the retained compact harmonic value, while the coefficient of a
in the actual difference s_boundary0-s_boundary40 is -1 and that of b is zero.
Thus every integral coefficient correction has error at least 1/2, and direct
rounding attains at most 1/2 everywhere. The family-wide coefficient bound is
exactly 1/2. The independent cell computation is in
`top-degree-sharpness-check-v1.json`.

This does not change the Work2 minimax law: that law additionally optimizes an
exact real coboundary and therefore measures a different quantity. Nor does
it extend direct rounding to a receiver with nonzero outgoing differential.
For such a receiver, coefficientwise rounding need not retain delta f, and the
source19 integral-coboundary hypothesis and source mechanism again matter.

Advisory independent proof; root adjudication required. The historical bounds,
rounding construction, source attribution and sealed primary evidence remain
unchanged. No automatic promotion or full-parent closure follows.

# Theory 253 — finite spectrum to Mellin residues, with the correct multiplicity

This is a **manual receiver-local response** to the frozen Q253-B question.
The preprobe produced no typed construction, so search receives no first-origin
credit. It is a finite atomic example, not a general Fox-H, heat-kernel, or
contour-deformation theorem. `automatic_promotions=0`.

Let a finite nonnegative trace spectrum have addressed atoms
`(zero,0,5)`, `(e1,2,1/2)`, `(e2,2,3/2)`, `(e3,3,1)`.
After projecting out the zero atom, the heat function is

`H₊(t)=2e^(−2t)+e^(−3t)` for `t>0`.

For `Re(s)>0`, substituting `u=λt` in the defining Gamma integral gives

`M[H₊](s)=Γ(s)(2·2^(−s)+3^(−s))`.

The [NIST Gamma pole law](https://dlmf.nist.gov/5.2) gives, for each
integer `n≥0`, a *simple* pole at `s=−n` with residue
`(−1)^n(2·2^n+3^n)/n!`. The first three exact residues are
`3, −7, 17/2`, which recover positive mass and the first heat moment
`7` (with the contour-orientation sign accounted for). The finite
[coefficient checker](apoly/theory253_mellin_probe.py) independently
computes the moments and these residue coefficients; it does not certify
the analytic contour shift. The two exact tests include a forced rejection
when the zero atom has not been projected.

There is a useful **typed separator**: the repeated eigenvalue `λ=2` has
two occurrence addresses and aggregate weight `2`, but it does *not* turn
the Gamma factor into `Γ(s)^2`. Spectral degeneracy changes the numerator's
coefficient, while the Mellin poles remain simple. A fold can share the
`λ=2` computation only while retaining `e1,e2` as a reconstruction fibre.
Treating spectral multiplicity as analytic pole order would predict a
spurious double pole. This directly refines the original question's
“pole multiplicity” guard: the multiplicity must name **which factor or
occurrence** it belongs to.

The native intermediate is the *positive atomic measure* with typed trace
weights and address-preserving fold, followed by its Mellin transform. A
contour-residue expansion additionally needs a named vertical line, branch
(`t>0` here), decay and shift direction. For this finite exponential sum
those follow from standard Gamma decay, but no general Fox-H transfer or
new benchmark result is asserted. This manual construction can now become
a calibration case for later grammar search; it cannot be retroactively
counted as a search discovery.

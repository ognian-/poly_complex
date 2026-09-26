# Theory280 Mellin — secondary unrun readthrough, ownership collision retained

This duplicate draft was written over the primary review by a coordination
error, then immediately moved aside before its helper ran. The primary review
belongs to the Wave37 other-review agent; its original JSON was untouched.
This draft is not an additional independently executed review receipt.

Advisory independent reconstruction; `automatic_promotions=0`. Accept the
stated family, guard and same-germ continuation. No blocking issue found.
The exact companions do not replace the analytic proof.

The four Gamma factors contribute vertical exponential decay
`exp(-2*pi*|Im(s)|)` up to compact-parameter polynomial factors. Multiplication
by `exp(-sL)` leaves uniform exponential decay on compact substrips
`|Im L|<2*pi`. Fixed parameter derivatives add logarithmic factors and fixed
L derivatives polynomial factors, still integrable. The left poles remain
strictly to the left of c=1/4 and the a-family strictly to the right of
c+1=5/4. Hence the unit-shift contour argument is pole-free under precisely
the printed real-part guard.

Independently applying Gamma's functional equation gives
`s(s^2-epsilon^2)Theta(s)=(a-s-1)Theta(s+1)`. Since D acts as -s and the
change of variable to s+1 contributes `exp(L)(D+a)`, moving all terms to
one side yields `D^3-epsilon^2 D+exp(L)(D+a)`, with the author's signs.
Using the original c=1/2 for the unit shift would not be valid throughout
the parameter strip; the changed c is essential.

The general r-series has coefficient ratio O(n^-2), uniformly on slightly
larger compact parameter neighborhoods avoiding denominator zeros. Normal
convergence and Cauchy estimates justify every fixed derivative used in the
proof. Its ODE residual is exactly the zeroth term
`r(r^2-epsilon^2)exp(rL)`; the three root choices, and only those generically,
are homogeneous solutions. No unintended extra n-factorial is present.

For nonzero epsilon the leading raw derivative Vandermonde has determinant
`2 epsilon^3`. The stable basis change has determinant `epsilon^-3`, so its
Wronskian is two. Abel's identity makes it constant in L. Leading-asymptotic
control remains valid for complex epsilon in the stated disc because the
exponent sum is zero and all corrections gain an `exp(x)` factor. Evenness
of the series in epsilon gives removable, even stable divided differences;
continuity extends the Wronskian statement through collision.

The three leading residues are assigned correctly: s=0 gives c0, s=-epsilon
gives c-plus and exponent +epsilon, and s=+epsilon gives c-minus. Shifting
the upward contour to -1/2 crosses exactly these poles. The remaining left
integral and its needed L derivatives are O(exp(x/2)) as real x tends to
minus infinity. To make the uniqueness argument explicit, factor the raw
solution derivative matrix into its constant invertible Vandermonde, a
diagonal of `exp(r*x)`, and exponentially small corrections. Its inverse
applied to a difference and two derivatives of size O(exp(x/2)) forces
each constant solution coefficient to tend to zero because
`|Re epsilon|<1/8`. All coefficients are therefore zero. This works even
for purely imaginary epsilon; it does not require an ordering of real
exponents or informal cancellation of oscillatory terms.

Thus the residue combination is the actual integral germ, not merely a
solution of its differential equation. The stable Wronskian matrix at one
point holomorphically recovers its coefficients. That proves removability
of the individually divergent Gamma coefficient combinations and locally
uniform convergence of the entire continuation through epsilon=0. The
Theory273 initial germ then supplies exactly the printed collision triple
`Gamma(a)*((C^2+K)/2,C,1/2)`.

Translation by h=2*pi*i acts on the raw basis with eigenvalues
`1,exp(h epsilon),exp(-h epsilon)`. Reconstructing the stable coordinates
directly gives the displayed matrix and the limit
`[[1,h,h^2],[0,1,2h],[0,0,1]]`. Its square nilpotent response on the actual
collision coefficient vector is `h^2 Gamma(a) F0`, and its cube is zero.
Before collision the three eigenvalues are distinct in this disc and the
nonzero Gamma coefficients make the orbit cyclic. Prematurely replacing
its annihilator by `(M-1)^3` is false. The left-contour continuation retains
its subtracted leading residues and is not silently made homogeneous.

The independent helper imports no author code or numerical integral routine.
It checks 36 exact rational recurrence cases, including off-root defects,
through order ten; reconstructs the leading Vandermonde and stable monodromy
matrix; and checks removable leading divided differences and a premature-
unipotence hostile. The JSON pins both current and necessary inherited proof
interfaces. No claim extends to arbitrary Fox-H collisions, boundary integral
derivatives or unspecified contours.

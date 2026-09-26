# Theory282 opposed-pole Mellin receiver — independent review

Advisory verdict: accept the guarded continuation, principal part and contour
residual. No blocking sign, normalization or parameter-domain defect was
found. Root owns admission; `automatic_promotions=0`. This review retains an
independent alternate proof, not just agreement with the author's jet code.

On `Re s=-1/2`, all left leading poles remain to the right, their next
translates remain strictly left, and every right-family pole remains right
under `|a|<1/4, |alpha_i|<1/8`. The integrand has no pole on that line.
Four Gamma factors have compact-uniform vertical exponential decay
`exp(-2pi |Im s|)` up to polynomial factors; `exp(-sL)` permits precisely
the stated open strip `|Im L|<2pi`. Parameter derivatives add harmless
polynomial/logarithmic factors on compact subsets. This verifies the fixed
left-contour integral's joint holomorphy using the primary
[DLMF vertical Gamma estimate](https://dlmf.nist.gov/5.11#E9).

For the rectangle with right side upward, the contour orientation is
positive. Shifting left therefore gives `H=J+R`, with a positive triple
residue. Regularizing `Gamma(s)^3` as `Gamma(1+s)^3/s^3`, its logarithmic
jet is `-3 gamma s + 3 zeta(2) s^2/2`. Multiplication by the Gamma(a-s)
and exponential jets gives exactly
`Gamma(a)((L+psi(a)+3gamma)^2+psi1(a)+3zeta(2))/2`.

## Independent right-contour proof of the entire polar part

Let K use the same integrand on the fixed **right** line `Re s=1/2` upward.
It too is jointly holomorphic for `|a|<1/4, |alpha_i|<1/8` and the same
L strip: leading right poles lie strictly left of it, and their next
integer translates strictly right. No contour meets a pole.

Initially take separated real parameters and an ordinary separating line
between `max alpha_i` and a. Moving this line to `1/2` crosses only `s=a`.
Since `Gamma(a-s)` has residue **minus one** at s=a, positive right-upward
orientation gives

`H_(a,alpha)(L)=K_(a,alpha)(L)+exp(-aL) product_i Gamma(a-alpha_i)`.

This identity extends meromorphically to the stated polydisk. It immediately
proves the three simple pinch divisors and their printed residues. At the
triple confluence it becomes

`H_a(L)=K_a(L)+Gamma(a)^3 exp(-aL)`.

The analytic factor in the singular term is

`Gamma(1+a)^3 exp(-aL)
 = exp(-(L+3gamma)a + 3zeta(2)a^2/2 + O(a^3))`.

Dividing by a cubed recovers all three polar coefficients in the author's
equation (2), with no omitted negative power. It also proves that the
coincident simple divisors genuinely produce order three. This shorter path
and the author's left-contour residue derivation are both retained. The
fixed left and right integrals are different holomorphic correction terms;
neither becomes a native separating contour at the pinch.

The one-left-factor control is exactly the specialization of
[DLMF 5.13.1](https://dlmf.nist.gov/5.13#E1) with z=exp L and its narrower
`|Im L|<pi` sheet guard. It gives a simple Gamma(a) pole, so erasing the two
other occurrences loses actual singular-order information. The pole is
meromorphic in a and does not by itself create parameter branch monodromy.

For the ODE, the unit shift of the modified integrand cancels the leading
left triple pole via s cubed; no next left pole is crossed in that initial
shift. Its sign is `D^3+exp(L)(D+a)`. Analytic continuation preserves the
homogeneous equation for H. R is quadratic in L, so its third derivative
vanishes and applying the remaining term gives the printed inhomogeneity.
Consequently J has the **negative** residual, not the homogeneous equation.
The successive negative-a-power equations independently vanish.

The frozen independent helper imports no author campaign module. Its four
exact algebra checks use the right-residue logarithmic jet and regularized
left residue, not the author's digamma Laurent multiplication. Two fresh
complex-L quadratures check the right-contour identity both at confluence
and at distinct alpha=(0,.03,-.04), with a=.17 and L=-.3+.2i. Both errors
were about `2.94e-39` at 40 digits. These are diagnostics only; joint
holomorphy and contour deformation are established by the written argument.
One successful execution was retained; no author experiment was rerun.

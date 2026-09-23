# Theory 247 — local weighted spectrum is a coarse, not labelled, Hodge observer

For the Theory 242 collision germ

\[
f=x^2+y_1^8+y_2^8+y_3^8+y_4^8,
\]

the weighted-homogeneous spectrum is

\[
\operatorname{Sp}_f(t)
=t\left(1+t^{1/8}+\cdots+t^{6/8}\right)^4.
\]

This follows directly from weights ((1/2,1/8,1/8,1/8,1/8)), and is
within the weighted-homogeneous scope of
[Jung–Kim–Saito–Yoon](https://aif.centre-mersenne.org/item/10.5802/aif.3453.pdf).
The [six-check exact convolution](theory247-local-spectrum.json) gives
the ((-1))-monodromy bands (35,231,35), totaling 301. The 49
selected (p_{ab}=y_1^a y_2^{6-a}y_3^b y_4^{6-b}) all have spectral
degree (5/2) and therefore lie inside the 231-dimensional middle
band. The known (t^{3/2}) period power is compatible with this local
filtration after the existing Tate/degree conventions are applied.
It does **not** follow that the spectrum selects the 49 packet, much
less the 64 oriented rays or a global exceptional Chow lattice.

[Saito's microlocal (V)-filtration theorem](https://arxiv.org/abs/1612.08667)
compares Hodge ideals with positive-index microlocal (V)-pieces
*modulo the divisor ideal*, not as unquotiented global objects.
The same weights give minimal exponent 1; its first Hodge-ideal
threshold is compatible with (I_0=\mathcal O) and
(I_1\ne\mathcal O). This is a cheap local consistency test, not
the Theory 243 multi-(V) Gauss–Manin-to-cycle comparison.
The non-weighted main theorem of Jung–Kim–Saito–Yoon assumes
(f\in\mathfrak m^3), which fails here because of (x^2);
only their weighted-homogeneous specialization is used.

The necessary next map is still same-family, labelled and filtered:
local vanishing cohomology through proper semistable transport into
exceptional Chow/de Rham, retaining branch, orientation, Tate shifts,
and integral 2-primary information. `automatic_promotions=0`.

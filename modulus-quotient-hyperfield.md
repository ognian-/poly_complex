# Modulus quotient: a continuous residual laboratory

The quotient map

\[
 q:\mathbb C\longrightarrow\mathbb R_{\ge0},\qquad q(z)=|z|
\]

is the orbit quotient by `U(1)`.  Direct image of complex addition gives

\[
 r\boxplus s=[|r-s|,r+s].
\]

The triangle inequality proves necessity.  Conversely, for any `t` in the
interval and `r,s>0`, choose relative phase with

\[
 \cos\theta=\frac{t^2-r^2-s^2}{2rs};
\]

the law of cosines constructs representatives whose sum has modulus `t`.
Zero inputs are the evident singleton cases.

This is a continuous analogue of the finite Krasner quotient, and it adds an
important geometric control.  The carrier fibre over `r>0` is a circle,
while the fibre over zero is a point.  The positive fibres have nonzero
`H_1`; they are intrinsic orbit moduli, not cell-like pieces licensed for
Bing shrinking.

Evidence: [exact rational panels](evidence/modulus-quotient-hyperfield-v1.json).

> **Freeze evidence, not ontology.**

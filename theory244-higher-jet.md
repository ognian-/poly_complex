# Theory 244 — a third-jet gauge separator on the selected octic

The Theory 243 mixed Hessian vanishes on the ordered pair-plane
incidence tangent. An exact fixed-chart third derivative initially
looked like a new obstruction, but a projective-coordinate gauge test
rejects that interpretation.

For the selected anti-plane class, take the cubic test directions
`T1=x^5 y^2 s`, `T2=x^6 y s`, `W=x^5 y s^2` and the observer
`(x^2-y^2)s^2 t^6`. Two independent Griffiths pole-reduction orders
give the raw derivative `-768 C`, where `C` is the shared nonzero
plane-period normalization. The same moduli tangents can be written
`T1=x^7s+R1`, `T2=y^7s+R2`: the first terms are Jacobian/projective
coordinate gauge, while `R1,R2` vanish on both planes. Substituting
the fixed-plane representatives yields raw cubic zero. A geometric
sum-class control gives `-2048 C` in the original chart. Exact first
IVHS and selected mixed-Hessian controls vanish in both gauges.

Thus **a raw third derivative is not an intrinsic Hodge obstruction**.
The next native object is a covariant third jet of the normal section
on a projective-coordinate slice, including incidence acceleration and
Gauss–Manin connection terms. Only then may a nonzero cubic be used to
remove a formal Hodge arc. The independent exact polynomial checker is
`theory244-higher-jet-candidate.py`; it reports a bounded separator,
not a full Hodge local scheme.

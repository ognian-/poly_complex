# Finite `tau` towers split into a value and a residual lift tree

Status: finite vector-space theorem. Date: 2026-09-07.

Let `V_M = F_p[q]_{<=M}` and define

\[
 \tau:V_{pM}\longrightarrow V_M,
 \qquad \tau\left(\sum_i a_iq^i\right)=\sum_j a_{pj}q^j.
\]

The Frobenius exponent map `phi(q^j)=q^(pj)` is a section.  Hence

\[
 V_{pM}=\varphi(V_M)\oplus K_M,
 \qquad
 K_M=\langle q^i:p\nmid i,\ 0\le i\le pM\rangle.         \tag{1826.1}
\]

Consequently

\[
 \dim K_M=(p-1)M,
 \qquad |\tau^{-1}(f)|=p^{(p-1)M}.                        \tag{1826.2}
\]

After `d` levels,

\[
 \ker(\tau^d:V_{p^dM}\to V_M)
 \text{ has dimension }(p^d-1)M,                         \tag{1826.3}
\]

so every terminal value has `p^((p^d-1)M)` compatible top-level lifts.
The canonical section chooses every discarded coefficient to be zero, but
the fold itself does not choose that section.

This gives a lossless representation

\[
 f_{n+1}\longmapsto(\tau f_{n+1},,
 (a_i)_{p\nmid i}),                                      \tag{1826.4}
\]

and a nested residual tree under iteration.  It is a finite algebraic model
of the Iwasawa inverse-system shape, not an identification with
`M_Iw`, `A_inf`, or a cyclotomic synthetic spectrum.


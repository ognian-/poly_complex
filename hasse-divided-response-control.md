# Hasse control of principal-unit thickness

Status: exact finite theorem. Date: 2026-09-07.

If `u=1+3r` and `v=1+3s`, their raw coordinates obey

\[
 r\star s=r+s+3rs\pmod 9.                              \tag{1892.1}
\]

The bilinear term is invisible modulo three and is precisely the first
nonlinear thickness response.  The divided logarithm is the cubic
polynomial

\[
 L(r)=r-6r^2+3r^3\pmod9,                              \tag{1892.2}
\]

and exhaustive calculation proves `L(r star s)=L(r)+L(s)`.

Along a direction `s`, its Hasse coefficients are

\[
 (L(r),\ s-3rs,\ -6s^2,\ 3s^3).                       \tag{1892.3}
\]

The cubic coefficient is genuinely nonzero.  Ordinary third differences
erase it because they multiply it by `3!`, which is zero on this coefficient
modulo nine.  This is a concrete reason to retain divided/Hasse response
data instead of relying on ordinary finite differences.

The result is restricted to the displayed Artin ring and finite polynomial;
it does not assert unrestricted p-adic analyticity.

Evidence: [certificate](evidence/hasse-divided-response-control-v1.json).

> **Freeze evidence, not ontology.**


# The fixed-exterior obstruction to narrow A2 surgery

Status: proved in the declared fixed-exterior sector. Date: 2026-09-06.

## Setup

Let the two parent sheets of the stable A2 extension have phases

\[
 \phi_2=\frac14,\qquad \phi_1=\frac34,
\]

and let a proposed horizontal surgery agree, outside a compact set, with a
nonempty end of each parent sheet. Write \(\Theta(L')\) for the phase values
on the resulting support and

\[
 \operatorname{amp}(L')=\sup\Theta(L')-\inf\Theta(L').
\]

This is deliberately the hostile control frozen in Work 1586: the exterior
phase rays are not allowed to move.

## Proposition 11 (fixed-exterior lower bound)

Every such compactly supported surgery satisfies

\[
 \operatorname{amp}(L')\geq \phi_1-\phi_2=\frac12.
\tag{A2.1}
\]

Indeed, unchanged nonempty exterior ends put both \(\phi_2\) and \(\phi_1\)
in the closure of \(\Theta(L')\). Hence its infimum is at most \(\phi_2\)
and its supremum is at least \(\phi_1\). The interior geometry, however
complicated, cannot change this endpoint inequality.

Consequently the support cannot lie in

\[
 \left(\frac12-\varepsilon,\frac12+\varepsilon\right)
\]

for any \(\varepsilon<1/4\). Compact local smoothing with fixed exterior
sheets therefore cannot establish the arbitrary narrowness demanded by the
source conjecture.

## What the obstruction does not say

The proposition is not a no-go theorem for narrow representatives. It does
not cover a construction that changes the exterior globally, changes the
geometric support class, or transfers the extension from two geometric
sheets into a coefficient object on one sheet. It says exactly that local
horizontal surgery cannot erase phase data still present at infinity.

This is a useful ontology correction. The nonzero extension need not be
stored as two separated geometric phase rays; it may instead be stored in a
microlocal coefficient label. Works 1606--1608 test that vertical option.

> **Freeze evidence, not ontology.**

# Derived fold base-change theorem

Status: proved for perfect two-term fold complexes over $\mathbb Z$.
Date: 2026-09-05.

Let

\[
C=[P^0\xrightarrow dP^1]
\]

be a two-term complex of finite free abelian groups, such as a presentation
of the mismatch complex of a linear relation fold. For any abelian group
$S$, derived base change gives the universal-coefficient sequence

\[
0\to H^0(C)\otimes S
\to H^0(C\otimes^{\mathbf L}S)
\to\operatorname{Tor}_1^{\mathbb Z}(H^1(C),S)\to0,
\tag{1}
\]

and

\[
H^1(C\otimes^{\mathbf L}S)\cong H^1(C)\otimes S.
\tag{2}
\]

Thus a new trajectory after specialization need not descend from an integral
trajectory; it can be the Tor shadow of an integral obstruction.

## Vertical-fold witness

For $A=0,B=c,D=0$, retain the integral relation presentation

\[
\mathbb Z\longrightarrow T^*\mathbb Z,
\qquad x\longmapsto(0,cx).
\]

Folding away the port has mismatch complex

\[
C_c=[\mathbb Z\xrightarrow c\mathbb Z].
\tag{3}
\]

For $c\ne0$, it has no integral excess and obstruction
$H^1(C_c)=\mathbb Z/c$. Modulo $p\mid c$, the differential becomes zero:
one invisible trajectory and one obstruction survive. The new trajectory is

\[
\operatorname{Tor}_1^{\mathbb Z}(\mathbb Z/c,\mathbb F_p).
\tag{4}
\]

Taking the image relation after specialization sees only the zero boundary
image and discards its now-invisible generator. Base-changing the perfect
presentation retains both. Flat localization, including rationalization,
creates no Tor and commutes with homology.

## Consequence

Derived fold base change is controlled by the presentation complex, not by
the set-theoretic or submodule image alone. A base-change adapter must retain
the chain map, the obstruction module and its Fitting ideal. Image equality
after specialization is a coarser observer.

The theorem is over $\mathbb Z$. General rings require a Tor spectral
sequence and finite Tor-amplitude; no universal two-row formula is asserted.

> **Freeze evidence, not ontology.**

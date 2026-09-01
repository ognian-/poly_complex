# Work 632 — EML branch and jet fibres

Status: complete. Date: 2026-09-01.

EML carries two different hidden fibres.

First, the exponential cover

\[
\exp:\mathbb C\longrightarrow\mathbb C^\times
\]

has kernel \(2\pi i\mathbb Z\). Hence the logarithms of a fixed nonzero
value form a \(\mathbb Z\)-torsor:

\[
\operatorname{Log}_k y=\operatorname{Log}_0y+2\pi i k.
\tag{EML.1}
\]

Monodromy around a loop of winding \(w\) acts by \(k\mapsto k+w\). A
continuous branch over a domain exists exactly when the map to
\(\mathbb C^\times\) lifts through the exponential cover, equivalently when
its induced winding homomorphism vanishes.

For the EML primitive,

\[
E(x,y;k)=e^x-\operatorname{Log}_k y
=E(x,y;0)-2\pi i k.
\tag{EML.2}
\]

Its value retains the branch, while

\[
dE=e^x\,dx-\frac{dy}{y}
\tag{EML.3}
\]

and every positive derivative are branch-independent. Consequently the
Jacobian pullback Gram is blind to the logarithmic sheet even though the
value is not. A \(0\)-jet with value and a derivative-only metric are
different observers.

The EML tree itself can quotient the branch fibre. Since \(E(u,1)=e^u\),

\[
\boxed{
E(E(x,y;k),1)
=\exp(e^x-\operatorname{Log}_k y)
=\frac{\exp(e^x)}{y},\qquad y\ne0.}
\tag{EML.4}
\]

Every internal branch gives the same output. Thus an EML network can contain
a branch-sensitive intermediate cell whose entire torsor is annihilated by
a later cell. Branch data must be tracked locally even when the composite
semantic object descends.

Second, finite jet truncation is an additive kernel torsor. For
degree-at-most-four polynomials over a field \(k\),

\[
J^r:k[x]_{\le4}\longrightarrow k[x]_{\le r},
\]

the fibre of a fixed \(r\)-jet is affine under

\[
x^{r+1}k[x]_{\le4}.
\tag{EML.5}
\]

Over \(\mathbb F_p\) it has order \(p^{4-r}\). All 1100 polynomial/jet rows
over \(\mathbb F_2,\mathbb F_3\), for \(0\le r\le3\), realize that torsor.
Successive truncations give exact nested kernels:

\[
0\to x^{s+1}k[x]_{\le4}
\to x^{r+1}k[x]_{\le4}
\to x^{r+1}k[x]_{\le s}\to0.
\tag{EML.6}
\]

Twenty nested controls verify the order formula.

The two fibres are orthogonal:

- distinct logarithmic branches differ by a constant but have identical
  positive jets;
- two polynomial germs can have the same finite jet while having no
  monodromy at all;
- an outer exponential kills logarithmic translations, but does not
  generally kill higher Taylor coefficients.

This strengthens EML in isolation. Its uniform cell is not merely a syntax
generator: it has internal quotient maps, branch torsors, derivative-blind
directions, and nested kernels that can be represented by the typed fibre
calculus.

Finite cyclic branch quotients of orders two through twelve were used only
as exact controls. They do not replace the infinite logarithm cover, and the
finite polynomial census is not a classification of analytic germs.

~~~text
jet records                    1100
jet fibre panels                  8
nested-jet controls              20
finite branch controls           11
checks                           22 / 22
~~~

> **Freeze evidence, not ontology.**

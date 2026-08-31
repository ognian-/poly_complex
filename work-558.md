# Work 558 — Prime-switched infinitesimal thickness

Status: complete. Date: 2026-08-31.

The unseeded tournament pair admits an exact Laurent-ring theorem.  Put

\[
H_{a,b}=\begin{pmatrix}a&q&0\\0&b&q\end{pmatrix},
\qquad q=z-1,
\]

and take \((a,b)=(2,3)\) or \((3,2)\).  Since \(q\) is prime and divides no
nonzero integer,

\[
\ker H_{a,b}=R(q^2,-a q,ab).
\]

Attaching the corresponding (4)-cell kills cellular \(H_3\).  The maximal
minor ideal is

\[
I_{a,b}=\operatorname{Fitt}_0(\operatorname{coker}H_{a,b})
=(ab,a q,q^2).
\]

Consequently

\[
I_{2,3}=(6,2q,q^2),\qquad
I_{3,2}=(6,3q,q^2).
\]

They are incomparable.  The map
\(R\to\mathbb F_2[\varepsilon]/(\varepsilon^2)\),
\(z\mapsto1+\varepsilon\), annihilates \(I_{2,3}\) but detects \(3q\) in
\(I_{3,2}\); characteristic three reverses the roles.  Hence the two
cokernel—and therefore \(\pi_2\)—modules are not isomorphic.

Nevertheless,

\[
\sqrt{I_{2,3}}=\sqrt{I_{3,2}}=(6,q),
\]

so both have the reduced support
\(V(2,q)\cup V(3,q)\).  At every residue field their cokernel dimensions
agree: zero off this support and one on it.  At \(q=0\), both full chain
complexes have

\[
H_2\cong\mathbb Z/6,
\qquad H_3\cong\mathbb Z/6,
\qquad H_4=0.
\]

First-order neighborhoods reveal what all field points miss.  Over
\(D_p=\mathbb F_p[\varepsilon]/(\varepsilon^2)\), the cokernel dimension is
two when \(p\mid a\), one when \(p\mid b\), and zero otherwise.  Thus

\[
\begin{array}{c|cc}
&p=2&p=3\\ \hline
H_{2,3}&2&1\\
H_{3,2}&1&2
\end{array}
\]

and the local Fitting lengths obey the same transposition.  Swapping the
arithmetic factors does not move the reduced support; it moves which prime
carries the doubled monodromy thickness.

This is the campaign's required unseeded discovery.  It was proposed by a
collision of typed observers, proved by exact quotient certificates, and is
strictly stronger than the bounded finite-field evidence that found it.
Nothing is inferred yet about equality or inequality of the corresponding
Whitehead \(\Gamma\)-modules.

> **Freeze evidence, not ontology.**

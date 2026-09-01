# Work 605 — The minimal defect through five observers

Status: complete. Date: 2026-09-01.

Fix \(N=12\) and the three unit actions

\[
a=1,\qquad b=5,\qquad c=7
\]

on \(M=\mathbb Z/144\), with \(q=12a\). The two comparisons
\((1,5)\) and \((1,7)\) are the complementary Work 602 winners.

The complete scalar coefficient/\(q\) filtration collides. For every unit
\(a\),

\[
qM=12aM=12M,\qquad q^2M=0.
\tag{OI-1}
\]

Therefore every quotient by a coefficient subgroup plus a \(q\)-power, and
every adjacent scalar transition among those quotients, is independent of
\(a\).

The first nonscalar separator is the normalized connecting map

\[
\beta_q:M/12M\longrightarrow12M,\qquad
\beta_q([x])=a[x].
\tag{OI-2}
\]

Factorization records the same coefficient in another chart:

\[
\operatorname{Fitt}_0(M_a)=(144,q-12a).
\tag{OI-3}
\]

The three full ideals are distinct. Evaluation at \(q=12a\pmod {144}\)
kills the \(a\)-ideal but sends \(q-12b\) to \(12(a-b)\ne0\) for the
selected residues. Their reduced support nevertheless collides:

\[
\sqrt{\operatorname{Fitt}_0(M_a)}=(6,q).
\tag{OI-4}
\]

Quadratic transport repeats the pattern at a higher layer. All three
\(\Gamma\)-modules have identical scalar coefficient/\(q\) profiles on
\(\mathbb Z/288\), with \(q\)-image order \(12\) and \(q^2=0\). Their full
deck multipliers

\[
169,\quad265,\quad25
\]

are distinct, and the latter two are neither \(169\) nor \(169^{-1}\).

Finally, Work 599 realizes each action by an eight-cell complex with

\[
\pi_1=\mathbb Z,\qquad
\pi_2=M_a,\qquad
\pi_3=\Gamma(M_a).
\]

The empty global sign intersection on \(\pi_2\) proves that neither winner
is homotopy equivalent to the base realization, for any choices of
spherical four-cell lifts. The full \(\pi_3\)-action supplies a second
separator, but it is not needed for that obstruction.

Thus the same defect has five compatible readings:

~~~text
scalar filtration     collision
normalized extension  separation
Fitting thickness     separation; reduced support collision
quadratic action      scalar collision; full-action separation
finite topology       choice-independent homotopy inequivalence
~~~

No row is promoted as a universal reflector.

> **Freeze evidence, not ontology.**

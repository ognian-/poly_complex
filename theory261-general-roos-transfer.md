# Theory261 — the missing degree-minus-two correction

Main integration strengthens the [two-term Roos theorem](theory261-homotopy-roos.md)
without altering its finite receiver. The earlier proof retains the exact
term that initially restricted the conclusion to graph cochains.

Suppose a countable tower C_n of cochain complexes is supplied with normalized
stage contractions (i_n,p_n,s_n) onto zero-differential graded groups H_n:

\[
pi=1,\quad 1-ip=ds+sd,\quad ps=si=s^2=0.
\]

Here “stage contractions” includes that i and p are cochain maps:
di=0 and pd=0. These are hypotheses, not consequences of the displayed
ungraded identities alone.

Let F denote the shift using arbitrary supplied cochain bonding maps and set
bar F=pFi. On R(C) with D(x,y)=(dx,(1-F)x-dy), use

\[
 I=\begin{pmatrix}i&0\\-sFi&i\end{pmatrix},\qquad
 P=\begin{pmatrix}p&0\\pFs&p\end{pmatrix},\qquad
 K=\begin{pmatrix}s&0\\-sFs&-s\end{pmatrix}.
\]

Then I,P are cochain maps, PI=1, 1-IP=DK+KD, and KI=PK=K^2=0.
There is **no restriction to two cochain degrees** in this algebraic statement.
Existence of the normalized stage contractions is a hypothesis, not inferred
from Betti ranks or from finite-dimensional rational calculations.

Proof. The inclusion/projection calculations and PI identity are unchanged
from the preceding theorem. For K_0=diag(s,-s), the only remaining defect is

\[
 (DK_0+K_0D)-(1-IP)
   =\begin{pmatrix}0&0\\sFs\,d-dsFs&0\end{pmatrix}.
\]

The lower-left entry B=-sFs contributes -dB+Bd=dsFs-sFs d and cancels
this defect. The side conditions reduce respectively to
-sFs i+s^2Fi=0, pFs^2-psFs=0, and -sFs^2+s^2Fs=0.
All compositions have the indicated degrees. In graph cochains sFs=0 by
degree, recovering the earlier simpler K. No infinite series, convergence
assumption, or higher unprovided comparison has entered: there are only two
Roos columns, and every component formula uses finitely many adjacent-stage
maps. End proof.

This is the two-column instance of homotopy-transfer/perturbation mathematics,
proved here directly. It does not assert novelty of the general method. The
new campaign contribution is the explicit correction, its independently
checked signs, and its binding to the inherited strict-compatibility debt.

For bounded graded H this gives the direct sum of the degreewise countable
derived limits with their shifts. For unbounded H, retain the displayed
Roos complex degreewise; no interchange of infinite direct sums/products is
asserted. Ordinary inverse limits still need separate arguments. Neither
the all-stage hypotheses nor a native solid/condensed realization follow
from checking finite prefixes. The implemented receiver still checks only
integral two-term finite diagrams. Authority: main mathematical proof and
independent algebraic review, not Lean verification.

The strengthened successor is now a **native completed realization** or
non-sequential higher-diagram coherence, not merely removal of graph grading.
The explicit edge-homotopy obstruction in the preceding theorem remains:
changing the supplied homotopies may change the induced derived-limit map.

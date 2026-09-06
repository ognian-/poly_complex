# Rescaled block-parametrix theorem

Status: abstract theorem proved; painted hypotheses not inferred. Date: 2026-09-06.

After removing finite matching modes and transporting a Fredholm operator to
the rescaled slow/fast splitting, write

\[
 D=\begin{pmatrix}A&B\\ C&F\end{pmatrix},\qquad
 S=A-BF^{-1}C.
\]

If $F$ and $S$ are invertible, block elimination gives

\[
 D^{-1}=\begin{pmatrix}
 S^{-1}&-S^{-1}BF^{-1}\\
 -F^{-1}CS^{-1}&F^{-1}+F^{-1}CS^{-1}BF^{-1}
 \end{pmatrix}.
\tag{1501.1}
\]

For max direct-sum norms, bounds $\|S^{-1}\|\le q$,
$\|F^{-1}\|\le f$, $\|B\|\le b$, and $\|C\|\le c$ imply

\[
 \|D^{-1}\|\le
 \max\{q(1+bf),\ f[1+cq(1+bf)]\}.
\tag{1501.2}
\]

Consequently the painted PA-LIN problem reduces, after separately checking
uniform chart equivalence, fast inversion, and coupling bounds, to one
uniform gap for the reduced slow/matching Schur operator over the compactified
$r/\varepsilon$ ratio and every painted collar. The reduction is an
equivalence under those auxiliary hypotheses, not a proof that the selected
Cauchy--Riemann family satisfies them.

The diagonal control $D_t=\operatorname{diag}(t,1)$ shows the remaining
condition is essential: its fast inverse is uniformly bounded and every
$D_t$, $t>0$, is invertible, while $\|D_t^{-1}\|=t^{-1}$. Pointwise
Fukaya--Oh or gluing results therefore cannot replace a uniform Schur gap.

> **Freeze evidence, not ontology.**

# Theory 251 — an exact nilpotent fold residual

The paper `2609.04023v1` was already source-scoped in
[Theory 246](theory246-corpus.md); this is **not** its first ingestion. The new
receiver-local step is to calculate what a support-only fold loses in its
explicit $(2,3)$-weighted blowup of the origin. The pinned source is
`../poly-assist/sources/arxiv/2609.04023v1/source/cleanedup.tex`, SHA-256
`fb8be7e51db16426ef43be3d5a45a4d4901e7b4f9511adb344d268b52316da2a`,
especially the graded presentation and fibre comparison near lines 548–611.
The source also distinguishes its representable ordinary-blowup theorem from
the weighted surface theorem; neither is a theorem about an arbitrary fold.

Let $S=\mathbb Q[u,v,s]$, $B=(u,v)$, and $U=\operatorname{Spec}S\setminus
V(B)$, with weights $\deg u=2,\deg v=3,\deg s=-1$. In the source's
underived graded presentation, the ordinary centre fibre is cut by

\[
I=(s^2u,s^3v),
\]

whereas the exceptional Cartier divisor is cut by $J=(s)$. The quotient
stack presentation retains this graded ideal comparison; we do not identify
its stack and coarse realizations.

On $D(u)$, $I=(s^2)$. Hence $s\ne0\bmod I$ but $s^2=0\bmod I$.
On $D(v)$, $I=(s^2u,s^3)$; restricting further to $u=0$ gives
$\mathbb Q[v,v^{-1},s]/(s^3)$, where $s^2\ne0$. The sheaf kernel

\[
K=\ker(\mathcal O_F\longrightarrow\mathcal O_E)=J/I
\]

therefore has $K\ne0$, $K^2\ne0$, and $K^3=0$. Locally the reduction of
both fibre charts is $s=0$, so $F_{\mathrm{red}}\simeq E$, but $F\not\simeq
E$. Equivalently, $s^3\in I:B^\infty$, since both $s^3u$ and $s^3v$
belong to $I$, while $s^2\notin I:B^\infty$: for every $n$, the
monomial $s^2v^n$ is divisible by neither generator of $I$.

The hostile ordinary-weight control is $I_{1,1}=(su,sv)$. On $U$, either
$u$ or $v$ is invertible, so $I_{1,1}=(s)=J$. A reduced-support observer
reports the same exceptional support in both controls, while the native
Cartesian fibre comparison separates them. The exact monomial checker is
[theory251_weighted_fold.py](apoly/theory251_weighted_fold.py), with independent
hostile tests in [test_theory251_weighted_fold.py](apoly/test_theory251_weighted_fold.py).

This is a bounded Work2/fold separator:

\[
\text{same reduced support}\quad\not\Rightarrow\quad
\text{native Cartesian fibre}.
\]

A faithful typed residual for this example retains the base map, weights,
stack/coarse status, graded ordinary-fibre ideal $I$, exceptional ideal
$J$, and the nilpotent comparison $K$, not only $E$ or one numerical
nilpotence order. The existing [smooth toric star-subdivision fold](toric-star-subdivision-fold.md)
does not retroactively gain this weighted receiver. No general theorem for
weighted contractions, derived fibres, or semistable charts follows without
their own native presentation. The source example is source-scoped; the
monomial argument is an exact local reconstruction over $\mathbb Q$, not a
Lean formal proof.

# $p$-adic fold-completion theorem and $\varprojlim^1$ guard

Status: proved for the displayed perfect complex; hostile inverse system
proved. Date: 2026-09-05.

For

\[
C=[\mathbb Z\xrightarrow{p^r}\mathbb Z],\qquad
C_n=C\otimes\mathbb Z/p^n,
\tag{1}
\]

each finite level has paired homology of order $p^{\min(r,n)}$ in degrees
$0$ and $1$.  Nevertheless

\[
\mathbf R\!\varprojlim_n C_n
\simeq[\mathbb Z_p\xrightarrow{p^r}\mathbb Z_p]
\tag{2}
\]

has $H^0=0$ and $H^1=\mathbb Z/p^r$.  The finite-level kernel classes do not
form a surviving compatible class: at every target level, images from deep
enough kernel levels are zero.  This tower is Mittag–Leffler, as is the
eventually constant cokernel tower, so the relevant $\varprojlim^1$ terms
vanish.

## Hostile tower

For

\[
\mathbb Z\xleftarrow{\,2\,}\mathbb Z
\xleftarrow{\,2\,}\cdots,
\tag{3}
\]

the images $2^k\mathbb Z$ never stabilize.  In the cokernel description of
$\varprojlim^1$, take $b_i=1$ for even $i$ and $0$ for odd $i$.  Solving
$a_i-2a_{i+1}=b_i$ would force

\[
a_0=\sum_{j\ge0}4^j=-\frac13\quad\text{in }\mathbb Z_2,
\]

which is not an integer.  Hence this sequence represents a nonzero
$\varprojlim^1$ class.

The formal-fold receiver must therefore store whether a limit is ordinary or
derived and the condition—finite free/perfect terms, surjectivity, or
Mittag–Leffler stabilization—that permits exact passage.  This result does
not identify adic completion with condensed solidification.

> **Freeze evidence, not ontology.**

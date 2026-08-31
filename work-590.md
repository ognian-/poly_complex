# Work 590 — A finite CW realization of the extension pair

Status: complete. Date: 2026-08-31.

Let \(R=\mathbb Z[z,z^{-1}]\), \(q=z-1\), and let \(A\) be a two-by-two
matrix over \(\mathbb F_p\).  The module

\[
M_A=(\mathbb Z/p^2)^2,\qquad q=pA,
\]

has the exact free resolution

\[
0\longrightarrow R^2\xrightarrow{S_A}R^4
\xrightarrow{P_A}R^2\longrightarrow M_A\longrightarrow0,
\]

where

\[
P_A=\begin{bmatrix}p^2I&qI-pA\end{bmatrix},
\qquad
S_A=\begin{bmatrix}-(qI-pA)\\p^2I\end{bmatrix}.
\]

Certainly \(P_AS_A=0\).  Conversely, if

\[
p^2u+(qI-pA)v=0,
\]

then reduction modulo \(p\), where \(q\) is a non-zero-divisor, first gives
\(v=pv_1\) and then \(v_1=pw\).  Cancellation of \(p^2\) gives
\(u=-(qI-pA)w\).  The lower block \(p^2I\) also makes \(S_A\) injective.
The cokernel is exactly the displayed module, and \(z=1+pA\) has inverse
\(1-pA\).

This resolution has a finite topological realization.  Start with

\[
\langle x,z\mid A:x, B:x, C:x\rangle,
\]

whose fundamental group is \(\mathbb Z\) and whose universal-cover
second homology has basis \(S_1=A-B,S_2=B-C\).  Attach four \(3\)-cells
along the four columns of \(P_A\).  Hurewicz identifies those columns with
actual spherical attaching classes.  In the resulting simply connected
cover, the Hurewicz map \(\pi_3\to H_3\) is onto.  Choose two spherical
classes mapping to the columns of \(S_A\), and attach two \(4\)-cells along
representatives of those classes.

The universal-cover cellular complex is therefore

\[
0\to R^2\xrightarrow{S_A}R^4\xrightarrow{BP_A}R^3
\xrightarrow{d_2}R^2\xrightarrow{d_1}R\to0,
\]

and direct calculation gives

\[
H_4=H_3=0,qquad H_2=M_A,qquad H_1=0.
\]

Whitehead's exact sequence for the integral simply connected cover now
gives, naturally for the deck action,

\[
\boxed{\pi_3(X_A)\cong\Gamma(M_A).}
\]

Thus Work 589's characteristic-three full-action separator and its
two-primary scalar separator are actual \(\pi_3\)-module distinctions, not
conditional algebraic shadows.  The construction uses twelve cells and is
a finite CW complex; no regular-CW or preferred geometric embedding is
claimed.

Reference: [J. H. C. Whitehead, *A Certain Exact Sequence*
(1950)](https://doi.org/10.2307/1969511).

> **Freeze evidence, not ontology.**

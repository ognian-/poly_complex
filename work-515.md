# Work 515 — the minimal nested Peiffer carrier

Status: complete. Date: 2026-08-31.

## Constructed witness

The v2 archive realizes the Work-513 carrier exactly:

\[
|K_0|=3,\qquad |K_1|=7,\qquad |K_2|=7,\qquad |K_3|=4.
\]

Both ordered forest edges occur inside attaching words, all three literal
shells expand and freely reduce, and the Peiffer record for
\(P=R,Q=fSf^{-1}\) validates in its separate certificate lane.

The Peiffer face-token word retains four terms after free reduction.  Its
expanded edge boundary reduces to the empty word, while its ordinary face
linearization is the zero vector.  This is the intended strict separation
between a crossed-module law and a linear relation column.

## Exact ordinary shadow

In sorted edge order `a,b,f,g,t,x,z`, face order `A,B,D,R,S,T,X`, and
3-cell order `coherence-ab,coherence-bx,coherence-composite,peiffer-rs`,

\[
\operatorname{rank}(d_1,d_2,d_3)=(2,4,3),
\qquad d_1d_2=d_2d_3=0.
\]

The first three columns of \(d_3\) are

\[
\begin{aligned}
C_{ab}&=A-B+R,\\
C_{bx}&=B+S-X,\\
C_{\mathrm{composite}}&=D-R-S,
\end{aligned}
\]

and are independent.  They span all three dimensions of \(\ker d_2\).
The Peiffer column is zero.

The rational profile is

\[
(H_3,H_2,H_1,H_0)=(1,0,1,1).
\]

Integral reduction gives Smith invariants `(1,1,1,2)`, hence

\[
H_1\cong\mathbb Z\oplus\mathbb Z/2,
\qquad H_2=0,
\qquad H_3\cong\mathbb Z
\]

for this typed ordinary shadow.  The last class records that a Peiffer
3-cell exists, but its zero column does not retain which relators, action
word, base, or whiskers define it.

The nonabelian presentation reduces independently to

\[
\pi_1K\cong\langle t,z\mid t^2\rangle
\cong\mathbb Z/2*\mathbb Z.
\]

No nonzero \(\pi_2\) claim follows from the Peiffer certificate or the
ordinary \(H_3\) shadow.

~~~text
archive  evidence/nested-peiffer-carrier-v2.json
sha256   cb3ff2161772163409a33fe17464d098e17ce3dfef9e04098540b727f1f310fa
report   Coh_poly/work515-nested-peiffer-carrier/v1
digest   7c7930f485f1f149882b61c9350cb095e2277b69a63683720a84cb04e25d83f6
~~~

> **Freeze evidence, not ontology.**

# $p$-adic fold comparison nerve

Status: proved for full-rank integral two-by-two presentations.
Date: 2026-09-05.

For $C_M=[\mathbb Z^2\xrightarrow M\mathbb Z^2]$ with nonzero determinant,
the comparison object has four vertices:

\[
C_M,\qquad \{C_M\otimes^{\mathbf L}\mathbb Z/p^n\}_n,
\qquad C_M\otimes\mathbb Z_p,\qquad C_M\otimes\mathbb Q_p.
\tag{1}
\]

Derived reduction, derived inverse limit, completion, and inversion of $p$
are the edges.  Finite freeness and Mittag–Leffler bonding make the two
resulting comparison triangles commute.

If the Smith factors of $M$ have valuations $v_1,v_2$, level $n$ has paired
kernel and cokernel orders

\[
p^{\min(v_1,n)+\min(v_2,n)}.
\tag{2}
\]

In the completed complex the kernel is zero and the cokernel has order
$p^{v_1+v_2}=p^{v_p(\det M)}$.  The generic $\mathbb Q_p$ complex is acyclic.
These are different vertices and different observers, not contradictory
answers.

Completed homology is still not the parented carrier.  The triangular
presentations $(a,b,t)=(5,5,1)$ and $(5,5,2)$ have identical Smith modules
over $\mathbb Z_5$ but different marked extension classes modulo $5$.

This nerve is a concrete input port for later condensed or perfectoid
comparison.  It does not claim that $\mathbb Z_p$-completion is
solidification, nor does it perform a perfectoid base change.

> **Freeze evidence, not ontology.**

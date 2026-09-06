# Narrow-phase slicing: exact finite sectors and the first extension seam

Status: active bounded-theorem notebook.  This document isolates what is
formal in Conjecture 3.4 from what genuinely depends on geometric
re-presentation of singular support.

## 1. The finite semisimple slicing theorem

Let

\[
 \mathcal A=\prod_{i=1}^{q}\operatorname{Vect}_k,
 \qquad \mathcal D=D^b(\mathcal A),
\]

with simple atoms \(S_i\).  Choose nonzero central charges

\[
 Z(S_i)=m_i e^{\pi i\phi_i},
 \qquad m_i>0,\quad 0<\phi_i\leq1,
\]

and extend \(Z\) to \(K_0(\mathcal D)\).  Define

\[
 \boxed{
 \mathcal P(\phi)=
 \operatorname{add}\{S_i[n]\mid\phi_i+n=\phi\}.}
 \tag{1}
\]

Then \((Z,\mathcal P)\) is a locally finite Bridgeland stability condition
with the support property.

*Proof.*  Formula (1) immediately gives
\(\mathcal P(\phi+1)=\mathcal P(\phi)[1]\) and

\[
 Z(S_i[n])=(-1)^nZ(S_i)
 =m_i e^{\pi i(\phi_i+n)}.
\]

In a semisimple derived category,

\[
 \operatorname{Hom}(S_i[n],S_j[m])=0
\]

unless \(i=j\) and \(n=m\).  Hence morphisms vanish from a strictly larger
phase to a smaller phase.  Every object is a finite direct sum of shifted
atoms; sorting those atoms by decreasing \(\phi_i+n\) gives a finite
Harder--Narasimhan filtration by split triangles.  Only finitely many atom
phases occur in any bounded interval, so the slicing is locally finite.

Finally use the \(\ell^1\)-norm
\(\|\sum_i a_i[S_i]\|_1=\sum_i|a_i|\) on \(K_0\).  Constituents of one
semistable object have aligned central charges, and therefore

\[
 |Z(E)|=\sum_i m_i\,\operatorname{mult}_i(E)
 \geq \bigl(\min_i m_i\bigr)\|[E]\|_1.
\]

This proves the support property.  Thus all seven formal obligations in the
Work 1554 decomposition are theorems in this finite semisimple sector.  It
does not yet identify the source paper's narrow-support subcategories
\(\mathcal C_\phi\) with (1); that is a separate geometric realization
obligation.

### Complex interpretation

The atom is an object-per-dimension 0-cell, its central-charge ray is a
metric decoration, a morphism is a 1-cell, and each split HN triangle is a
2-cell ordering attachment.  A nested fold groups all atoms on one phase
ray without discarding multiplicity, while the relative fold records the
phase gaps between successive HN factors.  In this sector the full slicing
is therefore recoverable from the ranked incidence data plus the phase
decoration.

> **Freeze evidence, not ontology.**

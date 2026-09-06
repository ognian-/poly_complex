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

## 3. The \(A_2\) extension is formal-easy and geometric-hard

The first nonsplit test already separates the two jobs.  Let
\(\mathcal A=\operatorname{Rep}_k(1\to2)\), with simples \(S_1,S_2\) and
the indecomposable representation \(M=(k\xrightarrow{1}k)\).  There is a
nonsplit exact sequence

\[
 0\longrightarrow S_2\longrightarrow M\longrightarrow S_1
 \longrightarrow0.
 \tag{3}
\]

Choose

\[
 Z(S_1)=-1+i,\qquad Z(S_2)=1+i.
\]

Their phases are \(3/4\) and \(1/4\), while
\[
 Z(M)=2i,\qquad\phi(M)=1/2.
\]

The only nonzero proper subobject of \(M\) is \(S_2\), whose phase is smaller,
so \(M\) is stable.  The three stable indecomposables have ordered phases

\[
 \phi(S_1)>\phi(M)>\phi(S_2).
\]

Their only nonidentity degree-zero morphisms point upward in phase,
\(S_2\to M\to S_1\), and the extension class is
\(\operatorname{Ext}^1(S_1,S_2)=k\), equivalently a morphism
\(S_1\to S_2[1]\) which also points upward.  This directly proves the
slicing Hom-vanishing rule.  Every representation is a direct sum of the
three indecomposables, so ordering those stable summands gives HN
filtrations; heredity extends the construction to the bounded derived
category.  Moreover,

\[
 |Z(aS_1+bS_2+cM)|
 \geq \operatorname{Im}Z(aS_1+bS_2+cM)
 =a+b+2c,
\]

which is the \(\ell^1\) class norm.  Hence the support constant is one.
Thus nonsplit extensions do not obstruct any formal Bridgeland axiom.

They do expose the first genuinely geometric obligation.  The atomic
presentation (3) displays support phases \(1/4\) and \(3/4\), of amplitude
\(1/2\); it is not itself a narrow representative of the stable phase
\(1/2\) object.  Conjecture 3.4 predicts other metrized representatives of
\(M\) whose Lagrangian support recombines into arbitrarily small phase
windows about \(1/2\).  The extension class must therefore be carried by a
geometric surgery or sheet-recombination, rather than erased.

This is a precise positive-dimensional target:

\[
 \boxed{
 \text{realize the }A_2\text{ extension by narrow-support surgery and
 preserve its class as a relative-fold 2-cell}.}
 \tag{4}
\]

The central-charge triangle in (3) is simultaneously a factorization cell;
its two parenthesizations form the first associahedral coherence.  ETP can
transport the three object types and their extension operation, while an EML
encoding can evaluate local chart functions only after domain and branch
guards are attached.  These are earned adapters around (4), not substitutes
for the missing geometric construction.

> **Freeze evidence, not ontology.**

## 2. Source realization on a zero-dimensional affine base

The formal theorem has an exact source-facing realization.  Take the compact
integral affine manifold \(B=\{\ast\}\), so
\(X=T^*B/T^*_{\mathbb Z}B=\{\ast\}\), and choose a nonzero complex
zero-form

\[
 \Omega(\ast)=z=m e^{\pi i\phi_0}.
\]

The paper's elementary construction on this one-chart base consists of
bounded complexes of finite free \(Nov_+\)-modules with non-expanding
differentials.  After the stated scalar localization it gives perfect
complexes over the Novikov field \(Nov\).  Because \(Nov\) is a field, each
such complex is quasi-isomorphic to the direct sum of its cohomology with
zero differential.

For the atom \(S=Nov\), the reduced singular support is the one point.  Its
phase is \(\phi_0\), and the graded microlocal coefficient convention in the
paper sends \(S[n]\) to phase \(\phi_0+n\).  Therefore a zero-differential
model of \(S[n]^{\oplus d}\) has exactly zero phase amplitude for every
\(d>0\).

Conversely, the normalized phase set of a perfect complex is the set

\[
 \{\phi_0+n\mid H^n(E)\ne0\}.
\]

Changing the integral metrization changes neither its nonzero cohomology nor
these graded microlocal phases.  If models exist inside every
\(\varepsilon\)-window about one \(\phi\), this discrete set must be the
singleton \(\{\phi\}\).  Thus

\[
 \boxed{
 \mathcal C_\phi
 =
 \operatorname{add}\{Nov[n]\mid\phi_0+n=\phi\}.}
 \tag{2}
\]

Equation (2) is exactly the one-atom instance of (1).  It proves all seven
Conjecture 3.4 obligations in this zero-dimensional source sector, including
the geometric “arbitrarily narrow” condition rather than merely importing a
known slicing.

The theorem extends componentwise to a finite discrete affine base when
each point is assigned a nonzero zero-form; the one-point statement requires
no disconnected-base convention.  Nothing here settles positive-dimensional
support deformation, interacting sheets, or the regularity problem which
the paper explicitly leaves open.

> **Freeze evidence, not ontology.**

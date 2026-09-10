# Pointed spectral memory and the presentation-groupoid obstruction

Status: native theorem with a source-guarded cyclotomic boundary.
Date: 2026-09-10.

## 1. The lattice arrow is not an endomorphism

For \(R=\mathbb Q[t]_{(t)}\), let

\[
D_{13}=\operatorname{diag}(t,t^3),\qquad
D_{22}=\operatorname{diag}(t^2,t^2).
\]

A presentation of a lattice inclusion is acted on by

\[
D\longmapsto UDV,\qquad U,V\in\operatorname{GL}_2(R),
\]

where the two basis changes are independent. Its Fitting valuations, cokernel
module, and Smith multiset descend through this action. In contrast, an
endomorphism is normally identified only up to conjugation.

The distinction is witnessed inside one orbit. With

\[
U=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\]

the arrows represented by \(D_{13}\) and \(UD_{13}\) are isomorphic, but

\[
\begin{aligned}
\chi_{D_{13}}(\lambda)
 &=\lambda^2-(t+t^3)\lambda+t^4,\\
\chi_{UD_{13}}(\lambda)
 &=\lambda^2-t^4.
\end{aligned}                                                \tag{117.1}
\]

They cannot be conjugate because their characteristic polynomials differ.
Thus “regard the presentation matrix as an endomorphism” does not descend to
the presentation groupoid. It can be used only after retaining a chosen
identification of the two free modules.

## 2. The canonical nilpotent action separates, but traces collide

The quotient

\[
Q_{\mathbf a}=\bigoplus_iR/(t^{a_i})
\]

has an intrinsic multiplication-by-\(t\) map \(T_{\mathbf a}\). On its
underlying finite-dimensional \(\mathbb Q\)-space this has Jordan blocks of
sizes \(a_i\). For the hostile pair:

\[
\begin{array}{c|ccccc}
 &\operatorname{rank}T^0&\operatorname{rank}T&
 \operatorname{rank}T^2&\operatorname{rank}T^3&
 \operatorname{rank}T^4\\ \hline
(1,3)&4&2&1&0&0\\
(2,2)&4&2&0&0&0.
\end{array}                                                   \tag{117.2}
\]

In general

\[
\operatorname{rank}T^n=\sum_i\max(a_i-n,0),                  \tag{117.3}
\]

so successive differences recover the conjugate partition and hence the
Smith multiset.

Nevertheless

\[
\operatorname{tr}(T^n)=0\quad(n\geq1),\qquad
\chi_T(\lambda)=\lambda^{\sum_i a_i}.                        \tag{117.4}
\]

Both hostile controls therefore have the same power traces,
characteristic polynomial, and classical determinant series
\(\det(1-sT)^{-1}=1\). Pointing by an endomorphism is not enough when the
chosen observer retains only ordinary trace data.

## 3. The arrow-category repair

The correct coordinate-free finite carrier is the arrow

\[
i_{\mathbf a}:L_{\mathbf a}\longrightarrow P.
\]

An isomorphism is a commuting square with independent isomorphisms on source
and target. Cokernel is a functor from this arrow groupoid to finite-length
\(R\)-modules. The output \(Q_{\mathbf a}\), together with its intrinsic
\(t\)-action and filtration, recovers the unmarked Smith multiset.

This repairs the algebraic canonicity defect. It does not yet supply a
source-native functor from the arrow category to coefficiented `TR`.

## 4. Square-zero pointing is fully faithful on the coefficient module

For an \(R\)-module \(M\), define the split augmented algebra

\[
\operatorname{Sq}(M)=R\oplus M,\qquad
(r,m)(r',m')=(rr',rm'+r'm),\qquad M^2=0.                    \tag{117.5}
\]

An augmented \(R\)-algebra map between two such split extensions is uniquely
the identity on \(R\) plus an \(R\)-linear map on the augmentation ideals.
Consequently

\[
\operatorname{Hom}_{\mathrm{AugAlg}_R}
 (\operatorname{Sq}(M),\operatorname{Sq}(N))
\cong\operatorname{Hom}_R(M,N),                              \tag{117.6}
\]

and the two split extensions are isomorphic exactly when \(M\) and \(N\)
are. Square-zero pointing therefore retains the complete module, not merely
its length.

Because the extension is commutative,

\[
HH_0(\operatorname{Sq}(M)/R)=\operatorname{Sq}(M),
\]

and the kernel of the augmentation-induced map to \(HH_0(R/R)=R\) is
exactly \(M\). For \(M=Q_{13}\) and \(Q_{22}\), filtered relative \(HH_0\)
separates the pair through layer profiles \((2,1,1)\) and \((2,2,0)\).
This is an exact Hochschild statement, not a cyclotomic computation.

## 5. The first derived coefficient word is already stronger than length

Over the DVR,

\[
R/(t^a)\otimes_R^{\mathbb L}R/(t^b)
\]

has one copy of \(R/(t^{\min(a,b)})\) in homological degrees zero and one.
Hence \(Q_{\mathbf a}\otimes_R^{\mathbb L}Q_{\mathbf a}\) has, in each of
those degrees, elementary divisors

\[
\{\min(a_i,a_j):1\leq i,j\leq r\}.                           \tag{117.7}
\]

For the hostile pair these are

\[
\begin{aligned}
(1,3)&:\quad(1,1,1,3),\quad\text{total length }6,\\
(2,2)&:\quad(2,2,2,2),\quad\text{total length }8.
\end{aligned}                                                \tag{117.8}
\]

Thus a length-two derived coefficient word separates even after each
original module is compressed to total length four. This provides a concrete
target for a future square-zero `THH` or cyclic-word decomposition, but no
such decomposition is inferred here.

## 6. Campbell trace reconstruction and its boundary

The pinned Campbell--Lind--Malkiewich--Ponto--Zakharevich source constructs

\[
\widetilde K(A;M)\longrightarrow THH(A;M)
\]

for twisted endomorphisms \(f:P\to M\otimes_AP\) with \(P\) dualizable, and
lifts it to \(TR(A;M)\). This is a source fact. It makes coefficiented trace
a legal candidate, not a conservative observer.

Two immediate specializations expose a dichotomy:

1. Use the canonical \(t\)-action on the finite \(\mathbb Q\)-space
   \(Q_{\mathbf a}\). The input is invariant, but its ordinary trace,
   characteristic, and classical ghost shadow collide by (117.4).
2. Use \(D_{\mathbf a}:R^2\to R^2\) after identifying source and target.
   Its characteristic series separates \(D_{13}\) and \(D_{22}\), but
   (117.1) proves that this output does not descend to the lattice-arrow
   groupoid.

No source-native choice of coefficient bimodule \(M\) is presently proved to
repair both defects simultaneously. Coefficiented `TR` remains an open
higher observer; its ordinary endomorphism shadows do not solve the marked
Smith problem.

## Theorem 117.A -- pointedness must respect the native groupoid

For the hostile higher-rank lattice family:

1. The canonical nilpotent module and its ranks-of-powers profile recover the
   Smith multiset.
2. All ordinary power traces and characteristic data of that nilpotent
   action collide on equal total length.
3. A chosen presentation endomorphism can separate Smith types but fails to
   descend under independent left/right basis change.
4. The lattice-arrow cokernel and the split square-zero augmented algebra are
   intrinsic carriers; filtered relative `HH_0` recovers the coefficient
   module exactly.
5. The first derived coefficient word supplies a further exact separator.
6. Campbell's coefficiented `THH`/`TR` trace is correctly typed only after a
   dualizable twisted-endomorphism input is constructed; no canonical
   cyclotomic Smith-recovery theorem has yet been obtained.

The discovery is stricter than “use a pointed invariant”:

\[
\boxed{\text{the point must descend through the native presentation
groupoid before its observer can be called intrinsic.}}       \tag{117.9}
\]

> **Freeze evidence, not ontology.**

# Relative regularity and the reflection-fixed residual

Status: ordinary and translation-equivariant positive-scale regularity;
one reflection block remains. Date: 2026-09-06.

## Removing the obvious constant family

The unperturbed branes share four intersection points, so constant painted
maps would otherwise form conspicuous families.  A symmetry-compatible
direction removes that defect:

$$
r_i=\eta d_i\sin y,qquad(d_0,d_1,d_2,d_3)=(0,1,4,9),qquad
0<\eta<1/18.
\tag{1475.1}
$$

It is translation-covariant and invariant under
$(x,t,s)\mapsto(-x,-t,-s)$, and remains inside the Work 1473 perturbation
budget.  If a point lay on graphs $0,1,2$ simultaneously, the $x$ equations
for $i=1,2$ would force $\sin X=0$.  The two $y$ equations would then require

$$
\tan y=\eta/2=4\eta/5,
$$

which is impossible.  Compact Morse openness supplies a sufficiently small
nonzero $\eta$ for which the pairwise four-generator chamber persists.  This
removes one finite obstruction; it does not replace tree transversality.

## Relative Sard--Smale induction

On every positive-scale truncation, use compactly supported
domain-dependent Hamiltonians within the admissible fibre box.  Choose the
two unpainted $K_4$ and four painted $J_2$ edge data first, relative to their
fixed endpoints, then extend them over the $J_3$ interior and perturb away
from its collar.  A localized
Hamiltonian variation spans the target tangent space at an interior domain
point.  Unique continuation for a cokernel element gives universal
surjectivity, and Sard--Smale gives a residual set of coherent regular data.
Intersecting the countably many residual sets for asymptotics, classes, and
$\varepsilon\ge1/n$ yields ordinary regularity on all $\varepsilon>0$.

Translation causes no loss: choose data at $t=0$ and transport by the
cotangent lift of $x$-translation.  Every operator is unitarily conjugate to
the $t=0$ operator.

## The exact equivariant remainder

Reflection has fixed parameter loci

$$
s=0,qquad t\in\{0,\pi\},
\tag{1475.2}
$$

together with fixed strata of $J_3$.  At a reflection-fixed solution, split
domain and target Banach spaces into signed parts.  The missing assertion is

$$
\begin{aligned}
\operatorname{coker}(D_u^+\oplus P^+)&=0,\\
\operatorname{coker}
\bigl(D_u^-\oplus(\partial_{s,t,\rho}\mathcal F)^-\bigr)&=0.
\end{aligned}
\tag{1475.3}
$$

Away from the fixed locus, perturb one orbit representative and reflect it.
At the fixed locus, averaging an arbitrary regular perturbation is not a
proof: it may destroy surjectivity.  A fixed solution carrying a nonzero
vector in either cokernel of (1475.3) is a falsifying witness.

Thus ordinary coherent regularity and translation-equivariant regularity
are constructed at positive scale.  Full reflection-equivariant regularity
is reduced to a named isotypic Fredholm test.  Sard--Smale gives no uniform
right-inverse norm as $\varepsilon\to0$.

Evidence:
[`evidence/painted-relative-regularity-v1.json`](evidence/painted-relative-regularity-v1.json).

> **Freeze evidence, not ontology.**

# Integral derived-flag torsion theorem

Status: proved for rank-one perfect complexes and nonprimitive vertical
relations over (mathbb Z). Date: 2026-09-05.

## Nonunit stabilization

The rank-one Euler summand

\[
C_c=[\mathbb Z\xrightarrow{c}\mathbb Z]
\tag{1}
\]

is contractible exactly when (c) is a unit. For (c\ne0),

\[
H^0(C_c)=0,
\qquad H^1(C_c)=\mathbb Z/c.
\tag{2}
\]

Tensoring with (mathbb Q) therefore erases the torsion for every nonzero
(c), but integral derived behavior does not. If a prime (pmid c), then

\[
H^0(C_c\otimes^{\mathbf L}\mathbb F_p)\cong\mathbb F_p,
\qquad
H^1(C_c\otimes^{\mathbf L}\mathbb F_p)\cong\mathbb F_p.
\tag{3}
\]

The first group is
(\operatorname{Tor}_1^{\mathbb Z}(\mathbb Z/c,\mathbb F_p)); the second is
((\mathbb Z/c)\otimes\mathbb F_p). For (p\nmid c), both vanish.

## Nonprimitive boundary relation

For the integral block (A=0,B=c,D=0), the witness is (x\in\mathbb Z)
and its boundary value is

\[
p(x)=(0,cx).
\]

Thus the relation and visible multivalue are the same lattice
(M=\mathcal R(0)=c\mathbb Z\), while (H=0). Potential projection extends
to

\[
0\to c\mathbb Z\to\mathcal R\to\mathbb Z
\xrightarrow{c}(c\mathbb Z)^*\to\mathbb Z/c\to0.
\tag{4}
\]

The field-level four-term sequence fails precisely by the final torsion
cokernel. Its zeroth Fitting ideal is ((c)), and its order is the saturation
index of (c\mathbb Z\subset\mathbb Z).

## Consequence

Rank, rational relation, and field homology are insufficient integral
observers. The correct ring-level carrier is a perfect presentation together
with its homology modules and Fitting/determinant data. Flat base change
preserves its derived meaning; underived specialization can create the Tor
class in (3).

This theorem is rank one. Higher-rank Smith and general-ring projectivity are
subsequent questions, not consequences of the cyclic calculation.

> **Freeze evidence, not ontology.**

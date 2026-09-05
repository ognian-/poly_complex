# Pivot-free nested fold theorem

Status: proved for finite-dimensional Lagrangian relations over fields.
Date: 2026-09-05.

Let \(R\subset T^*U\) be a Lagrangian linear relation and decompose
\(U=U_B\oplus U_E\). Define coisotropic reduction by

\[
\operatorname{Red}_{U_B}(R)=
\{(u_B,j_B):\exists u_E,
 ((u_B,u_E),(j_B,0))\in R\}.
\tag{1}
\]

The eliminated current is set to zero because the port has become internal;
its potential remains an existential witness.

## Theorem

The reduced relation is Lagrangian in \(T^*U_B\). For a flag

\[
U_B\subset U_C\subset U_D,
\]

one has literal equality

\[
\boxed{
\operatorname{Red}_{B,D}
=\operatorname{Red}_{B,C}\operatorname{Red}_{C,D}.}
\tag{2}
\]

No scalar or block pivot is required.

## Proof

Equation (1) is the symplectic reduction of \(R\) by the coisotropic subspace
defined by \(j_E=0\). Isotropy descends immediately. In finite dimension, the
kernel of projection is paired with the excess intersection so that the
reduced dimension is \(\dim U_B\); equivalently, express \(R\) as its partial
quadratic form and eliminate stationary variables. Hence the shadow is
Lagrangian.

For (2), the direct condition is

\[
\exists u_{C\setminus B},u_{D\setminus C}:
 (u_D,j_D)\in R,quad
 j_{C\setminus B}=j_{D\setminus C}=0.
\]

The staged condition is the same formula with the existential quantifiers
parenthesized. Their equality is therefore strict at the relation shadow.
The witness sets retain different parent histories and are not identified.

## Zero-pivot witness

Consider the signed path

\[
b_0\xleftrightarrow{1}x
\xleftrightarrow{-1}y
\xleftrightarrow{2}b_1.
\]

The \(x\)-diagonal pivot is zero, while the full \((x,y)\) interior block has
determinant \(-1\). Eliminating \(x\) first as a scalar Schur step is
undefined. Relational reduction first produces a three-port non-graph
relation; reducing \(y\) then gives exactly the same two-port graph as direct
block elimination. The failed pivot is a chart/schedule boundary, not a
failure of semantic composition.

The dimension of the intermediate-witness fibre is retained as an excess
index. Equation (2) asserts equality of shadows only; determinant orientation
and trajectory-fibre composition are later campaign objects.

> **Freeze evidence, not ontology.**

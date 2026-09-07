# A finite `can - phi` fibre

Status: exact two-term complex; syntomic-shaped only. Date: 2026-09-07.

## 1. The endomorphism

Let `V_N=(Z/27)^N`, with coordinates indexed by `0,...,N-1`.  Define the
truncated exponent Frobenius

\[
 (Pv)_j=
 \begin{cases}
 v_{j/3},&3\mid j,\\
 0,&3\nmid j,
 \end{cases}                                             \tag{1854.1}
\]

when `j/3<N`; coefficients whose new exponent leaves the window are simply
not present.  For a scalar twist `lambda`, form

\[
 D_\lambda=\operatorname{can}-\lambda\varphi
          =\operatorname{id}-\lambda P                 \tag{1854.2}
\]

and its two-term fibre complex `[V_N -> V_N]`.

## 2. Exact reduction to the constant cell

Split `V_N=V_0 direct-sum V_+` into the constant coordinate and positive
exponents.  On `V_0`, `P=id`.  On `V_+`, `P` is nilpotent, so

\[
 (1-\lambda P)^{-1}
 =1+\lambda P+\cdots+(\lambda P)^s                    \tag{1854.3}
\]

for sufficiently large `s`.  Therefore

\[
 H^0(\operatorname{Fib}D_\lambda)
 \cong\operatorname{Ann}_{\mathbb Z/27}(1-\lambda),
\]

\[
 H^1(\operatorname{Fib}D_\lambda)
 \cong(\mathbb Z/27)/(1-\lambda).                       \tag{1854.4}
\]

Both groups have cardinality `gcd(27,1-lambda)`, independently of the
positive window size.  Exact enumeration at rank four gives:

| `lambda` | `|H0|=|H1|` |
|---:|---:|
| 0 | 1 |
| 1 | 27 |
| 3 | 1 |
| 4 | 3 |
| 10 | 9 |

The `lambda=1` fibre consists exactly of constant fixed vectors.  The
`lambda=4,10` panels retain increasingly thick torsion residuals that would
be invisible over the rational generic fibre.

## 3. Object-per-dimension reading

The positive exponent cells cancel in contractible pairs under (1854.3).
The constant cell survives at both kernel and cokernel ranks.  Thus one
two-term complex simultaneously carries:

- exponent rank through `P`;
- twist rank through `lambda`;
- cohomological rank through kernel versus cokernel; and
- valuation thickness through `gcd(27,1-lambda)`.

This is a native finite instance of a fibre operation on objects arranged by
relative dimension.

## 4. Guard

The paper's syntomic complex uses a Nygaard-filtered prismatic source,
canonical map, twisted Frobenius, derived completion, and sheaf-theoretic
coefficients.  None is present here.  The result proves an algebraic
`can-phi` pattern and its obstruction profile; it does not compute syntomic
cohomology.

> **Freeze evidence, not ontology.**

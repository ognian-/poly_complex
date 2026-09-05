# Singular all-minor Plücker theorem

Status: proved over fields. Date: 2026-09-05.

For

\[
L=\begin{pmatrix}D&B^T\\B&A\end{pmatrix}
\]

and equally large ordered boundary sets \(P,Q\), define the bordered minor

\[
\Omega_{P,Q}
=(-1)^{\epsilon(P,Q)}
\det\begin{pmatrix}A&B_Q\\B_P^T&D_{P,Q}\end{pmatrix},
\tag{1}
\]

where the sign places it in the standard potential/current Plücker order.
The complete vector has \(\binom{2n}{n}\) coordinates, including
\(\Omega_{\varnothing,\varnothing}=\det A\).

## Theorem

Let

\[
H=\ker A\cap\ker B^T.
\]

If \(H=0\), the vector \(\Omega(L)\) is nonzero and spans precisely the
Plücker line of the pivot-free boundary relation \(\mathcal R(L)\). Thus its
coordinates satisfy all Grassmann--Plücker and Lagrangian isotropy equations,
including on the divisor \(\det A=0\).

If \(H\ne0\), every coordinate of \(\Omega(L)\) vanishes. The relation itself
still exists and is Lagrangian; the raw determinant section has reached its
base locus.

## Proof

On the open chart \(\det A\ne0\), bordered determinant expansion gives

\[
\Omega_{P,Q}=\det(A)\,
(-1)^{\epsilon(P,Q)}
\det\bigl(D-B^TA^{-1}B\bigr)_{P,Q}.
\tag{2}
\]

The right side is \(\det A\) times the corresponding maximal minor of the
graph matrix. The same identity follows fraction-free by applying exterior
elimination to the witness space in (1), so it does not require density or an
infinite field. When the witness projection has zero kernel, i.e. \(H=0\),
its top exterior power is nonzero and gives the Plücker line of
\(\mathcal R(L)\).

If \(h\in H\setminus0\), then \((h,0)) kills both the interior rows and
columns of every bordered matrix. Each determinant in (1) is zero. This is
exactly the top-exterior failure caused by the silent witness fibre.

An interior basis change multiplies all coordinates by the same determinant
factor (twice under congruence). Hence the intrinsic datum is a projective
relation line together with its determinant/excess-line provenance, not a
preferred scalar vector.

## Three chart types

- If \(\det A\ne0\), response is the affine coordinate
  \(\Lambda=D-B^TA^{-1}B\).
- If \(\det A=0\) but \(H=0\), the homogeneous packet is nonzero and may
  represent a vertical or proper-domain relation. The signed cancelling star
  is the smallest example.
- If \(H\ne0\), the raw packet is zero while the relation remains nonzero.
  A boundaryless floating component is the smallest example.

The third case requires quotienting persistent gauge or retaining a saturated
determinant-line packet. Deleting it is not part of this theorem.

> **Freeze evidence, not ontology.**

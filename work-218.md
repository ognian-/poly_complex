# Work 218 — Homotopy-corrected mapping cones

Status: complete.

Date: 2026-08-28.

Second work of the Coherent Decorated Base-Change campaign.

## 1. Result

Let (F:C\to A) and (G:D\to B) be chain maps, and let
(R:C\to D), (S:A\to B) be vertical chain maps. Suppose a supplied
degree-(+1) map (Q:C_n\to B_{n+1}) witnesses

\[
GR-SF=d_BQ+Qd_C.
\tag{218.1}
\]

For the convention

\[
\operatorname{Cone}(F)_n=A_n\oplus C_{n-1},\qquad
d_{\operatorname{Cone}(F)}=
\begin{bmatrix}d_A&F\\0&-d_C\end{bmatrix},
\tag{218.2}
\]

the forced comparison is

\[
\boxed{
M_Q=
\begin{bmatrix}
S&-Q\\0&R
\end{bmatrix}:
\operatorname{Cone}(F)\longrightarrow\operatorname{Cone}(G).}
\tag{218.3}
\]

This is a generic constructor for bounded finite free integral chain
complexes. Existence of (M_Q) is distinct from (M_Q) being an
isomorphism, retract, or quasi-isomorphism.

## 2. Why the sign is forced

Writing the unknown upper-right block as (X), the upper-right entries of
the chain-map equation are

\[
d_BX+GR
\quad\text{and}\quad
SF-Xd_C.
\]

They agree precisely when

\[
GR-SF=-d_BX-Xd_C.
\]

Comparing with (218.1) forces (X=-Q). Thus the sign is not a convention
chosen after the fact. When (Q=0), (218.3) reduces exactly to the strict
block-diagonal comparison from Work 214.

## 3. Non-strict positive witness

Take all four complexes to be the contractible interval

\[
0\longrightarrow\mathbb Z\xrightarrow{1}\mathbb Z\longrightarrow0.
\]

Set (F=0), (G=R=S=1), and (Q_0=1). Then the square defect has ranks
`(1,1)`, while (dQ+Qd) is exactly that defect. The corrected cone residual
has ranks `(0,0)` and the comparison is degreewise unimodular; six two-sided
inverse checks pass.

Deleting (Q) leaves residual ranks `(1,1)`. Using (+Q) instead of
(-Q) also leaves residual ranks `(1,1)`. These are load-bearing
falsifiers, not cosmetic tests.

## 4. Exact non-nullhomotopy obstruction

If all complexes are (mathbb Z) concentrated in degree zero and the defect
is the identity, every possible (Q_0:\mathbb Z\to B_1) has zero target.
Thus the boundary image has rank zero while the defect has rank one. The
identity on (H_0) cannot be nullhomotopic through absent degree-one data.

This lane can be reopened by adding appropriate degree-one target data or by
changing the maps; the failure does not freeze an ontology.

## 5. Chain map is not equivalence

A strict square with (F=G=1), (R=S=2), and (Q=0) produces a valid cone
chain map. Its diagonal blocks are multiplication by two, so it is not a
degreewise integral isomorphism. Consequently,

\[
\boxed{
GR-SF=dQ+Qd
\not\Rightarrow
\operatorname{Cone}(F)\simeq\operatorname{Cone}(G)}
\tag{218.4}
\]

without separately supplied vertical equivalence data.

## 6. Scope

This work does not claim that every defect is nullhomotopic, infer (Q), or
transport factor, EML, branch, ETP, or indexed decorations. It establishes
the common chain-level hinge those independent probes may now test.

The report identifier is

```text
Coh_poly/work218-homotopy-corrected-cone/v1
```

with digest

```text
6621a962e7b128304b9058f60386adf2219494f945cd5f42c4ee5a4324f5621c
```

Work 219 must now ask whether the actual factor and EML defects admit
integral corrections, retaining exact obstructions if they do not.

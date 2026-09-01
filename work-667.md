# Work 667 — The \(X_A\) relative observer is an orbital transfer algebra

Status: complete. Date: 2026-09-01.

For any finite \(H\)-set \(X\), a matrix commutes with the permutation action
exactly when

\[
M_{hy,hx}=M_{y,x}.
\]

Therefore the indicator matrices of the diagonal \(H\)-orbits in
\(X\times X\)—the **orbitals**—form a basis:

\[
\boxed{
\dim\operatorname{End}_H(\mathbb C[X])
=|H\backslash(X\times X)|.}
\tag{67.1}

This extends the regular commutant theorem from free torsors to arbitrary
finite permutation representations.

For the \(X_A\) affine envelope \(Q\rtimes U\), diagonal translation cancels
from a pair, leaving

\[
(y+c)-(x+c)=y-x,
\]

while \(U\) acts on the difference. Thus

\[
\boxed{
\operatorname{End}_{Q\rtimes U}(\mathbb C[Q])
\cong \mathbb C[Q]^U.}
\tag{67.2}

The signed-square difference orbits discovered in Work 645 are exactly the
basis labels of this invariant convolution algebra.

## The no-go result becomes positive

The full affine action is transitive, so its point-invariant space has rank
one. In contrast, every bounded panel has a nontrivial orbital commutant:

\[
\boxed{
\text{absolute point observers: rank }1,
\qquad
\text{intrinsic affine transfers: rank }|Q/U|>1.}
\tag{67.3}

Across all 135 \(X_A\) panels, the point-invariant ranks sum to 135 while the
operator ranks sum to 845. The additive-order partition supplies a coarser
615-dimensional subalgebra, and signed-square orbitals refine it in 91
panels. All 7,825 orbital basis products close with integral structure
constants.

This is conservative with respect to the unresolved topology: any operator
commuting with the entire algebraic envelope also commutes with every realized
subaction contained in it. But the complete actual topological commutant may
be larger, and remains gated by the full self-equivalence action.

No preferred nonidentity orbital or dynamics is selected. What is canonical
is the algebra of all robust relative transfers.

The executable certificate is
[`apoly/XA_orbital_transfer_algebra.py`](apoly/XA_orbital_transfer_algebra.py),
with evidence in
[`evidence/XA-orbital-transfer-algebra-v1.json`](evidence/XA-orbital-transfer-algebra-v1.json).

> **Freeze evidence, not ontology.**

# Work 659 — Transfer survives the loss of a basepoint

Status: complete. Date: 2026-09-01.

Let \(X\) be a finite left \(G\)-torsor. There is generally no preferred
point identifying \(X\) with \(G\), but there is a canonical group

\[
\operatorname{Aut}_G(X)
\]

of equivariant automorphisms. It acts simply transitively on \(X\), and the
regular-commutant theorem has the basepoint-free form

\[
\boxed{
\operatorname{End}_G(R[X])
\cong R[\operatorname{Aut}_G(X)].}
\tag{59.1}
\]

Choosing \(x_0\in X\) identifies
\(\operatorname{Aut}_G(X)\cong G^{\mathrm{op}}\). Changing the basepoint by
\(h\) changes this coordinate identification by conjugation
\(a\mapsto hah^{-1}\). Hence the algebra is intrinsic while its labels by
elements of a nonabelian acting group are not.

For abelian \(G\), conjugation disappears and the given action canonically
identifies \(G\) with the commuting torsor automorphisms.

## Observer–operator separation

A transitive torsor has only constant invariant point functions:

\[
\operatorname{rank}R[X]^G=1.
\]

Nevertheless its equivariant operator commutant has rank \(|G|\). Therefore

\[
\boxed{
\text{no nonconstant absolute point observer}
\centernot\Rightarrow
\text{no intrinsic transfer algebra}.}
\tag{59.2}
\]

This is the first unexpected strengthening of the \(X_A\) line. Work 645's
transitivity obstruction concerns point-valued invariants; it does not
obstruct relational or operator-valued structure.

## Reconstruction

The bounded panel contains all 54 abelian invariant-factor types of order at
most 32 and the nonabelian controls \(S_3,D_8,Q_8\). Across 57 torsors and
1,039 points it verifies 614,983 coordinate-change point identities and
3,117 intrinsic-kernel reconstructions. Every basepoint produces the same
set of equivariant automorphisms. Coordinate labels are basepoint-independent
exactly in the abelian controls.

No preferred nonidentity automorphism or kernel is selected. The result is a
representation theorem for the whole commutant, not a source dynamics.

The executable certificate is
[`apoly/basepoint_free_torsor_transfer.py`](apoly/basepoint_free_torsor_transfer.py),
with evidence in
[`evidence/basepoint-free-torsor-transfer-v1.json`](evidence/basepoint-free-torsor-transfer-v1.json).

> **Freeze evidence, not ontology.**

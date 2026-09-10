# Finite weighted graph spectral datum

Status: exact finite theorem. Date: 2026-09-10.

Let `G=(V,E,ell)` be any finite loopless undirected graph with positive edge
lengths. Set

\[
H=\mathbb C^V\oplus\bigoplus_{e=\{u,v\}\in E}\mathbb C^2_e.
\]

The first summand consists of zero-Dirac vertex anchors. On the edge block,
`pi(f)` and `D` are the two-point matrices of Work 2743. The grading is `+1`
on anchors and `(1,-1)` on each edge pair.

The anchors make the representation of `C^V` faithful even when a vertex is
isolated. Blockwise calculation proves:

- `D` is self-adjoint;
- `Gamma D + D Gamma=0` and `[Gamma,pi(f)]=0`;
- every commutator is bounded; and
-
  \[
  \boxed{\|[D,\pi(f)]\|
  =\max_{\{u,v\}\in E}\frac{|f(u)-f(v)|}{\ell_{uv}}.}
  \tag{2744.1}
  \]

With the maximum over an empty edge set defined as zero, this is a faithful
finite even spectral triple for every such graph. Its compact resolvent is a
finite-dimensional fact, not a reconstruction result.

An exhaustive audit covers every connected labelled simple graph on two
through five vertices—`1,4,38,728` graphs—and three rational weight schemes.
All 2,313 graph-weight panels satisfy the representation, grading, symmetry,
and edge-commutator formulas exactly.

The edge-pair operator has spectrum consisting of zero anchor modes and the
pairs `+-1/ell_e`. It consequently remembers the multiset of edge lengths but
not by itself which endpoints each block represents. Incidence survives in
the algebra action, illustrating immediately why the pair `(pi,D)`, not the
spectrum of `D`, is the semantic object.

Executable evidence is produced by
[`apoly/theory112_finite_spectral.py`](apoly/theory112_finite_spectral.py).

> **Freeze evidence, not ontology.**

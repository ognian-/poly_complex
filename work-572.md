# Work 572 — Jet reconstruction and arbitrary delayed separation

Status: complete. Date: 2026-08-31.

The delayed collision belongs to an exact family.  For a finite
\(q\)-primary block module

\[
V_\lambda=\bigoplus_i\mathbb F_p[q]/(q^{\lambda_i}),
\]

define

\[
j_\lambda(k)=\dim_{\mathbb F_p}V_\lambda/q^kV_\lambda.
\]

Then

\[
j_\lambda(k)-j_\lambda(k-1)
=\#\{i:\lambda_i\geq k\}.
\]

Hence the multiplicity of blocks of length exactly \(k\) is

\[
2j_\lambda(k)-j_\lambda(k-1)-j_\lambda(k+1).
\]

This proves a restricted completeness theorem:

\[
\boxed{
\text{the full prime-labelled jet profile classifies finite direct sums of }
R/(p,q^m).}
\]

If block lengths are bounded by \(L\), the profile through \(q^L\) is enough.
All 271 integer partitions of totals at most twelve are reconstructed exactly.
This statement is not extended to arbitrary Laurent modules.

There is no uniform finite depth when block lengths are unbounded.  For every
\(d\geq1\), put

\[
\lambda_d=(d+2,d),\qquad\mu_d=(d+1,d+1).
\]

Their profiles agree through \(q^d\) and first differ at \(q^{d+1}\).  Placing
\(\lambda_d\) at one prime, \(\mu_d\) at another, and then swapping them gives
nonisomorphic Laurent modules with:

- the same underlying abelian group;
- equal labelled jets through order \(d-1\);
- reciprocal separation at order \(d\);
- and identical prime-aggregated derived dimensions and transition ranks at
  every order.

Twenty-four samples, covering depths one through eight and three distinct
prime pairs, satisfy the formulas exactly.  The Work 571 discovery is the
\(d=2\), \((2,3)\) instance.

Within this block category, derived dimensions are determined by \(H_0\) and
therefore add interpretation but not classification power.  The directional
transition ranks are likewise determined once the partition is known.  That
limitation is retained rather than hidden: richer complexes may still make
the maps decisive.

> **Freeze evidence, not ontology.**

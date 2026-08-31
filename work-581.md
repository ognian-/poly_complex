# Work 581 — Exact bifiltered derived kernel

Status: complete. Date: 2026-08-31.

Let

\[
A_{p;b,k}=(\mathbb Z/p^b)[q]/q^k,
\qquad
C_{p,a,m}=R/(p^a,q^m).
\]

After literal base change, the complete Koszul complex on
\((p^a,q^m)\) has exact primary invariant factors

\[
\boxed{
(H_0,H_1,H_2)
\cong
\left((\mathbb Z/p^r)^s,
(\mathbb Z/p^r)^{2s},
(\mathbb Z/p^r)^s\right),}
\]

where

\[
r=\min(a,b),\qquad s=\min(m,k).
\]

This follows by writing the Koszul complex as the tensor product of the
one-variable (p^a) and (q^m) complexes.  The (q)-complex has free
integral homology, so the Künneth decomposition has no hidden Tor extension.

The two adjacent truncations are directional.  Along (b\to b-1), the
(p)-annihilator component has image exponent

\[
\min(a-1,b-1),
\]

whereas the cokernel component has exponent (min(a,b-1)).  Along
(k\to k-1), the corresponding image multiplicities are

\[
\min(m,k-1),\qquad\min(m-1,k-1).
\]

Thus both axes exhibit the same fundamental asymmetry: bottom quotient
classes project surjectively, while saturated top-Tor classes can lose a
layer.

The archive contains 450 exact formula records over (p=2,3), coefficient
depths through three, and (q)-depths through five.  Thirty-two small complexes
are also enumerated directly as finite groups, including their induced
homology-map image orders, to verify the closed formulas without symbolic
algebra.

Ordinary (H_0), full derived homology, and the two-dimensional pro-system
remain different typed observers.  Nothing here claims that their scalar
invariant tables classify nonsplit or arbitrary Laurent modules.

> **Freeze evidence, not ontology.**

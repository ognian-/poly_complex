# Work 448 — The compact generator now reaches the diagonal

Status: complete. Date: 2026-08-30.

Let `K` be the rank-four Koszul stabilization of the residue field and

```text
B=End_A(K).
```

This work constructs `B` as a dg algebra, the dual factorization `K^vee`, and
the rank-sixteen external tensor factorization

```text
K^vee boxtimes K,

d^2=-W_left+W_right.
```

The exact reconstruction checks `d_B^2=0` on all 16 homogeneous matrix
units, 256 dg-Leibniz equations, 16 action-differential equations, 4,096
associativity equations, and 1,024 balanced evaluation equations.

The inverse Morita functor is represented without materializing an infinite
graph:

```text
G(M)=M tensor_B T(s bar B) tensor_B K.
```

At the generator, the unit is the identity `B -> End(K)` and the counit is
evaluation.  Positive normalized bar lengths map to zero under augmentation;
their adjacent action terms cancel.  The usual extra-degeneracy bar homotopy
makes the generator triangles literal.

Dyckerhoff's compact-generator and integral-transform theorems then promote
the generator triangle to all objects.  Proposition 6.3 identifies the
resulting derived kernel

```text
K^vee tensor_B^L K
```

with the stabilized diagonal.  Its explicit Koszul description is exactly
the Work422/433 contraction-plus-divided-wedge factorization.  The categorical
source gate is therefore crossed at the derived-kernel level.

The infinite bar coend remains virtual.  No finite matrix morphism from its
totalization to the rank-four diagonal is claimed, and cyclic `B`/Connes
compatibility is reserved for Work449.

The minimal-model reading adds one important explanation: the ordinary
cohomology algebra of `B` is exterior on `theta_x,theta_y`, while the cubic
and quartic terms of `W` survive as `m_3(theta_x^3)` and `m_4(theta_y^4)`.
The missing categorical information was higher composition, not more unary
classes.

Primary source: [Dyckerhoff, *Compact generators in categories of matrix
factorizations*](https://arxiv.org/abs/0904.4713), especially Theorems 5.2,
5.9, 6.1 and Propositions 6.2–6.3.

```text
report  Coh_poly/work448-e6-morita-bar-kernel/v1
digest  f842b35170fed47681e2978440ae0f5878674cc9469c14319f36d689592cac2e
```

> **Freeze evidence, not ontology.**

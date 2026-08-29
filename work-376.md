# Work 376 — Thom–Sebastiani Join Adapter

Status: complete. Date: 2026-08-29.

Thom–Sebastiani is now a map rather than a multiplicative rank coincidence on
the bounded diagonal sector.  The join of the two finite cyclic Milnor fibers
of `z^a` and `w^b` is the complete bipartite graph `K_(a,b)`.  Products of the
Work-371 Fourier characters give literal cycles in that graph:

```text
Jac(z^a) tensor Jac(w^b)
  --> H_1(K_(a,b)),
dim = (a-1)(b-1).
```

Character orthogonality supplies the inverse, proves linear independence, and
identifies the product residue pairing with the scaled edge-dot pairing.
Fourteen distinct joins cover the eight Fermat fixtures and the eight
one-square stabilizations (with two overlaps).  Thus all eight arrows missing
in Work 375 now exist literally *to the join model*, with the suspension degree
and monodromy sign retained.  Fourteen factorization panels and five oriented
triple joins verify tensor factorization and associativity.

The analytic Milnor fiber has not been silently identified with this graph.
That final equivalence is the classical Sebastiani–Thom theorem and remains a
named external arrow.  Both cyclic phase choices also remain part of the
object.

```text
report  Coh_poly/work376-thom-sebastiani-join-adapter/v1
digest  a6bdcae15577dadb063fe54f9e3189e7f49dc41dc7c1c65a0cea064fdf5ee155
source  fe6592d280a7d27215b8ae59256109f8b98df846153a4246fbdee1ff775f38ff
```

> **Freeze evidence, not ontology.**

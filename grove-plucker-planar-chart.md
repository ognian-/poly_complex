# Planar and cluster boundary of grove--Plücker exchange

Status: scoped literature adapter and exact local controls. Date: 2026-09-05.

The native theorem of Work 1237 applies to every finite symmetric network and
uses oriented response-minor numerators.  It does not need planarity or
positivity.

For circular planar networks there is a stronger, established adapter.  Lam's
electroid construction embeds the compactified electrical-network space as a
linear slice of a totally nonnegative Grassmannian and relates grove
measurements to Postnikov boundary measurements:

- Thomas Lam, [*Electroid varieties and a compactification of the space of
  electrical networks*](https://arxiv.org/abs/1402.6261).
- Sunita Chepuri, Terrence George, and David Speyer,
  [*Electrical networks and Lagrangian Grassmannians*](https://arxiv.org/abs/2106.15418).
- Boris Bychkov, Vassily Gorbounov, Anton Kazakov, and Dmitry Talalaev,
  [*Electrical Networks, Lagrangian Grassmannians and Symplectic
  Groups*](https://arxiv.org/abs/2109.13952).

That adapter uses an expanded electrical boundary-measurement matrix, a
specific cyclic order, and a sign convention.  It is not the assertion that
every raw minor of the response matrix is nonnegative.

The exact controls in Work 1238 separate four claims:

1. a wheel with four cyclic ports realizes all fourteen noncrossing boundary
   partitions and cannot realize the unique crossing partition;
2. its raw oriented response minors retain both signs;
3. ordinary positive `Gr(2,5)` coordinates obey five subtraction-free
   Ptolemy exchanges whose cluster graph is the pentagonal `A2` associahedron;
4. identifying those coordinates with grove measurements requires the
   electrical Grassmannian adapter above.

Thus noncrossing incidence, Plücker exchange, total positivity, and cluster
mutation are adjacent but separately typed structures.

> **Freeze evidence, not ontology.**

# Coloured norm and trace fibres admit a chain-level realization

Status: exact finite local-system theorem. Date: 2026-09-07.

Use one oriented loop to retain the scalar deck history.  A singleton norm
fibre gives a rank-one local system with identity monodromy.  A triple trace
fibre gives a rank-three local system with cyclic permutation matrix `P`.
Its cellular chain complex is

\[
 A^3\xrightarrow{P-I}A^3.                              \tag{1884.1}
\]

For `A=Z/m`, `m=3,9,27`, the kernel and cokernel of `P-I` both have size
`m`; its image has size `m^2`.  Each cyclic fibre therefore retains one
invariant class and one circulation class.

Aggregating over all coefficient orbits gives

| modulus | norm chain rank | trace chain rank | rational boundary rank | `beta_0=beta_1` |
|---:|---:|---:|---:|---:|
| 3 | 5 | 5 | 0 | 5 |
| 9 | 29 | 41 | 12 | 29 |
| 27 | 245 | 365 | 120 | 245 |

The equal rational Betti counts do not identify the two colours.  Trace has
120 additional chain generators and a rank-120 boundary at modulus 27,
recording the 60 cyclic fibres.  Norm has no such internal permutation
direction.

This realizes the coloured coefficient fibration as a genuine chain-level
object and gives Work2 topology an operational role.  It is a cellular local
system over the displayed loop, not `THH`, a cyclotomic spectrum, or a claim
that the action groupoid has this loop as its classifying space.

Evidence: [local-system certificate](evidence/coloured-transfer-local-system-v1.json).

> **Freeze evidence, not ontology.**

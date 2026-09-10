# Theory 113 derived-spectral source contract

Status: prospectively frozen. Date: 2026-09-10.

Differential graded categories are source-bounded by Keller,
[arXiv:math/0601185v5](https://arxiv.org/abs/math/0601185v5), PDF SHA-256
`7dc6dc4825fd66ffd2df98df1e14fd26944db0b37732327151beab5f1f10aa3d`,
and dg quotients by Drinfeld,
[arXiv:math/0210114v7](https://arxiv.org/abs/math/0210114v7), PDF SHA-256
`bfdc682a53a037eaca0f2a01e8d6785570c3c301191ab896960f3da297c38bbc`.
They license dg enhancements and quotients, not a new Connes reconstruction
theorem.

For cotangent amplitude we use the
[Stacks Project, Tag 0FV0](https://stacks.math.columbia.edu/tag/0FV0): an
lci presentation has a perfect naive cotangent complex of Tor-amplitude
`[-1,0]`.  Non-lci claims below are proved from minimal generator/codimension
and residue-resolution calculations.

The project-native **derived spectral receiver** is a typed packet

```text
(Perf_dg(R), a chosen residue resolution, d+d*, singular-value data,
 cotangent/Tor invariants, ordinary C*-reduction).
```

Only the first, second, and cotangent/Tor fields are invariant under the
stated equivalences.  The adjoint and singular values depend on a chosen
finite basis/inner product.  Nilpotent multiplication is not a self-adjoint
`C*` representation.  Therefore the packet is not called a spectral triple
and cannot invoke Connes reconstruction.

> **Freeze evidence, not ontology.**

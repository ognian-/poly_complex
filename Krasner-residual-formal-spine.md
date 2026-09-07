# Formal spine of Krasner residual geometry

Work 1820 machine-checks the stable algebraic core of the campaign in
[KrasnerResidualGeometry.lean](env-lean/EnvLean/KrasnerResidualGeometry.lean).
The 24 theorems are divided into eight small interfaces.

1. `pushBinary` is the exact relational image of a source binary operation.
   Relational descent composes through nested quotient maps in both
   directions; the proof retains source witnesses.
2. Sign hyperaddition is commutative and associative as a set-valued
   operation.  A deliberately chosen single-valued representative selector
   is not associative.
3. Associativity upstairs supplies one common source with both parenthesized
   intermediate histories.  It proves a comparison span without identifying
   those histories.
4. Finite controls certify a quotient hyperroot without an `F_7` source root,
   the exact three-term Pluecker circuit, and a negative-discriminant example.
5. Two rational collision residues have the same trace and determinant while
   their idempotent rank-one projectors differ.
6. The BGP affine parameter shift preserves the combined moment parameter,
   is reversible, and cannot be absorbed by one fixed parameter in a
   nontrivial additive group.
7. `ZMod` examples expose a finite precision boundary: 9 and 36 agree modulo
   27 but separate modulo 81.
8. The authority types make heuristic candidates non-promotable and distinguish
   an unresolved incidence shell from a common-source comparison cell.

The file deliberately does not formalize the imported Berkovich/perfectoid
theorems, analytic functional calculus and Loewner order, Bing shrinking,
inverse-limit realization, or search completeness.  Those claims retain their
source, computational, or open status.

The audit compiles under Lean 4.33 with warnings as errors, pins the independent
gate and reflective review, and performs no historical Work replay.

Evidence: [formal certificate](evidence/Krasner-residual-formal-spine-v1.json).

> **Freeze evidence, not ontology.**

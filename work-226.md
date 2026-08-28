# Work 226 — Coherence-aware extraction

Status: complete.

Date: 2026-08-28.

Tenth work of the Coherent Decorated Base-Change campaign.

## 1. One scalar function, four representation strata

On the guarded real domain, the family

\[
E(e^x,e^x)=e^{e^x}-\log(e^x)=e^{e^x}-x
\]

has the exact first tangent

\[
e^x e^{e^x}-1.
\]

Four bounded realizations share this scalar certificate:

1. a direct macro for the branch-after-EML corrected cone map;
2. the two child cells with their explicit pasting constructor;
3. both routes together with the secondary comparison (H);
4. a seven-node scalar term/e-graph baseline.

They compute the same guarded scalar output, but they do not expose the same
interfaces.

## 2. Typing changes admissibility before cost

The scalar query admits all four candidates. Requiring the corrected cone map,
occurrence data, and branch local system rejects the scalar term. Requiring
child provenance rejects the direct macro. Requiring secondary coherence
admits only the full bundle.

The available candidates do not yet combine the indexed lazy interface from
Work 225 with this branch/coherence bundle. That query is reported as
infeasible instead of being silently weakened.

Thus proof and decoration obligations are not merely numeric penalties:

\[
\boxed{\text{semantic interface typing precedes target-specific costing}.}
\]

## 3. No representation wins intrinsically

Two declared cost algebras deliberately value different resources. For the
corrected-branch query, compact deployment chooses the direct macro, whereas
incremental reuse and diagnostics choose the pasted children. The scalar
query chooses the term baseline under both. The provenance query chooses the
paste, and secondary coherence forces the bundle.

The costs are declared policies, not consequences of semantics. No globally
preferred representation is frozen.

## 4. What the bounded e-graph does and does not show

Two guarded rules place the EML macro and (e^{e^x}-x) in one class. This is a
useful scalar congruence baseline. It retains none of (Q), the child proof-cell
digests, (H), branch sheets, occurrence kernels, or indexed overlap data.

This is a difference in represented questions, not evidence that one data
structure universally dominates the other.

The real-domain guard is load-bearing: at (x=2\pi i), principal
(\log(e^x))=0\ne x).

## 5. Consequence

Coherence can change extraction in two independent ways: it filters invalid
candidates, and—among valid candidates—its retained structure changes the
target-dependent cost. This is the first campaign result connecting corrected
base change to the compiler/extraction line without pretending that scalar
equality already carries proof or topological structure.

The report identifier is

```text
Coh_poly/work226-coherence-aware-extraction/v1
```

with digest

```text
3acaee25e46cf1a999ae8e4e4705e3f4d5dbbfbabad3b8204ae6c28258ff0e83
```

Work 227 runs the preregistered evidence tournament across all campaign lanes
before selecting the theorem scope.

## Tree-to-DAG fold

**Claim 167.128.** The nonzero typed/decorated tree
\[
\operatorname{add}\bigl(P\mu(a,b),P\mu(a,b)\bigr)
\]
has seven occurrences but only four structurally distinct DAG nodes and evaluates to \(-2c\). Hash-consing keys include operation, output sort, degree, edge decoration, and child keys. Exact typed evaluation agrees before and after folding, and hostile type/decorative variants do not collide.

The fold is semantics preserving because the operation is pure and typed. It is not permission to identify the two incoming uses of the shared node.

Machine panel: [theory167-tree-context-panel.json](theory167-tree-context-panel.json).

> **Freeze evidence, not ontology.**

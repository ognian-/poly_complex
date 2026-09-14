# Leakage-adaptive refinement

Claim 143.18. Split the cell with maximal normalized leakage by its target-cell adjacency
signature, recompute, and stop when the gain is negligible or a fixed chart
budget is reached.  This is a rule-schema operation on the fold itself.  It
adds resolution only where the operator detects lost coupling and retains
the unsplit partition as an alternative chart.

> **Freeze evidence, not ontology.**

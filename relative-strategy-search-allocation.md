# Outcome-blind strategy allocation

Status: frozen allocation at Work 2388. Date: 2026-09-09.

At budget three, the full policy samples one inclusion-maximal route in each
available facet dimension.  The pure policy restricts to the maximum
tetrahedron, score-only takes the three largest coarse scores, and twenty
seeded uniform trials provide a visibility control.

The full policy selects `H04,H05,H00`; pure and score-only both exclude `H04`.
No semantic outcome is available to this allocator.

Evidence: [certificate](evidence/Relative-strategy-search-allocation-v1.json).

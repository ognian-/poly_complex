# The `C4` strong-Morse value is five loops

Status: exact source/computation resolution at Work 2347. Date: 2026-09-09.

The v1 source is internally inconsistent: its Section 8 proposition and
explicit twelve-edge proof give `SM(C4) ~= wedge_5 S1`, while Table 1 lists
three circles.  Our original engine gives eight vertices, twelve edges, one
component, and therefore `beta_1=12-8+1=5`; its twelve edges agree one for one
with the proposition's list.  Since `SM(C4)` is pure, purity cannot explain
the difference.

The mathematical finite value is resolved as five loops.  The table conflict
remains attached as editorial provenance without speculating about authorial
intent.

Evidence: [certificate](evidence/C4-source-conflict-resolution-v1.json).

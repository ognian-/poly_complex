# Independent `C4` census

Status: exact independent computation at Work 2348. Date: 2026-09-09.

A graph-only implementation examines all 24 vertex orders.  Eight give the
empty matching and sixteen give two-pair matchings, with twelve distinct
nonempty outputs and no one-pair output.  Their downward closure is the
connected graph with `f=(8,12)`, hence `beta=(1,5)`.

This implementation does not call the general face-closure/dominator engine.
The two enumerators agree exactly, independently selecting the proposition's
five-loop value while retaining Table 1 as an editorial residual.

Evidence: [certificate](evidence/C4-independent-hand-census-v1.json).

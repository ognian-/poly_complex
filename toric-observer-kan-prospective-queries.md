# Prospective Toric Observer--Kan query suite

Status: frozen before heuristic search at Work 2143.

The suite asks twenty proof-or-refutation questions.  It names public
interfaces and admissible evidence, but contains no adjudications, expected
truth values, promotion labels, or search scores.  Search may make routes
visible; Work 2145 must reconstruct every selected route without using its
score.

| ID | proof-or-refutation request | compulsory hostile control |
|---|---|---|
| TOK01 | characterize reconstruction of a source from observer fibres and transport | a non-split observer |
| TOK02 | determine when composite isotropy reaches the whole outer kernel | a nonliftable outer symmetry |
| TOK03 | compare relative Kan zero criteria in sets and groupoids | one-point coarse fibre with isotropy |
| TOK04 | test Beck--Chevalley for toric face-localization squares | a commuting nonpullback square |
| TOK05 | test whether affine fan gluing is recovered by a pointwise extension | rings without overlap cocycles |
| TOK06 | classify lift fibres of face-poset maps to toric morphisms | a monotone map violating a lattice relation |
| TOK07 | determine what orbit/stabilizer data adds to relative dimension | same orbit counts with different index |
| TOK08 | compare lattice quotient residuals with stack inertia | a coarse scheme with no literal inertia |
| TOK09 | determine a conservative Cox reconstruction packet | the same ungraded polynomial ring in two geometries |
| TOK10 | classify the exceptional residual of a subdivision fold | support equality without variety equality |
| TOK11 | test when Markov/Graver paths lift to realization paths | connected algebraic fibre with disconnected realization subset |
| TOK12 | connect SR/Chow relations to existing ETP coherence | overlapping or nonsquarefree nonfaces |
| TOK13 | test which associahedral/GKZ coordinates control a Kähler metric | one fan with two weight systems |
| TOK14 | test complex orbit-factorization descent | nontrivial codiagonal-kernel action on a branch decoration |
| TOK15 | test p-adic inverse-coordinate descent and folds | an additive fold leaving principal units |
| TOK16 | distinguish Work2 holonomy, free extension, and native filling | zero observed holonomy without a registered cell |
| TOK17 | compute left/right Kan extension across one BGP outside arrow | reverse the outside-arrow orientation |
| TOK18 | determine conditions for ambient BGP promotion | a vertex that ceases to be a sink/source |
| TOK19 | test intrinsic covariance of logarithmic EML higher jets | a deck shift and a torus inversion |
| TOK20 | search for a new cross-lineage theorem joining toric, Kan, fold, and factorization coordinates | shared vocabulary without a same-carrier map |

Every query requires a named carrier, morphisms, variance, unit/counit or
observer map, and a counterexample when its strongest form fails.  Finite
checks may certify finite clauses only.  Homology and grammar scores are
sieves, never proofs.

The search-visible public capabilities are names and typed ports from Works
2119--2142.  Their private checks and dispositions are not included in the
query artifact consumed by Work 2144.

> **Freeze evidence, not ontology.**  Failed broad forms may expose guarded
> theorems or new residual coordinates and must remain in the route graph.


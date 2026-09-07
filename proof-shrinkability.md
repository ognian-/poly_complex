# Proof shrinkability means reversible abbreviation

Status: exact combinatorial notion; explicitly not Bing shrinkability. Date:
2026-09-07.

A derivation path is **proof-shrinkable** when it can be replaced by a macro
edge while retaining

\[
 (\text{typed boundary},\text{guard union},\text{residuals},
   \text{ordered expansion receipt}).                      \tag{PSP.1}
\]

Expansion must reconstruct the original path.  This reduces extracted path
length from two to one but loses no proof object.  Among the 609 generated
macro signatures, 601 have one witness and eight have two.  Exactly 542
single-witness macros have no heuristic/review-only rule in their expansion
and are eligible for certified reversible abbreviation.  The other 67 remain
review-bearing.

The eight double-witness signatures are kept witness-indexed.  A common
interface does not authorize merging their two paths.  Only an independently
proved filler, such as the disjoint-support shrinking square, allows a shared
semantic macro; even then the two expansions and the higher cell remain.

This predicate is analogous in spirit to controlled shrinking—boundary and
lost information stay visible—but it is not Bing shrinkability:

\[
 \boxed{\text{proof abbreviation}\ne
        \text{ambient self-homeomorphism}.}                 \tag{PSP.2}
\]

It implies no near-homeomorphism and requires no fibre to be cell-like.  The
terminology names a compression discipline inside the rule complex, not a
topological theorem transport.

The practical gain is proof compression without impoverishing the global
relation complex.  Extraction may use the short macro, while discovery may
expand it, inspect alternate paths, or reuse its residual.  Eleven executable
checks enforce boundary fixation, expansion, authority, and path retention.

> **Freeze evidence, not ontology.**

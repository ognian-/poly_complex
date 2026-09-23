# Theory 252 — independent skeptical review

A fresh reviewer checked the finite W(3,3), metric-descent, FilteredSPC,
benchmark, and publication claims before closure. The review found one
substantive correction: the frozen-derivative Hensel return is **not**
globally causal across constant-root branches. For \(F(x)=x^2-(1+t)\),
using derivative \(2\), the constant terms of \(T(0)\) and \(T(1)\) differ,
even though their inputs share no positive prefix. The Lean interface was
therefore restricted to `BranchJet` and `BranchCausal` on the chosen
constant-root branch; its finite fixed-point and uniqueness statements
remain conditional on that branch-causality hypothesis. The explicit
polynomial divided-difference gain is checked exactly in Python, not yet
formalized in Lean.

The reviewer independently found no further mathematical overclaim in
the W(3,3) normalizer comparison: enumeration establishes the full order-32
normalizer, while the Sage-free checker validates the supplied action,
chain squares and group laws. The metric theorem is valid only with fixed
vertex identifications and chart edges retained at their original lengths.
Its triple overlap is empty, so the cocycle is literal but vacuous. The
32-supergraph enumeration concerns unit-edge simple graphs on the witness's
fixed five vertices. These qualifications have been incorporated into the
mathematical notes.

All 15 standing benchmark hard gates remain open. The review is an
advisory check, not an independent source of authority; exact certificates,
the restricted Lean theorem, and the receiver-local arguments carry the
claims. Publication manifests were regenerated after this review changed
the notes.

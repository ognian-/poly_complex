# Recursive meta-grammar motif search

Status: heuristic search over rules. Date: 2026-09-07.

## 1. Rules become searchable objects

The meta-grammar reads the prospective productions as typed cells.  Two
adjacent rules

\[
 A\to B,\qquad(B,C)\to D
\]

generate a compressed macro candidate `(A,C)->D`.  Tautological macros whose
conclusion is already a premise are rejected.  The current grammar yields
28 nontrivial two-rule macros.  They shorten a view of a proof; the original
two edges remain in the packed forest.

Five SCCs also generate boundary requests: each request names the internal
cycle and every external premise required to enter it.  No request proposes
a filler from cycle rank alone.

## 2. Three connectivity proposals

The weak-component analysis makes three high-value bridges visible:

1. `two_colour_transfer_packet + trace_monodromy`
   `-> coloured_stacky_transfer`;
2. `finite_trace_coherence + comparison_choice_torsor`
   `-> coherent_trace_choice_packet`; and
3. `finite_window + open_completion_diamond`
   `-> windowed_completion_request`.

The first asks whether additive and multiplicative colours coexist over the
same monodromy fibre.  The second asks whether strict finite trace laws can
be separated from a noncanonical comparison torsor.  The third corrects a
real omission in the first grammar: a finite-to-completed request must name
the chosen window.

These proposals improve connectivity only if their mathematics survives
native review.  They are not inserted into the promoted grammar here.

## 3. Self-catalysis with a hard boundary

The search is self-catalytic in a limited, useful sense: richer proof
incidence reveals macros, missing premises, and candidate bridge types that
become new questions for the next run.  It is not self-certifying.  Rule
composition preserves authority at best and never upgrades a heuristic
premise.

> **Freeze evidence, not ontology.**

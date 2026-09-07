# Meta-productions generated from rule incidence

Status: candidate generation only. Date: 2026-09-07.

For every incidence (P\to_iQ), substitute (P)'s ordered input interface
for slot (i) of (Q).  The resulting macro candidate has

\[
 \operatorname{in}(Q\circ_iP)=
 (\operatorname{in}_{<i}Q,\operatorname{in}P,
   \operatorname{in}_{>i}Q),\qquad
 \operatorname{out}(Q\circ_iP)=\operatorname{out}Q,         \tag{GMP.1}
\]

with the union of both guard sets and the ordered residual receipts.  This
turns the computed incidence geometry into a rule-generating operation.

All 617 incidences produce 609 distinct guarded macro signatures.  Eight
signatures each have two derivation witnesses; all others have one.  Both
paths are retained in those eight fibres.  A mechanical visibility score
uses witness multiplicity, downstream availability, certified input status,
and guard burden.  It exposes 24 leading candidates but promotes none.

The four meta-schemas are therefore:

1. typed slot substitution;
2. guard conjunction and residual concatenation;
3. aggregation of equal normalized macro signatures;
4. visibility ranking with zero theorem authority.

These schemas are self-catalytic in a precise sense: new proof-backed rules
create new incidences, which create new composite candidates and possibly new
parallel fibres.  They are not self-validating.  Even when two derivations
normalize to one signature, native semantics and joint guard satisfiability
remain obligations.

The executable artifact stores all 609 candidates and their 617 witness
paths.  Ten checks prove that generation is exhaustive, guarded, and wholly
nonpromoting.

> **Freeze evidence, not ontology.**

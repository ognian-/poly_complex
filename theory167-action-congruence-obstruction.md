# Letterwise congruence obstruction

Claim 167.15.  The partition of labelled occurrence subsets by exponent
counts is a letterwise automaton congruence for the full named add/remove
alphabet exactly when every multiplicity is at most one.  More strongly, the
full named alphabet admits no nondiscrete automaton congruence at all.

If named occurrence (j) belongs to one state (S) but not another (S'),
then (+j) is undefined on (S) and defined on (S'); equivalently, (-j)
has the opposite definedness.  A congruence must preserve definedness for
each letter, so it cannot merge (S) and (S').  Since distinct subsets
differ at some (j), every congruence block is a singleton.

When a prime has two occurrences, two singleton subsets containing different
copies have equal exponent count but are separated by the add letter for
either copy.  This supplies the explicit failures for (12,18,) and (36).
For squarefree (30), every count fibre is already a singleton, so the
statement holds vacuously rather than through a new quotient.

Adjoining a sink does not repair the square: one representative reaches an
ordinary target block while the other reaches the sink.  Calling the
exponent fold a letterwise quotient would therefore erase the precise datum
that the named alphabet was introduced to retain.

> **Freeze evidence, not ontology.**

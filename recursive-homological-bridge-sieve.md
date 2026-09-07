# A homological sieve for recursive bridge proposals

Status: exact incidence calculation; heuristic ranking only. Date: 2026-09-07.

Forget rule directions temporarily and regard every premise-to-conclusion
incidence as an edge of a graph.  The prospective chart has

\[
 (|V|,|E|,\beta_0,\beta_1)=(60,66,4,10).                \tag{1861.1}
\]

Each meta-grammar bridge adds one conclusion vertex and two premise edges.
Because its premises lie in different components, each proposal changes the
profile to `(61,68,3,10)`: it kills one reduced `H_0` class without creating
a new cycle.  Adding all three gives

\[
 (63,72,1,10).                                          \tag{1861.2}
\]

Thus the three proposals jointly connect the whole recursive chart at zero
first-homology cost.  This is stronger evidence of useful placement than a
raw similarity score.

Two controls clarify the interpretation:

- a redundant two-premise rule wholly inside the main component raises
  `beta_1` from 10 to 11; and
- a one-premise alias of the isolated finite window changes neither
  connectivity nor cycle rank.

The sieve therefore prioritizes **component-killing, cycle-neutral** bridge
questions.  It does not prove that their semantic diagrams commute.  The
three candidates now enter the held-out deck with their incidence scores,
while their mathematical outcomes remain unavailable to search.

> **Freeze evidence, not ontology.**

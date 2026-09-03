# Work 962 — semantic flatness separates into four independent predicates

Status: complete. Date: 2026-09-03.

The classification is
[apoly/semantic_connection_classification.py](apoly/semantic_connection_classification.py),
with frozen evidence in
[evidence/semantic-connection-classification-v1.json](evidence/semantic-connection-classification-v1.json).

## Associahedral horizontality theorem

For a binary operation `mu`, evaluate every parenthesized tree using `mu`.
The resulting section is horizontal on every rotation edge for every input
if and only if `mu` is associative.  One implication is local
associativity inside every context; the converse is already the unique
three-leaf rotation.

All sixteen binary operations on a labelled two-element set verify the
equivalence: eight are associative and exactly those eight are horizontal in
degrees three and four.  Catalan convolution and polynomial multiplication
remain horizontal through seven checked leaves by their exact associative
laws.

## Four distinct questions

The carrier now distinguishes:

1. whether a semantic section is strictly horizontal;
2. whether weak transport has been supplied;
3. whether its face holonomy is flat; and
4. whether a semantic filler realizes that flatness.

Raw EML fails the first while its trivial connection satisfies the third.
ETP supplies two directed fillers and retains three open horns.  Work2-style
independent `S_3` transports give 18 flat and 18 genuinely curved
commutator panels even though every pair has the same abelian signed-edge
shadow.  Constant scalar braiding passes Yang--Baxter while failing the block
hexagon.

Thus “flat” is not one bit.  Strict algebra, weak comparison, connection
holonomy, and proof-cell existence are separate coordinates of the residual
fibration.  This classification prevents scalar equality, telescoping edge
differences, or coarse boundary shape from standing in for coherence.

> **Freeze evidence, not ontology.**

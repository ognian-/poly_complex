# Work 985 — overlapping graft collars reconstruct the associahedral dual nerve

Status: complete. Date: 2026-09-03.

The overlap calculation is
[apoly/operadic_collar_coherence.py](apoly/operadic_collar_coherence.py), with
frozen panels in
[evidence/operadic-collar-coherence-v1.json](evidence/operadic-collar-coherence-v1.json).

## Result

A fixed consecutive leaf interval \(I\) defines a product chart \(U_I\): the
binary trees in which \(I\) is a subtree. Two such charts overlap exactly
when their intervals are disjoint or nested. More strongly, pairwise
compatibility is sufficient for every finite overlap. The chart nerve is
therefore the flag complex of laminar interval families.

Maximal laminar families are exactly the proper cluster sets of binary trees.
Consequently the overlap nerve is the simplicial dual boundary of the
associahedron. The residual collars discarded by any one product chart are
not noise: taken together with their overlaps, they reconstruct the global
associahedral carrier.

Every rotation exchanges one incompatible interval pair and retains a common
laminar base. Restriction to deeper overlaps is literal inclusion, hence
strictly coherent. At codimension two, independent exchanges form squares
and interacting exchanges form pentagons. Exhaustive panels through eight
leaves verify pair, triple, edge, square, and pentagon laws. The all-arity
claim follows through the established tree-cluster/triangulation induction;
no semantic-fibre descent is inferred yet.

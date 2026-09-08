# The common carrier is a typed correspondence envelope

Status: guarded synthesis theorem established at Work 2109.

The new mechanisms have one common shape.  A rank-one cell from `A` to `B`
contains an addressed witness apex and two legs

\[
 A\xleftarrow{\ell}W\xrightarrow r B.                   \tag{CE.1}
\]

A relative rank-two cell compares parallel instances by a map of apices or
a natural transformation compatible with both legs.  Rank three records
associators, interchangers, Bianchi cells, or another coherence among those
comparisons.

This gives a four-level interface:

| relative rank | stored object |
|---:|---|
| 0 | typed boundary carrier |
| 1 | correspondence with witness apex |
| 2 | apex comparison and its leg squares |
| 3 | coherence among comparisons |

The lineages instantiate the interface differently:

- residual transport uses graph correspondences in finite bijections or
  action groupoids;
- finite trace and quotient relations use spans of finite sets;
- HDAG uses witness-preimage spans;
- factorization uses addressed proof-history correspondences;
- BGP uses natural quasi-isomorphisms in a localized chain carrier;
- EML uses metric-framed tangent intertwiners; and
- Work2 requires a literal source attaching map.

Their totalizers also differ: fibre sums, Boolean support, multiplicity
matrices, nerves, cohomology, `K0`, or analytic jets.  These are observers of
(CE.1), not its definition.

One exact separator prevents over-unification.  For graph spans

\[
 A\xleftarrow{1}A\xrightarrow f B,
 \qquad
 A\xleftarrow{1}A\xrightarrow g B,                       \tag{CE.2}
\]

a map of spans over the fixed endpoints is forced to be the identity on the
apex, and therefore exists exactly when `f=g`.  A nonzero triangle transport
defect cannot be relabeled a 2-cell in `FinSet`; an action-groupoid or other
enriched target must actually supply the comparison arrow.

Thus the synthesis is strong but typed:

\[
 \boxed{\text{boundary} + \text{witness apex} +
 \text{legs} + \text{comparison} + \text{totalizer}.}    \tag{CE.3}
\]

Object-per-dimension gains a precise relative reading: dimension records
where a witness, comparison, or coherence first becomes necessary, while
the operation itself remains a decoration.

Evidence: [envelope certificate](evidence/Typed-correspondence-envelope-v1.json).


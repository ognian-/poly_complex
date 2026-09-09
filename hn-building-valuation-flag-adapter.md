# HN slopes and valuation weights share a flag chart, not an ontology

Status: exact finite adapter at Work 2244.

Sort a zero-sum log weight \(\beta\) in descending order.  Read its entries as
slopes and the sorting permutation as a complete flag.  Repeated entries
merge adjacent steps into a parabolic block.  This gives the finite adapter

\[
(\text{addressed valuation weight})
\longmapsto
(\text{slope multiset},\text{flag},\text{wall partition}).
\]

For a regular weight such as \((2,0,-2)\), all six coordinate flags have the
same sorted slope multiset.  Forgetting the flag is therefore six-to-one.
Retaining it reconstructs the addressed weight.  At \((1,1,-2)\), the equal
top slopes have a two-element stabilizer and only a partial flag is intrinsic.

This is the precise common chart with Harder--Narasimhan/building language:
weights behave like slopes, chambers like complete flags, walls like
parabolics, and apartment transitions like changes of splitting.  It does
not assert that Lamy's valuation complex is a Bruhat--Tits building or that a
specific vector bundle realizes every chart.


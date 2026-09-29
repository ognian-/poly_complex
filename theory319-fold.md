# Theory319 — the cohomological fold keeps the parallel-edge period

Baseline `1d72a693f`; advisory construction for main adjudication.
Automatic promotions = 0. This is an actual finite oriented multigraph
cochain receiver, not an assertion that arbitrary chart overlaps have this
shape. It retains the graded law maps from the actual Theory318 four-corner
receiver without treating them as ordinarily associative.

## 1. The exact fold

Let a graph have vertices 0,1 and m>=2 distinct labelled edges, each oriented
0->1. For any complex vector space or supplied right coefficient module V,
its cochain complex is

    V² --d0--> V^m,       d0(x0,x1)=(x1-x0,...,x1-x0).

Keep positive scalar edge metric weights w0,...,w_(m-1), W=sum wi. For an
edge cochain y define its weighted mean and addressed periods

    mu(y)=(sum wi yi)/W,      delta_i=yi-y0, 1<=i<m.

The degree-one fold is the exact isomorphism
`F1(y)=(mu,delta_1,...,delta_(m-1))`, with F0=identity. Its inverse is

    y0=mu-(sum_(i>0) wi delta_i)/W,      yi=y0+delta_i.

Thus the folded differential is `(x0,x1)->(x1-x0,0,...,0)`. It separates
the exact common edge response from genuine cohomological period data; it
does not identify the m addressed edges. The cohomology is V in degree 0
and V^(m-1) in degree 1.

There is also an explicit contraction. Let
`P0(x0,x1)=((x0+x1)/2,(x0+x1)/2)`,
`H1 y=y-mu(y)*1`, and `h(y)=(-mu(y)/2,mu(y)/2)`. Then

    h d0=I-P0,        d0 h=I-H1.

So the retained harmonic state, not merely its rank, survives. Forgetting
the delta coordinates and retaining only one edge kills all m-1 copies of
H1. For m=2, y=(0,1) has period 1, although the single-edge graph has H1=0.
This is a strict counterexample to topology-preserving collapse of parallel
overlaps without residual data. It is not an obstruction to an enriched fold
that keeps the period, which the displayed construction supplies.

## 2. Metric and trace are retained as different data

The original metric is diag(w0,...,w_(m-1)). Transporting it by F1 inverse
gives a block diagonal matrix. The mean block is W; its period block is

    G_ij = wi*delta_ij - wi*wj/W,       i,j>0.

It is positive definite because it is the pullback of the original positive
metric by an isomorphism. Equivalently a nonzero period reconstructs a
nonzero weighted-mean-zero edge cochain, with strictly positive norm.
The off-diagonal mean/period blocks vanish. The projection H1 is
selfadjoint for the original weighted metric, although usually not for the
unweighted coordinate metric.

For y=(0,1) and weights (1,2), the folded state is `(2/3,1)`, the harmonic
representative is `(-2/3,1/3)`, and the new metric is diag(3,2/3). Deleting
the period loses both its cohomology and its energy 2/3.

Metric weights are not module-trace multiplicities. They rescale the
inner product on fixed copies of V; they do not alter the number of right
module summands. The fold carries both the metric and the pre-existing
module trace explicitly instead of replacing one by the other.

## 3. Interaction with the actual graded four-corner law

Specialize V to Theory318's balanced four-corner source, with all four
octonion factors retained, then extend its right pM4p action to pM4.
That source has right-M4 trace dimension 1024; each of the five parenthesized
law maps has target trace dimension 2. The fold's source-cohomology trace
dimensions are therefore `(1024,1024*(m-1))`; the law-target ones are
`(2,2*(m-1))`. The coefficient corner path is required nonzero by the
literal receiver. This uses the actual balanced module, not a multiplication
of guessed corner ranks.

Apply each law map edgewise. Since F1 and h act only by scalar combinations
on the edge coordinate, each law map separately commutes with them. On a
homogeneous grade quadruple, the five retained multiplication coefficients
are exactly the five signs from Theory318; their ratios keep the same
graded associator phi and its pentagon. The fold is the identity on every
octonion tensor coordinate and never mixes grades or parenthesization tags.
Linearity extends the commuting diagram over the full graded source.

In particular the inherited explicit grade witness still has unequal
ordinary parenthesized composites after folding. A cochain isomorphism and
a coefficient balancing associator do not erase a nonassociative law. No
same-object multiplication on a one-sided module, ungraded associativity,
infinite Hilbert-correspondence completion, or perfectoid descent is inferred.

## 4. Literal checks and limits

`apoly/theory319_fold.py` supplies `fixture()` and `receive_packet()`. It
checks 2<=m<=8, distinct retained edge addresses, positive exact rational
weights, all fold/inverse/chain/contraction equations, transported metric,
and all five edgewise law signs for the actual supplied corner fixture.
The mathematical formulas hold for every finite m>=2; the service cap is
resource control, not a theorem hypothesis. Tests cover every supported
edge count, nonuniform weights, exact and nonexact cycles, a nonzero
associator witness, and literal changed-receiver guards.

This exact fold does not imply that chart transition maps are exact
cochains, that parallel overlaps may be deleted, or that a finite graph
models a named building or condensed descent problem. The retained period
is the precise residual that a further geometric adapter must realize.

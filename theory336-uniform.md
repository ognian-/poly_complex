# Theory336 — different native approximation producers retain a kernel

Baseline `3ce7f0e559c0edfaf59bebc8e2f060825c047b4e`. This proof extends
the ordinary compact receiver of Theory335, not a solid/perfectoid category.
Write Xu, Xw, Wu, Ww, Hu, Hw, F and Y as in Theory333–335. Integer inner
and outer addresses are unchanged; no fractional point-set dimension is used.

## Finite-factor packets and actual global producers

Let T=(omega+1)^omega and let pi select d distinct coordinates, d finite.
For each of finitely many l choose positive integer weights w_lj, distinct
nonnegative offsets c_l and nonzero principal parts a_l in K/A. At a point
where all selected coordinates n_j are finite define

`q_r(t)=sum_l e_(r+c_l+sum_j w_lj n_j) a_l`;

otherwise q_r(t)=0. For every fixed inner address i, each contributing fibre
is finite in N^d because every weight is positive. Its cylinder preimage is
clopen; consequently every q_r is weak-continuous. At an infinite coordinate
all these finite fibres avoid a sufficiently distant tail. This proves the
claimed continuity, not just a limit of sampled values.

Set C=max c_l, W=max_l sum_j w_lj and b_r=(1+W)r+C. Two actual lifts are:

`u^box_r=1_(all n_j<=r) q_r`, and `u^proj_r=P_(b_r) q_r`.

The box is a finite clopen union, so the first row has finite image and is
globally discrete-continuous. Its support is bounded by b_r. The second row
is globally discrete-continuous by the finite projection theorem. At any
fixed point with all n_j finite, both equal q_r for r>=max n_j; at a point
with an infinite coordinate both and q vanish. Therefore both residuals
q-u have pointwise finite outer support and belong to Ww. Both lifts map to
the same genuinely nonzero Hw class: at the all-zero point distinct c_l
give nonzero inner entries moving outwards with r; no fixed finite support
diagonal can equal these values eventually. This is an all-point construction.

No canonical additive choice of support bounds for arbitrary q is asserted.
These particular constructors are A-linear in the entered a_l once the
weights, offsets and coordinate marking are fixed.

## Producer comparison is a nontrivial support-kernel class

The difference y=u^proj-u^box lies in Xu^N and Ww, hence Y. Its eventual
value is zero. Under the exact split kernel from Theory333 it occupies
the Y/Wu summand, not the weak-selection summand Xw/Xu.

For the single-factor d=2 example w=(1,1), c=0, a!=0, b_r=3r,
choose t^(r) with selected coordinates (r+1,0). For every r>=1 the box
lift is zero but the projection lift equals e_(2r+1)a because 2r+1<=3r.
Thus y_r is not the zero section for arbitrarily large r, so y is not Wu.
The injectivity Y/Wu->Hu proves [y]!=0. Both valid lifts of the same nonzero
image differ by a native nonzero kernel class. Equality in the target is
therefore strictly weaker than equality of producers in the source.

At each fixed t this y vanishes eventually. The t^(r) witnesses vary with r;
replacing them by one fixed point would be an invalid uniformity argument.
For d=1,w=1,c=0, the box and projection constructors coincide since
r+n<=2r iff n<=r. A dimension-one control therefore has y=0. Multi-factor
interaction, not additional copies of the old diagonal absorption, creates
the displayed support-kernel discrepancy. Other multi-term packets may
cancel; the nonzero theorem is stated only for the specified one-term client.

## Functoriality retains the producer, not just its image

For an actual continuous map h:T'->T with T' compact, precomposition
preserves globally discrete and weak continuity, finite outer support and
diagonals, hence supplies maps on Hu,Hw,Y/Wu and Xw/Xu commuting with F.
The marked projections P_b and the box indicators commute with pullback
exactly. Thus the two lifts and their difference pull back with their full
formulas. A nonzero kernel class need not remain nonzero under an arbitrary
h: a constant map has finite-point eventual support and kills this y in
Y/Wu. Surjectivity of h does preserve the displayed nonzero-row witnesses.
This is an actual naturality statement with a genuine hostile constant
pullback, not a claim that all coefficient comparisons are faithful.

## Strict execution and non-claims

Generic finite-factor output records kernel nonvanishing as unadjudicated,
not false; only the named one-factor control records a proved zero difference.

The finite API evaluates the entire entered formula at an actual addressed
product point, adds colliding Laurent factors rather than dropping their
multiplicity, checks both decompositions and displays y. Its interaction
mode emits the nonzero-row witness above. Finite execution does not decide
unknown continuity, uniformity or the infinite quotient. Shared finite
coordinates do not justify replacing the independent-coordinate separator
of Theory335 by an onto theorem. No solid sections, unbounded comparison,
native global cycle or automatic promotion is supplied.

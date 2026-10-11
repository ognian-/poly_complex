# A marked stochastic refinement between two Gamma reference charts

Theory377 advisory. Let U be the actual bounded-rate changed cusp Thorin
measure with mass theta, and let B2>B1>=sup(support U). Use the inherited
Gamma-plus-Poisson representation at B1 as input, preserving each original
jump's rate and low/atomic mark, order and count N1.

The Gamma base itself has the exact independent decomposition

 Gamma(u theta,B1) = Gamma(u theta,B2)+CP(nu_delta),
 nu_delta(dy)=u theta(e^-B1 y-e^-B2 y)dy/y,
 Lambda_delta=u theta log(B2/B1).

This is verified by its Laplace exponent, or Frullani and Tonelli. To sample
one extra jump choose R log-uniform in [B1,B2], then Exp(R). Independently
superpose this extra marked finite jump list with the existing list. The
full Poisson jump measure becomes
u_U,B1+nu_delta=u integral(e^-b y-e^-B2 y)U(db)dy/y,
which is exactly the B2 chart. The total positive sum has the same law.
This gives an explicit common coupling of BOTH reference charts with the
SAME physical sum X=G2+old jumps+extra jumps, and with G1 defined as
G2+extra jumps. Consequently the refinement retains the old jumps verbatim;
its inverse forgets extra rate/order marks and merges their values into G1.

A conditional forward Markov kernel from a sampled B1 chart exists by
regular conditional probabilities on these standard Borel spaces. Sampling
that kernel effectively from an already supplied G1 requires its Gamma/CP
bridge law; the independent generative coupling does not automatically
supply an executable conditional bridge. The reverse coarsening described
above IS deterministic on the coupled refined chart. Distinguish these
variance directions when claiming an actual native adapter.

Under the generative coupling, N2=N1+N_delta with independent
N_delta~Poisson(u theta log(B2/B1)). Thus expected count increases by this
exact positive amount; for a requested count budget B1 is preferable.
No chart-independent count entropy or graph volume follows. Conditional
on n jumps, the retained-coordinate replacement (g,y)->(x,y) has full
metric J^T J, determinant1, and graph augmentation has determinant n+2.
Refinement changes n and this full metric despite preserving X exactly.
Every count/rate/low-mixture/order mark remains part of the retained object.
The countable strata and their one-way coarsening are not a single fixed
native variety, an inverse EML law, a ring retraction or a heat intertwiner.

# Theory285 cycles — frozen admissible-cube design

Advisory design, baseline `4363af2c3`; no finite companion has run.
Receiver is exactly S=P1_u x P1_t, a!=b finite, c=a-b,
ell=u/((t-a)(t-b)), f=(t-a)/(t-b). Rational coefficients;
`automatic_promotions=0`. Preserve Theory284's residues and bad-graph
obstruction: the graph (ell,f) remains inadmissible.

Set x=u/c² and v=f. These are independent global P1 coordinates on S,
and ell=x(1-v)²/v. The corrected one-cube chain becomes
[x=0,v]+[x=infinity,v^-1]+[v=0,x^-1]+[v=infinity,x].
The graph of (x,v), unlike (ell,f), meets every double face in a point.
Its signed boundary differs from that chain by two inversion sums.

Construct an inversion surface on any of the required P1 curves, with
coordinate z and cube coordinates s,w, by w=(s-1)/(s-z). Its closure in
P1_z x (P1\{1})² should have boundary [z]+[z^-1] modulo explicitly retained
degenerate point-times-cube components. Verify all four faces and all four
double faces, including z=0,infinity and the excluded value1.
Then the sum of the graph (x,v) and two specified embedded inversion
surfaces is a candidate admissible Bloch two-cube bounding the actual
corrected chain, not a reverse map from Lambda or an appeal to analytic
moving. Freeze orientations before checking.

Hostiles: deleting degenerates before identifying them; treating inverse
graphs as additive negatives at raw chain level; confusing Bloch rational
equivalence with Lambda alteration relations; claiming that this moves
the original bad graph through an unprovided admissible flat family;
claiming a nonzero regulator from an explicit boundary.

Source intake awaits main release. Exact computations will check projective
face equations, orders, coordinate inversion and all dimension bounds.
Remaining claims about arbitrary cycles, modulus or integral signs are out
of scope unless directly proved in the written receiver-local argument.

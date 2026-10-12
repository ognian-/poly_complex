# The declared PF path AF expectation has index5 and nine central summands

This extends test71 after the initial root packet was frozen. It does not
identify this AF construction with the original graph-Cstar or recorder
receiver. The original three strongly connected graph components remain
correct; they do not exhaust the period-refined AF center.

At stage0 choose one path j(v,g) of each grade g in{-2,-1,0,1,2} ending at each
endpoint v. The finite quasi-basis consists of

    (u_(i,g),v_(i,g))=(E_(i,j(v,g)),E_(j(v,g),i)), endpoint(i)=v.

There are5·307=1535 pairs. Embed these pairs by the actual balanced-tail maps
already constructed. At a later stage every path a has a unique old prefix
parent(a) and a complete appended tail t(a). For a matrix unit E_(a,b), the
only surviving left quasi-basis term uses i=parent(a), g=grade(b). Multiplication
by v gives E_(j(v,g)t(a),b); the substituted path exists because j(v,g) ends at
the same old endpoint as parent(a). Its final endpoint equals endpoint(a),
which equals endpoint(b). The equal-grade expectation therefore retains it,
and multiplication by u restores E_(a,b). All other terms vanish. The right
identity follows with a and b exchanged. This proves the two quasi-basis
identities at every finite stage, including cross-tail and cross-old-endpoint
matrix units; it is not restricted to the image of the old algebra.

The exact reconstruction checks10092 matrix units at552 paths and34362 at1044
paths. At every stage sum(u v)=5I. Both identities pass to the norm closure
because the expectation, multiplication and finite sums are bounded. Thus the
declared unital AF expectation has Watatani index5I. Pinching into five grade
blocks satisfies E(x)>=x/5 for positive x by Cauchy–Schwarz. A5 by5 all-ones
positive matrix on one representative of each grade has expectationI and
largest eigenvalue5, so no larger constant works. This establishes the sharp
positivity constant1/5 as well.

For the center, each rose vertex has a phase in Z/3: the junction is0 and the
two subdividing positions are1,2. A balanced tail adds1 to both phases. At
stage k the nine labels

    (blue endpoint phase−k, red endpoint phase−k) mod3

are preserved by the inclusions. Summing endpoint identities with a given
label defines nine nonzero mutually orthogonal central projections whose sum
is1. After telescoping three stages, the adjacency inside each phase pair is
strictly positive of rank1, with every row sum6. The actual nine block matrices
are saved and checked. Any nonzero finite-stage projection then reaches every
vertex in its summand; the standard finite-stage ideal argument for AF
algebras shows that each such summand is simple. Hence the center is exactly
C^9. The graph's three strong components group these labels by phase
difference, giving sizes13,11,11. Their periodicity is why the finer center was
not visible from the strong-component count alone.

This resolves the finite-quasi-basis compatibility and Cstar-limit index
question for this declared tagged receiver. A GNS von Neumann identification,
physical/PF state comparison, prefix-safe graph realization and cup/metric
transport remain open. The new Cantor-AF paper's simple-algebra mechanism still
does not transfer: this receiver has nine central summands and no supplied
free/minimal/amenable group action.

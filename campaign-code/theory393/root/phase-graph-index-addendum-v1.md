# Actual graph expectation and tagged AF expectation are different

This is a further source-driven test71 result. Let G be the actual product of
the subdivided two-loop blue rose and three-loop red rose. Its graph-Cstar
algebra has the relative circle action which assigns a path its blue length
minus red length. We use the explicit graph algebra, not an unidentified
original RDIC or physical-ODE operator algebra.

At the blue junction the two three-edge returns b0=(0,1,2), b1=(3,4,5) give
isometries in the junction corner with orthogonal ranges. Tensor their corner
with the nonzero red-junction projection. Nonzeroness can be seen directly in
the representation on infinite graph paths; there are no sinks. For any n,
the words w_j=b0^j b1,0<=j<n, are pairwise prefix free. Their initial projections
are the same nonzero p, and S_(w_i)^* S_(w_j)=delta_(ij)p by the literal graph
relations. Consequently e_(ij)=S_(w_i)S_(w_j)^* are matrix units in a nonzero
M_n corner. The relative grades are3(j+1), all different. Circle averaging E
therefore satisfies E(e_(ij))=delta_(ij)e_(ii).

Set J_n=sum_(i,j)e_(ij) and P_n=sum_i e_(ii). Then J_n is positive,
J_n²=nJ_n and E(J_n)=P_n. On the nonzero range of J_n, positivity of
E(J_n)−cJ_n requires c<=1/n. Hence no uniform positive constant c can satisfy
E(x)>=cx for all positive x.

For completeness, a finite quasi-basis (u_i,v_i), i=1..N, would imply such a
constant without appealing to a factor-index theorem. Its first identity gives
a=sum_i u_i E(v_i a). Operator Cauchy–Schwarz and the Schwarz inequality for
the unital completely positive E yield

    a* a <= N max_i||u_i||² sum_i E(v_i a)*E(v_i a)
         <= N max_i||u_i||² sum_i||v_i||² E(a* a).

The coefficient is finite and nonzero, and every positive x is a* a. This
contradicts the arbitrarily large corners. Thus the actual graph relative-gauge
expectation has no finite Watatani quasi-basis. This is an independently proved
source application of Chambers' relative-gauge mechanism; the paper's final
general index comment is not being treated as a checked theorem for our graph.

The script checks the actual edge returns, all prefix comparisons and matrix
identities at n=2,3,5,8,16. The arbitrary-n proof is the prefix-free construction
and inequalities above, not extrapolation from those five samples.

There is also an immediate hostile for the proposed natural map from the
tagged finite-prefix algebra to graph monomials. The empty path at a start
vertex and an outgoing one-edge path are distinct orthogonal diagonal matrix
units in the tagged algebra. Their proposed images are P_start and S_e S_e*.
But P_start S_e S_e*=S_e S_e* is nonzero, so that assignment does not preserve
multiplication. The witness uses an actual blue edge and its complete endpoint
labels. This is why adding retained prefix tags was a genuine receiver change.

The declared tagged AF expectation has index5I by the preceding addendum.
It cannot be identified with the graph expectation by an isomorphism carrying
one expectation to the other. This does not prohibit a bounded-grade
compression, Toeplitz/vacuum construction, correspondence, or non-unital map
with additional data. Those are precise successor alternatives. No scalar
Jones index or GNS factor identification is asserted here.

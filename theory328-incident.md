# Theory328 — tensor rank is the exact segment minimum

Let U be a rational vector space, beta a NONZERO p-multivector, and
x=sum_j r_j u_j with a named Q-independent finite real basis (r_j) and
u_j in U. Consider the two-endpoint chain [x]beta−[0]beta and native edges
with nonzero rational directions and typed real lengths. Allow new Steiner
vertices and arbitrary legal (p−1)-multivector edge labels.

**Theorem.** If u_j wedge beta=0 for every j, the minimum number of native
segments in a filling is rank_Q(u_j). This is a fixed-beta two-endpoint
statement, not a general multi-endpoint network minimization theorem.

Proof of existence: choose a rational basis v1,...,vr of the row span.
Then x=sum_i s_i v_i with s_i in the supplied real basis. The annihilator
A_beta={u:u wedge beta=0} is rational linear, hence contains each v_i.
For any nonzero v_i choose lambda_i with lambda_i(v_i)=1. The contraction
identity i_lambda(v wedge beta)=lambda(v)beta−v wedge i_lambda(beta)
gives beta=v_i wedge eta_i where eta_i=i_lambda_i(beta). Successive partial
sums of s_i v_i are typed Steiner vertices. Each of the r incident segments
has endpoint coefficient beta, and intermediate boundaries cancel. This
does not require beta to be decomposable.

Proof of minimality: in any finite filling graph, summing boundaries on a
component gives zero. Since beta is nonzero, 0 and x must lie in the same
component. A simple path between them has k edges, with rational directions
w_i and real lengths t_i, so x=sum_i t_i w_i. Even if the filling uses new
real lengths, extend their rational span together with the given basis to a
finite rational basis. Comparing the original r_j coordinates shows each
u_j belongs to span_Q(w_i). Therefore rank(u_j)<=k<=total segment count.
This lower bound survives arbitrary labels and additional cycles in the graph.
For x=0 the empty filling has minimum0. Beta=0 is excluded: it has an empty
boundary regardless of offset rank.

For a two-endpoint fixed-beta chain the complete higher moments vanish
when all u_j wedge beta vanish: every positive symmetric moment includes
one such factor. General endpoint families still require the complete
moment separator from Theory327; first-moment zero alone is not enough.

The exact default example in U=Q5 has beta=e0 wedge e1 wedge e2 and
x=e0+sqrt2 e1+sqrt3 e2: minimum3. A nondecomposable example
beta=e0 wedge(e1 wedge e2+e3 wedge e4) has annihilator containing e0
and a minimum1 offset along e0. The implementation verifies contraction
and every rational row decomposition; it does not infer real independence
from a string or implement a generic transcendental equality oracle.
`automatic_promotions=0`.

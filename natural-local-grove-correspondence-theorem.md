# Natural local grove-correspondence theorem

Status: proved for every finite coefficient fibre whose declared local
switching graph has a perfect matching. Date: 2026-09-05.

Let (L_mu) and (R_mu) be the direct and staged configurations over one
original-edge monomial (mu).  Form a bipartite graph (A_mu) by joining
(ellin L_mu) to (rin R_mu) exactly when their layer recolouring obeys
the declared local switch relation.  Assume (A_mu) has at least one perfect
matching and write (mathfrak M_mu) for its finite set of perfect matchings.

Define

\[
 W_mu(\ell,r)=
 \frac{\#\{M\in\mathfrak M_\mu:(\ell,r)\in M\}}
      {|\mathfrak M_\mu|}.
\tag{1}
\]

Then:

1. (W_mu) is supported on local switches;
2. every row and every column sums to (1);
3. every automorphism or relabelling of the typed bipartite fibre transports
   (W_mu) to the corresponding (W_{mu'});
4. consequently (W_mu) is a canonical, label-natural rational
   correspondence with unit pushforward to both expansions.

Indeed, every perfect matching contains one edge at each left and right
vertex, proving the two marginal identities after averaging.  Any typed
fibre isomorphism permutes the set of perfect matchings and preserves the
incidence count in (1), proving naturality.  This is an average in the free
rational module on local correspondences; it is not an integral bijection.

The distinction is forced.  On the four-cycle with retained port (0),
dropped ports (1,2), and their transposition, one invariant coefficient
fibre has two direct states forming a free (C_2)-orbit and two staged states
that are individually fixed.  An equivariant bijection would preserve the
number of fixed points, so none exists.  Its local switching graph is
(K_{2,2}), whose two perfect matchings average to

\[
 W_\mu=\begin{pmatrix}1/2&1/2\\1/2&1/2\end{pmatrix}.
\tag{2}
\]

Invariance and unit column sums force every entry in (2) to be (1/2).
Thus denominator two is necessary, not an artifact of a chosen algorithm.

Across the 355 previously constructed coefficient fibres, the local graph
has at least one perfect matching.  Formula (1) therefore canonically upgrades
the finite Work 1272 existence witnesses.  This does not prove that every
graph and boundary flag has such a local perfect matching; without that
guard, the complete coefficient-fibre coupling of Theory 75 remains the
universal correspondence.

> **Freeze evidence, not ontology.**

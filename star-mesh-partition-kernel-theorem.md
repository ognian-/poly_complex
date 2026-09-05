# Star--mesh partition-kernel theorem

Let (B={1,ldots,n}), (ngeq4), let (g_i>0), and put
(G=sum_i g_i).  Compare two networks with boundary (B):

- the hub star (S_g), whose edge (i h) has conductance (g_i);
- the complete graph with conductances (q_{ij}=g_i g_j/G), together with
  an interior leaf of conductance (G) attached to any boundary vertex.

The leaf is electrically invisible and compulsory in every grove. Kron
elimination of the hub gives the complete graph, so both networks have the
same response.

For a boundary partition (pi), write (Z_S(pi)) and (Z_M(pi)) for its
grove totals. If (Asubseteq B), write (G_A=sum_{iin A}g_i). Then

\[
Z_S(\pi)=
\begin{cases}
G,&\pi=1|\cdots|n,\\
\prod_{i\in A}g_i,&\pi\text{ has exactly one nonsingleton block }A,\\
0,&\pi\text{ has at least two nonsingleton blocks},
\end{cases}
\tag{1}
\]

whereas weighted Cayley gives

\[
Z_M(\pi)=G\prod_{\substack{A\in\pi\\|A|\geq2}}
G^{-(|A|-1)}G_A^{|A|-2}\prod_{i\in A}g_i.
\tag{2}
\]

Indeed, the hub can serve only one nonsingleton component. In the mesh, each
block independently carries a spanning tree, and the tree polynomial of the
complete graph with edge weight (x_i x_j) is
((\sum_i x_i)^{k-2}\prod_i x_i).

Consequently

\[
Z_S(\pi)=Z_M(\pi)
\quad\Longleftrightarrow\quad
\pi\in\{1|\cdots|n\}\cup
\{ij|\text{singletons}\}\cup\{B\}.
\tag{3}
\]

The forward implication uses positivity. A proper block (A) of size at
least three has mesh/star ratio ((G_A/G)^{|A|-2}<1); two nonsingleton blocks
give positive mesh weight and zero star weight. Thus response, the rooted
total, every one-pair total, and the spanning-tree total agree while every
other partition detects the hidden realization.

This gives a family of exact witnesses, not a complete classification of all
response fibres. It also explains why circular-planar reconstruction is not
contradicted: the effective complete graph for (n=4) is not a circular-planar
network with all four ports on one outer face.

The mathematical consequence for nested folds is sharp. Pair channels are a
sufficient receiver for Theory 74's one-pair formulas, but arbitrary partition
substitution over general networks requires an enriched connectivity state.

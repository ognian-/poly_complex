# The free-loop comparison cylinder

Status: native finite Work2 attachment. Date: 2026-09-07.

## 1. Two presentations of a composite lift fibre

Let `L=mn`.  A direct composite transfer labels its surviving lifts by

\[
 D=\mathbb Z/L\mathbb Z.
\]

The nested transfer labels the same underlying set by pairs

\[
 N=\{0,\ldots,n-1\}\times\{0,\ldots,m-1\},
 \qquad c(j,k)=j+nk.                                      \tag{1845.1}
\]

Transporting the cyclic successor on `D` through `c` gives the odometer

\[
 s(j,k)=
 \begin{cases}
  (j+1,k),&j<n-1,\\
  (0,k+1\bmod m),&j=n-1.
 \end{cases}                                             \tag{1845.2}
\]

The carry is essential.  Independent componentwise rotation would describe
`C_n x C_m`, not the distinguished `C_{mn}` deck history; even when those
groups happen to be abstractly isomorphic, equation (1845.1) does not erase
the chosen successor and its carries.

## 2. A parented comparison complex

Construct a CW complex `X_{n,m}` with:

- direct vertices `d_l` and nested vertices `u_l`, `l in Z/LZ`;
- rim edges `a_l:d_l -> d_{l+1}` and `b_l:u_l -> u_{l+1}`;
- witness edges `v_l:d_l -> u_l`; and
- square cells with attaching chains

  \[
  \partial q_l=a_l+v_{l+1}-b_l-v_l.                     \tag{1845.3}
  \]

Thus each square says that comparison commutes with one deck-successor
step.  The labels on the lower rim are decoded as the odometer pairs from
(1845.2), so the construction keeps the nested parents rather than merely
their aggregate cardinality.

## 3. Exact cellular theorem

For every tested `m,n >= 2`, exact rational row reduction gives

\[
 \operatorname{rank}\partial_1=2L-1,
 \qquad
 \operatorname{rank}\partial_2=L,
\]

and therefore

\[
 (\beta_0,\beta_1,\beta_2)(X_{n,m})=(1,1,0).             \tag{1845.4}
\]

Before adding the square witnesses, the ladder graph has first Betti number
`L+1`.  The `L` supplied comparison cells kill exactly the spurious
presentation loops, leaving one common winding class.  Omitting even one
square leaves an additional `H_1` class.  Hence aggregate transfer equality
does not manufacture Work2 coherence: the attaching maps are operative
data.

## 4. Boundary

`X_{n,m}` is a finite comparison object, not the topology of the analytic
free-loop space and not a cellular model of `THH`.  It proves that the direct
and nested finite lift presentations admit a coherent cylinder once the
successor-compatible squares are supplied.  It does not infer those squares
from equal cardinalities.

> **Freeze evidence, not ontology.**

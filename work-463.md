# Work 463 — bounded Lorenz-adjacent transfer and zeta control

Status: complete. Date: 2026-08-30.

## Outcome

The Lorenz detour earns a real bridge, but at the finite symbolic level.  A
two-symbol shift with `RR` forbidden has vertex transition matrix

~~~text
A = [1 1]
    [1 0].
~~~

Its edge, or two-block, presentation has three states `LL, LR, RL` and matrix

~~~text
B = [1 1 0]
    [0 0 1]
    [1 1 0].
~~~

The two directed state complexes are not isomorphic: they have two versus
three states and three versus five transitions.  Both are strongly connected
terminal SCCs, so SCC classification alone cannot express why they encode the
same periodic dynamics.

## The factorization bridge

Let `R` record the source vertex of an allowed edge and `S` its target.  Exact
matrix multiplication gives

~~~text
A = R S,       B = S R.
~~~

This is simultaneously:

- a nested path fold through the edge interface;
- a factorization/refactorization of the transfer carrier;
- a vertex-to-edge presentation change; and
- a finite symbolic instance of stable dynamics under refinement.

For periods one through eight, both presentations have fixed-point counts

~~~text
1, 3, 4, 7, 11, 18, 29, 47
~~~

and primitive-orbit counts

~~~text
1, 1, 1, 1, 2, 2, 4, 5.
~~~

Their exact Bowen–Lanford denominator is the same:

~~~text
det(I-tA) = det(I-tB) = 1-t-t^2.
~~~

The factorization also survives a rational weighted transfer fixture.  With
branch-arrival weights `u=1/2` and `v=1/3`, the vertex and edge presentations
again arise as `RS` and `SR`, and both have determinant

~~~text
1 - (1/2)t - (1/6)t^2.
~~~

Thus the preserved object is not raw state count but periodic/transfer data
carried through a typed rectangular interface.  The extra state contributes
only a zero spectral direction.

## Kneading-style control and boundary

Removing the `RR` prohibition gives the full two-shift denominator `1-2t`,
so the symbolic itinerary constraint is load-bearing rather than decoration.
This is the bounded point of contact with kneading theory: itineraries and
forbidden words control periodic data, while block presentation may change
without changing it.

The terminology is anchored in the primary literature on interval-map
kneading, finite-type shift zeta functions, block coding, and the topology of
Lorenz attractors:

- J. Milnor and W. Thurston, *On iterated maps of the interval*;
- R. Bowen and O. Lanford, *Zeta functions of restrictions of the shift
  transformation*, DOI `10.1090/pspum/014/9985`;
- W. Parry and R. F. Williams, *Block coding and a zeta function for finite
  Markov chains*, DOI `10.1112/plms/s3-35.3.483`;
- R. F. Williams, *The structure of Lorenz attractors*, DOI
  `10.1007/BF02684770`.

No geometric Lorenz map, flow, branched-manifold attractor, analytic transfer
operator, or structural-stability theorem is constructed here.  This work
freezes a finite symbolic control and the unexpectedly direct
`RS <-> SR` factorization mechanism that makes its presentation invariants
easy.

~~~text
report  Coh_poly/work463-lorenz-symbolic-transfer-control/v1
digest  434ad15c4796cd7f46d9f15591eb227382dff9d9e92b9b8097403b9f5cb03091
~~~

> **Freeze evidence, not ontology.**

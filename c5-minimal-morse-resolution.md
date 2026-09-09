# The minimal `C5` Morse resolution

Status: established at Work 2168.

## 1. Independent Betti computation

The Stanley--Reisner complex for the five diagonal generators is the pentagon
cycle `C5`.  Hochster's formula on every induced subcomplex gives the total
Betti table of `S/I`:

`(beta_0,beta_1,beta_2,beta_3)=(1,5,5,1)`.

The five `beta_1` degrees are the nonedges.  The five `beta_2` degrees are
the three-vertex subsets inducing an edge plus an isolated vertex.  The
unique `beta_3` degree is the full five-cycle, whose reduced `H1` has rank
one.  Consequently the minimal resolution of the ideal `I` has ranks
`(5,5,1)`.

## 2. Exact comparison with the Morse carrier

The eleven critical Taylor cells from Work 2167 have exactly those
multidegrees:

- singleton Taylor cells give the five nonedge degrees;
- the critical pairs give the five disconnected triple degrees;
- the critical triple has full support.

The comparison is multigraded, not only numerical.  Moreover every possible
differential between adjacent critical degrees has strictly positive
monomial degree; no unit entry can remain.  The homogeneous Morse resolution
is therefore minimal.

## 3. Associahedral meaning and boundary

The five first syzygy degrees inherit the pentagonal cyclic organization,
while the top syzygy records the one cycle closing them.  This gives the
associahedral `C5` factorization carrier a concrete minimal algebraic spine.
The chosen critical basis is not canonical: another homogeneous acyclic
matching can produce an isomorphic minimal resolution with different basis
vectors.  Work 2169 retains the chosen contraction as provenance.


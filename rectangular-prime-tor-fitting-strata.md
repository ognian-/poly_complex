# Rectangular prime, Tor, and Fitting strata

Status: established at Work 2204.

Consider the exponent matrix

`B=[[2,0,2],[0,3,3]]`

with primitive syzygy `v=(-1,-1,1)`.  The exact free resolution

`Z --v--> Z^3 --B--> Z^2 -> coker(B) -> 0`

has `coker(B)=Z/6`.  The maximal minors generate the Fitting ideal `(6)`.
After tensoring with `F_p`, `v` remains injective, while `rank(B)` drops from
two to one exactly at `p=2,3`.  At those primes both `H0` and `H1=Tor_1`
have dimension one; at 5 and 7 the complex is acyclic.

The raw kernel of `B mod p` consequently grows from dimension one to two at
the bad primes.  One line is the base-changed integral factorization motion
`v`; the other is precisely the new Tor class.  Thus Smith factor six,
maximal-minor support, factorization-kernel growth, and nonflat residual are
four views of the same prime stratum, with distinct receiver types.

The statement is for this rectangular presentation and its primitive
syzygy.  Fitting support does not by itself reconstruct arbitrary higher Tor
modules or nonnegative factorization feasibility.

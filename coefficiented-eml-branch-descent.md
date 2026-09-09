# Coefficiented EML branch descent

Status: established at Work 2205.

Cover a loop around zero by three cyclic patches.  Integer logarithm branch
transitions form the edge cochain `k=(k01,k12,k20)`.  Changing local branches
by a vertex cochain `a` sends

`k_ij -> k_ij + a_j-a_i`.

Its period `k01+k12+k20` is gauge invariant.  The zero-period example
`(1,-2,1)` is the coboundary of `(0,1,-1)` and admits a global logarithm
branch.  The unit-period example `(0,0,1)` does not.  Thus the branch carrier
is an affine `Z`-local system rather than a discarded choice of principal
value.

For `E(x,y)=exp(x)-log(y)`, a deck shift of `log(y)` changes the output by
`-2*pi*i*k`; raw EML therefore fails scalar descent around the unit-period
loop.  But the derived macro

`E(E(x,y),1)=exp(E(x,y))`

is invariant under that shift.  A non-descending primitive can consequently
sit inside a descending EML network.  This proves descent for the displayed
macro and branch cover, not global branch-free semantics for arbitrary EML
trees.

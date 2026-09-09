# Contraction higher cells for the `C5` resolution

Status: established at Work 2169.

## 1. The contraction is retained

Specialize every Taylor monomial coefficient to one, retaining all incidence
signs.  Cancelling the ten frozen matched pairs in the displayed order gives
explicit matrices

`p:T->M`,  `i:M->T`,  `h:T->T[1]`

satisfying

`p i=id_M`,  `p d_T=d_M p`,  `d_T i=i d_M`,

and

`id_T-i p=d_T h+h d_T`.

All five degreewise identities are checked exactly over `Q`.  The sparse
entries, basis orders, ten unit pivots, and the reduced differentials are in
the evidence artifact; critical cells are not detached from their Taylor
provenance.

## 2. Every gradient proof route

The reversed Morse graph has exactly fifteen directed routes from a critical
cell to one in the next homological degree: ten direct pentagon-boundary
routes and five routes from the top critical cell.  Four top routes pass
through a matched pair and one is direct.  Each route retains its sequence of
Taylor faces, incidence sign, and monomial label quotient.

Summing these route weights reproduces the reduced incidence differential

`Q -> Q^5 -> Q^5`.

Because matched arrows have equal lcm labels, the polynomial weight of any
route from `sigma` to `tau` is its signed incidence coefficient times
`lcm(sigma)/lcm(tau)`.  Hence the same route ledger specifies the exact
multigraded Morse differential, while the rational specialization provides a
direct matrix check of the contraction identities.

## 3. Higher-cell interpretation

The homotopy `h` is a degree-raising comparison cell between `i p` and the
identity.  The ten elementary cancellations are composable higher cells, and
the fifteen gradient paths are retained alternative proof witnesses.  A
minimal carrier is therefore a deformation retract with memory, not a
destructive deletion of the nonminimal resolution.


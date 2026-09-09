# Cox quotient-stack carrier

Status: established at Work 2159.

## 1. Full Cox packet

The projective Cox carrier is not merely its polynomial ring.  It records

`(S, Cl-grading, irrelevant ideal B, open Z=Spec(S)-V(B), grading group G, G-action, quotient [Z/G])`.

For ordinary `P^n`, `S=k[x_0,...,x_n]`, every variable has weight one,
`B=(x_0,...,x_n)`, `Z=A^(n+1)-{0}`, and `G=G_m` acts diagonally.  The
stabilizer of a support pattern is `mu_g`, where `g` is the gcd of the weights
of its nonzero coordinates.  It is trivial for every point of ordinary `P^n`.

Removing the irrelevant open condition would retain the origin, whose
stabilizer is all of `G_m`; that is a different quotient problem.

## 2. Weighted-line control

The same ungraded ring `k[x,y]` supports two different Cox packets.

- Weights `(1,1)` give ordinary `P1`, with trivial stabilizer on all three
  nonempty support strata.
- Weights `(1,2)` give the weighted stack `P(1,2)`.  Its `x`-only and dense
  strata have trivial stabilizer, while the `y`-only point has `mu_2` inertia.

The coarse fan is that of a projective line, but the quotient stacks differ.
Thus neither the polynomial ring nor the coarse polyhedral carrier determines
the grading action or the inertia packet.

## 3. Consequence for the unified complex

Cox generators remain useful polynomial/factorization coordinates, while the
grading, irrelevant open, and support-wise stabilizer are additional typed
cells.  Forgetting those cells is a coarse fold with a measurable residual;
it is not an equivalence of stacky carriers.


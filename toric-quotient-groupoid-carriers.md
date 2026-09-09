# Toric quotient-groupoid carriers

Status: established at Work 2157.

## 1. Stacky fan to action groupoid

For the one-ray stacky fan `beta:Z->Z`, `beta(1)=2`, the diagonalizable
kernel is `mu_2`; its Cox chart is the action groupoid of `mu_2` on `A1` by
`x |-> -x`.  Objects are points of `A1`, arrows are pairs `(g,x)` from `x`
to `g x`, and inertia objects are the pairs with `g x=x`.

The finite symbol model `{0,+,-}` already distinguishes the two strata.
There are two coarse orbits, `{0}` and `{+,-}`.  The origin has stabilizer
`mu_2`; either nonzero symbol has trivial stabilizer.

For the cone with stacky ray matrix

`B=[[1,1],[1,-1]]`,

the lattice cokernel is `Z/2`.  The torus kernel equations are
`t1 t2=1` and `t1/t2=1`, so the kernel is the diagonal `mu_2`, acting on the
Cox chart `A2` by `(-x,-y)`.  The origin has stabilizer `mu_2` and a generic
nonzero point has trivial stabilizer.  This is an explicit quotient-groupoid
realization of the order-two chart associated with the determinant-two cone.

## 2. Typed quotient packet

A toric quotient carrier records

`(N, Sigma, beta, Z_beta, G_beta action, action groupoid, coarse quotient, inertia by stratum)`.

Neither the fan nor the integer cokernel alone contains the arrows of the
action groupoid.  Conversely, the group order alone does not specify its
action.  As a hostile control, the trivial `mu_2` action on `{0,+,-}` has the
same group but three coarse orbits and stabilizer `mu_2` everywhere.

## 3. Authority

The two displayed quotient charts and the finite action groupoids are exact.
They instantiate the stacky-fan interface of Borisov--Chen--Smith.  They do
not assert that every toric lattice quotient is automatically inertia; that
comparison is made only after the kernel action has been constructed.


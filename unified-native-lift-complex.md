# A unified finite native-lift complex

Status: established at Work 2166.

## 1. Kernel--cokernel lift theorem

Let `A:U->V` be a linearized native realization map and let `b in V` be an
addressed target boundary or incidence value.  Define

`L(A)=[U --A--> V]` in chain degrees one and zero.

Then the lift fibre `A^{-1}(b)` is nonempty exactly when the obstruction
`[b]` vanishes in `H0(L(A))=coker A`.  If it is nonempty, any chosen lift
identifies it as an affine torsor over `H1(L(A))=ker A`.  If `A` is
equivariant, both homology groups retain their coefficient representations.

This is the common finite linear mechanism behind the two current native-
lift problems.  It does not identify their source categories or nonlinear
notions of realization.

## 2. Two sharply different instances

- **Work2 source.** `A:0->Q^14`.  The obstruction space is `Q^14`, so every
  named basis boundary fails to lift.  In the free repair `A=I_14`; kernel
  and cokernel vanish, and each boundary has a unique addressed lift.
- **BGP outside arrow.** `A=(1,1):Q^2->Q`.  The cokernel vanishes, so every
  outside value lifts; the kernel is the one-dimensional family of choices.

Thus Work2 is obstruction-rich and choice-free, while the BGP example is
obstruction-free and choice-rich.  The same two-term carrier distinguishes
rather than conflates them.

## 3. Integral and typed guards

Over `Z`, rational solvability is insufficient.  For `A=(2)` and `b=1`, the
rational fibre contains `1/2`, but the integral fibre is empty and the
obstruction is the nonzero class in `coker A=Z/2`.  Smith data, base ring,
address, variance, and isotropy are therefore part of the lift packet.

The theorem is complete for finite linear lift equations.  A zero class in a
linear observer still does not manufacture a lift in the original Work2
polygraph or an ambient BGP reflection functor.


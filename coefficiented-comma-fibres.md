# Coefficiented comma fibres

Status: established at Work 2151.

## 1. Typed carrier

For this finite campaign a **coefficiented comma fibre** is a tuple

`(I_d, q, A, rho, epsilon, Tot)`,

where `I_d=(d downarrow u)` is the addressed comma category, `q` assigns a
cellular degree to each object, `A(sigma)` is a finite chain complex of
modules, `rho_(sigma,tau):A(sigma)->A(tau)` is supplied whenever `tau` is a
codimension-one face of `sigma`, and `epsilon_(sigma,tau)` is its signed
incidence.  The horizontal differential is the block matrix

`partial|A(sigma) = sum_tau epsilon_(sigma,tau) rho_(sigma,tau)`.

Together with the internal differential of `A`, this is totalized only after
the required square-zero/anticommutation identities have been checked.  An
ordinary comma nerve is the special case in which every coefficient is a
rank-one constant complex and every transport is the identity.

The convention above is contravariant on the face-poset arrows and produces
cellular **chains**.  A covariant cellular cosheaf naturally produces the
opposite cochain convention.  They are related by duality only under explicit
finite-projective hypotheses; the words sheaf and cosheaf are not aliases.

## 2. Exact interval laboratory

Let `e` have oriented boundary `b-a`.  With rank-one constant coefficients,

`partial_1 = (-1,1)^T`,

so the coefficiented homology is `(H0,H1)=(Q,0)`.  With rank-two coefficients,
identity transport at `a`, and coordinate-swap transport at `b`, the boundary
has rank two and homology `(Q^2,0)`.  Transport has changed while the expected
contractibility statement survives.

A hostile diagram gives the same rank-one module to `a,b,e` but uses zero
attachment maps.  Its homology is `(Q^2,Q)`.  Thus the objectwise coefficient
modules, the underlying nerve, and all stalk ranks agree with the constant
case while total homology does not.  The attachment maps are indispensable.

## 3. Finite proposition

For a finite graded comma category with finite-dimensional coefficient
complexes, the displayed block formula defines a chain carrier exactly when
the signed two-step composites cancel.  Constant rank-one coefficients
recover the ordinary cellular/nerve boundary.  The forgetful map that keeps
only `I_d`, or even `I_d` plus coefficient ranks, is nonconservative: the
constant and zero-attachment interval diagrams are a witness.

This proposition is a finite algebraic statement.  It does not identify the
carrier with a geometric fibre until a realization comparison has been
supplied.


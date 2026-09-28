# Theory306 — the metric constraints really compile to EML

The three native marked-ruler constraint polynomials are now compiled using
the existing strict-real Work127 A,N,M_opt,R macro expansions. Every macro
is expanded to E(a,b)=exp(a)-log(b), the constant1, and the inputs X,Y,t;
hash-consing yields one addressed DAG with942 nodes, including938 E gates.
Copying means shared addresses, not a new numerical primitive. Rational
constants are built from1; reciprocals are applied only to positive integer
denominators. No polynomial evaluator is substituted at E nodes.

At each gate the exact evaluator transports value, gradient and Hessian:

    g=exp(a)ga-gb/b,
    H=exp(a)(Ha+ga ga^t)-Hb/b+gb gb^t/b^2.

Every right input must be proved strictly positive. The native stop (1,0,1)
passes every gate and gives exactly the independently differentiated three
polynomials' values, Jacobian and Hessians. An additional negative-input
addition fixture exercises the safe real macros. The domain
argument is the actual safe macro construction: exp is positive,
exp(x)-x>=1, each helper subtraction logs only its positive first argument,
and the reciprocal macro receives a positive denominator.

An initial use of unrestricted symbolic simplify produced an unrecognized
positive right input after splitting transcendental powers across negative
factors. That run failed closed and supplied no accepted receipt. The accepted
evaluator uses arithmetic expansion/cancellation without power-base, exponent
or logarithm splitting. Branch-erased E(1,X) at X<0 is rejected. No approximate
sample certifies a branch or an identity.

This completes a native EML jet attachment, not a numerically stable way to
execute the huge exp/log intermediates. It neither selects an implicit root
nor produces a marked-ruler motion. The polynomial comparison is an independent
local check; the global real domain comes from the guarded macro proof, not
from one point's successful values. A separate mixed-product jet evaluation
at (-1,2,0) became prohibitively expensive in exact symbolic expansion and
was interrupted without a result; it is not counted as a pass or a
counterexample. General-purpose efficient EML evaluation remains debt.
The later reciprocal/root/analytic
extensions retain their own domain obligations. No EML completeness claim
for arbitrary special functions or geometric constructions is added.

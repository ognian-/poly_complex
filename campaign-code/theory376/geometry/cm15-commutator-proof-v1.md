# CM15 local phase annihilation by explicit commutators

This advisory result concerns the actual local compact congruence groups and
the already supplied two finite Schwartz inputs. It does not construct the
same-surface rational H1 maps or a nonzero ordered period.

Let E=Q(zeta15), t=zeta15+zeta15^−1, H=diag(2,2,3−2t), and use the actual
OE lattice. Put

    L={X in Mat3(OE): X*H+HX=0, Tr_E(X)=0}.

Here Tr_E(X) means the matrix trace as an E-valued element, not its rational
field trace. The integral kernel of these exact linear equations is saturated
of rank32. The computation writes its 72 by32 integral basis matrix, all496
brackets, and an integral right-inverse certificate

    B R = 10 I32.

The Smith entries of B are 28 ones, three twos and one ten. Thus
10L lies in the integral span of [L,L]. This retains ramified primes and the
actual nonunimodular Hermitian lattice; it is not a split SL3 substitution.

## An explicit local commutator inclusion

For a rational prime p set L_p=L tensor Z_p and c=v_p(10). Let U_n be the
subgroup of SU(H)(E tensor Q_p) congruent to I modulo p^n OE. For n≥2,
matrix logarithm and exponential identify U_n with p^n L_p. Indeed their
integral power series converge, log(g)*=−H log(g) H^−1 follows from the
unitary identity, and trace(log(g))=log(det(g))=0. Conversely exponentiation
of the Lie constraints gives the unitary identity and determinant one.
This argument works over every product of ramified local field factors since
it uses the rational-prime p-adic matrix norm on OE tensor Z_p.

Choose the integral basis X_i in the receipt. Use a fixed order of all496
pairs i<j and define, for t in Z_p^496,

    F(t)=p^(−2n) log product_(i<j)
             [exp(p^n X_i), exp(p^n t_ij X_j)].

For the commutator convention ABA^−1B^−1, expansion starts with B t.
Write F(t)=B t+E(t). All coefficients of E are divisible by p^(n−2), and
E(0)=0. One direct denominator bound suffices: a degree-r coefficient in
the products of exponential series and the logarithm has p-adic denominator
valuation at most r−1. Each omitted commutator term has total degree r≥3
in p^n, so after division by p^(2n) its valuation is at least n−2.
The same bound proves restricted convergence and the corresponding Lipschitz
estimate on Z_p^496. No division by a residue-field unit is silently assumed
at p=2.

Let C=R/10, so B C=I and C has denominator valuation at most c. For any
y in p^(c+2) Z_p^32, solve

    t = C y − C E(t).

The right side maps Z_p^496 into itself and is a strict contraction whenever
n≥c+4, since its error Lipschitz constant is at most p^(−(n−2−c)). The
complete p-adic metric gives a solution t. Then F(t)=y. Consequently

    U_(2n+c+2) is contained in [U_n,U_n],  n≥c+4.

There are finitely496 actual commutators in this construction. The parameters
are p-adic limits, but each limit is an actual parameter in U_n; this proves
containment in the abstract commutator subgroup itself, not only its closure.
The +2 in the output level is a deliberately conservative bound.

## Why the splitting ratio is a local character

The source at 04-theta.tex lines540–691 imports local unitary circle-extension
splittings, whose product gives the honest smooth finite-adelic action. Its
local maps are defined on the actual local SU groups; this is stronger than
an action only on rational arithmetic points.

At the earlier numerical matrix depth, the symplectic image of U_n in each
of the two rational Schrödinger charts preserves the line of its standard
characteristic Schwartz input. This is exactly the previous local standard-
theta-lift input, including level8 at2 and the odd-prime integral normalization.
In the same Schrödinger circle extension, choose the unique scalar multiple
of each projective operator that fixes this nonzero vector. Because two
operators fixing that vector have a product fixing it, these normalized
operators form a genuine local homomorphism. This specifies its cocycle
normalization without choosing unrelated abstract projective sections.

The source local unitary lift and this genuine normalized lift project to
the same symplectic action and implement the same action on the Heisenberg
representation. Their quotient is therefore a scalar by irreducibility.
Both lifts being homomorphisms in the same operator circle extension, that
scalar is a continuous character chi_i:U_n→U(1). Smoothness is inherited
from the source action and the fixed-vector normalization. Each chi_i is
trivial on [U_n,U_n], independently of its unknown values or conductor.
Thus the displayed subgroup U_(2n+c+2) fixes both actual inputs under the
source action. A choice of a bare metaplectic sign cannot invalidate this
argument: the fixing-vector section and the actual source section were both
specified as genuine local circle lifts.

The local-lift and standard-Schwartz-line assertions remain explicit classical
Weil-representation imports, inherited from the pinned source and prior matrix
receipt. The Lie and commutator steps are independently reconstructed here.

## Explicit finite bad-prime bound, and the global guard

The prior sufficient OE matrix level is
12869712000000=2^10·3^3·5^6·31^3. The calculation includes primes dividing
that level, 10, disc(E), det(H)'s field norm, and2,3. It obtains exactly
2,3,5,31. Choose the following depths:

| p | c | initial n | safe output 2n+c+2 |
|---|---|---|---|
| 2 | 1 | 10 | 23 |
| 3 | 0 | 4 | 10 |
| 5 | 1 | 6 | 15 |
| 31 | 0 | 4 | 10 |

The corresponding sufficient finite-bad-prime integer is

    M = 2^23·3^10·5^15·31^10
      = 12389947063789905471744000000000000000.

This proves a sufficient local phase-annihilating depth at all four listed
rational primes, including every ramified and 2-adic factor. It does not
compute the minimal conductor or individual local phase values.

To assert that this same M is a full adelic principal Weil level, one must
also verify that the actual standard compact groups at every p outside this
set have trivial ratio characters for both charts. The expected route uses
the unramified unimodular special unitary model: its finite SL3/SU3 quotient
is perfect and its adjoint congruence quotients have zero coinvariants when
p>3. That reduces any smooth character to the trivial character. The split
SL3 part is already in the pinned source; the nonsplit compact model and
its exact normalization require a separate receiver-local verification.

An additional primary search found Steinberg's original lecture notes, but
this packet does not promote a global good-prime assertion from a bibliographic
match. Accordingly the numerical M remains a candidate full global level,
with a proved finite-bad-prime local conclusion and the stated good-prime
guard. This local result is already a strict advance over an unspecified
2-adic/nonsplit conductor. None of the twelve exceptional CH2 targets, the
index-five gluer, or the same-surface H1/period producer is supplied.

# A signed rank-seven finite UCP producer with the literal Gamma clock

This is a receiver-local advisory proof for root adjudication. It extends the
accepted signed coefficient question; it does not change any authoritative
atlas, native checker, or standing-client gate. The construction is on a newly
declared complex matrix algebra. The integral signed lattice itself was not a
unital CP algebra. The actual operators and arithmetic are retained in
`exact-operators-and-twirls-v1.json`; `exact-receipt-v1.json` records the checks.

## 1. Actual finite coefficient system, independently reconstructed

Let G = SL3(F2) = GL3(F2), V = F2^3 minus {0}, and K be the stabilizer of e1.
There are seven vectors in V. For h in K the lower 2-by-2 block is invertible
and permutes the three nonzero vectors of F2^2. Its permutation sign is the
character chi(h) in {+1,-1}. This character is multiplicative because the
lower blocks multiply. Choose r_v in G with r_v e1 = v. The independent
constructor takes the lexicographically first completing pair of standard
columns; all seven resulting representatives equal the reductions of the
actual integral representatives in the prior coefficient receipt.

Define

    a(g,v) = r_(gv)^(-1) g r_v in K,
    rho(g)e_v = chi(a(g,v)) e_(gv).

The exact identity

    a(gh,v) = a(g,hv) a(h,v)

proves rho(gh) = rho(g)rho(h). Each rho(g) is a signed permutation matrix,
so rho(g)^*rho(g) = I. Extending the integral seven-dimensional coefficient
module to C gives the genuine unitary representation Ind_K^G(chi).

The constructor independently enumerates all 2^9 binary 3-by-3 matrices and
filters determinant one, obtaining exactly 168 elements. It retains each
matrix, inverse, Schreier matrix, actual 7-by-7 signed and unsigned operator,
and the complete Cayley table. It checks all 28,224 full operator products
for each carrier and all 197,568 Schreier products, rather than assuming a
generator list enumerates the group. All 168 operators pass exact unitarity.
The finite signed operators are distinct, and only the identity acts as I.

The signed character values have exact multiplicities

| trace rho(g) | -1 | 0 | 1 | 7 |
| --- | ---: | ---: | ---: | ---: |
| number of elements | 63 | 48 | 56 | 1 |

Thus (1/168) sum_g |trace rho(g)|^2 = 1. The irreducibility conclusion below
also follows directly from the matrix-unit certificate; no induced-character
theorem from a different stabilizer or arithmetic field is imported.

## 2. All 49 actual matrix units determine the fixed algebra

For every pair i,j the constructor forms E_ij and performs the actual integer
matrix products rho(g) E_ij rho(g)^T. The retained sum is

    sum_g rho(g) E_ij rho(g)^* = 24 delta_(ij) I_7.

Consequently, by complex linearity, the actual averaging map is

    E(X) = (1/168) sum_g rho(g) X rho(g)^*
         = (Tr(X)/7) I_7.

In particular the fixed algebra is C I_7 and the commutant is scalar. Indeed
the group average fixes precisely the operators fixed under every conjugacy
action: one implication is termwise; for the other, conjugating the average
permutes its 168 summands. If a proper nonzero complex invariant subspace
existed, its orthogonal projector would commute with all the unitaries and
would be fixed by E. A scalar orthogonal projector is either 0 or I, a
contradiction. This supplies a direct proof of complex irreducibility.

Take A = M7(C), with normalized faithful trace tau7 = Tr/7. Every summand
Ad_rho(g) is a unital *-automorphism and completely positive. Their convex
average E is normal UCP, trace preserving, faithful, and idempotent, with
range C I_7. It satisfies the scalar bimodule identity and is therefore the
actual conditional expectation onto that range. The same statements amplify
to Id_R tensor E for any von Neumann algebra R. This amplification is the
normal partial normalized matrix trace, with range R tensor C I_7.

The construction is an End_C receiver for the signed representation. It
does not convert the original rank-seven integral module, or a signed
linear operator on it, into a positive unital algebra by assertion.

## 3. The unsigned carrier is an exact hostile reference control

Retain the same group, vectors, representatives and permutation destinations,
but set all coefficient signs to +1. Its character multiplicities are

| trace rho0(g) | 0 | 1 | 3 | 7 |
| --- | ---: | ---: | ---: | ---: |
| number of elements | 48 | 98 | 21 | 1 |

The squared character norm is 2, and its inner product with the signed
character is 0. Let J be the all-ones 7-by-7 matrix and P = J/7. The exact
matrix-unit sums give

    E0(E_ii) = I_7/7,
    E0(E_ij) = (J-I_7)/42  for i != j.

Equivalently

    E0(X) = Tr(PX) P + [Tr((I-P)X)/6] (I-P).

It fixes P, while signed E(P) = I_7/7. Its fixed algebra is span{P,I-P},
and the vector representation splits into the constant line and its
six-dimensional irreducible orthogonal complement. The latter assertion
follows from the same projector argument restricted to that complement,
since E0's displayed range is two-dimensional. The unsigned averaging map
is itself a valid UCP expectation, but it has a different retained marginal.
For a concrete entropy failure at the wrong reference, the pure vector
state with density P is invariant under its semigroup and has relative
entropy log(7) to I_7/7. It cannot satisfy a strict positive-rate entropy
contraction toward the signed scalar reference. Relative contraction toward
its own E0 marginal is a different, valid projection-semigroup statement.

## 4. Exact projection generator and original Gamma multiplier

On L2(A,tau7), E is the orthogonal projection onto the scalar line. Thus

    H = Id - E

is a bounded nonnegative self-adjoint projection: it is zero on that line
and one on the 48-dimensional traceless space. Its actual heat semigroup is

    P_t = exp(-tH) = E + exp(-t)(Id-E)
        = exp(-t) Id + [1-exp(-t)] E.

This is a normal UCP semigroup on the declared algebra, not just a formal
Hilbert-space multiplier. All ancilla amplifications remain UCP. Its fixed
algebra for positive time is precisely C I_7.

Use the original literal Gamma clock, pinned before construction from
`campaign-code/theory369/analytic/proof-v1.md`:

    Psi(lambda) = (1/2) integral_0^infinity
                       exp(-x) log(1 + 3 lambda/(4 x^2)) dx,
    q_u(lambda) = exp[-u Psi(lambda)].

The already admitted positive probability clock mu_u has Laplace transform
q_u. That positive-clock theorem is an inherited input, not re-proved by
these finite matrix checks. Psi(0) = 0, and c = Psi(1) is strictly positive
and finite. Positivity is immediate from the integrand. Near zero the
logarithm is bounded by a constant plus 2|log x|; at infinity it is bounded
by 3/(4x^2), establishing finiteness. No first moment of mu_u is needed.

Since the actual spectrum of H is {0,1}, the spectral calculus is exact:

    Psi(H) = c (Id-E),
    Q_u = integral P_t mu_u(dt)
        = E + q_u(1)(Id-E)
        = exp(-u c) Id + [1-exp(-u c)] E.

The integration here only integrates the bounded scalar coefficient exp(-t)
in the two-dimensional linear span of Id and E; there is no convergence or
unbounded-domain issue hidden in an amplification. Q_u is normal UCP,
tau7-preserving, and Q_(u+v) = Q_u Q_v. Its actual generator is c(Id-E).
The exact script additionally verifies projection/composition identities on
all 49 basis units for four rational mixture coefficients and all their
pairwise products. These finite rational checks are controls of the algebraic
identity, not numerical evaluations of the transcendental constant c.

## 5. Complete relative-entropy contraction with the actual marginal

Let R be any ancillary von Neumann algebra and let omega be a normal state
on R tensor M7(C). Put E_R = Id_R tensor E and

    theta = omega composed with E_R,
    a = exp(-u c).

The exact displayed channel identity gives

    omega composed with (Id_R tensor Q_u)
       = a omega + (1-a) theta,
    [omega composed with (Id_R tensor Q_u)] composed with E_R = theta.

Import the joint convexity and nonnegativity of Araki relative entropy for
normal von Neumann algebra states as an explicit foundation. For finite
matrix ancillas this is the usual Umegaki joint convexity. Apply it to the
pairs (omega,theta) and (theta,theta), with coefficients a and 1-a:

    D_Araki(omega composed with (Id_R tensor Q_u) || theta)
       <= a D_Araki(omega || theta) + (1-a) D_Araki(theta || theta)
       = exp[-u Psi(1)] D_Araki(omega || omega composed with E_R).

This is the same coefficient for every ancillary R, and retains the actual
input-dependent E_R marginal. It is a complete relative-entropy contraction
for this declared finite receiver. An infinite initial entropy gives only
the corresponding extended inequality; no singular-state statement is
asserted. The argument does not use an entropy factorization, HC/JS/AT
theorem, an optimal original81 constant, or source-specific tensor systems.

For a numerical-free positive finite witness, at finite ancilla dimension
one may use any density omega and its partial trace marginal theta. The
entire channel is the exact convex mixture above. The group enumeration
proves the receiver and marginal; the imported entropy foundation proves
the inequality. The computational receipt is not a kernel-checked formal
proof of Araki joint convexity or of the inherited clock construction.

## 6. Quotient and authority guards

The integral representation supplied by the earlier coefficient packet
reduces through SL3(Z) -> SL3(F2). Its formula agrees with these finite
operators: reduce each actual r_(gv)^(-1) g r_v, then take the lower-block
permutation sign. In particular every element of Gamma(2) acts trivially.
For example E12(2) is a nonidentity determinant-one integral matrix with
identity reduction. This is a finite-quotient receiver and cannot support
a claim of faithful integral SL3(Z) dynamics. The finite representation is
faithful, as its 168 actual operators are distinct.

The declared coefficient and scalar extension, M7(C) algebra, normalized
trace, scalar expectation, projection heat generator, and literal Gamma
clock form an actual cross-line producer. They connect the nonextendable
signed lattice/finite induction lead with an independently constructed CP
receiver and the original clock. They do not provide a CP algebra map from
the integral lattice, a map from the original81 algebra or the full
F570-times-Z3 von Neumann receiver, a building/boundary/scaled-ray hard
certificate, a native standing-client state/generator binding, or an
infinite-tower/solid tensor bridge. All those parents remain open.

## 7. Source feedback and reopening

The supplementary question/proposal/probe chain was frozen before finite
enumeration, but the target design came from the accepted parent proposal.
It is not a first-origin search success. Three public corpus searches retain
their full bounded lexical pools and source version pins in
`source-before-construction-receipt-v1.json` and compressed query artifacts.
Primary-source ranges and applicability feedback are in
`source-guard-feedback-before-construction-v1.json`.

The conditional-entropy source 2609.20753 supplies useful finite-matrix
reference/ancilla guards; the arbitrary von Neumann ancilla result above
instead uses the explicitly imported Araki foundation. Source 2609.15497
motivates exact commutant certificates, but its infinite-order/density
hypotheses do not transfer to this finite group. Source 2609.17319's
induced-character theorem has a different stabilizer/central-character
input; exhaustive actual operators replace a spurious theorem application.
The subordinate-clock search results likewise do not replace the original
literal clock. Source proximity and mechanism rank make no promotion.

The useful next question is a declared CP correspondence between this
finite coefficient receiver and a standing actual algebra, with explicit
unit/state/expectation/generator and finite-quotient guards. Another question
is whether retaining a less-trivial coefficient action permits a genuinely
nonscalar fixed algebra. Neither is answered by the present scalar twirl.
Root alone may promote the local construction. Automatic promotions = 0;
native checker calls = 0; standing benchmark closure = 0.

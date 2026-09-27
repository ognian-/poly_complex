# Theory288 independent review of the new native differential quotient

Reviewer: Hodge attacker, reassigned for cross-review. Baseline
`d1f3f9f7a3e9fc6a0ce5845c44e198d4af49c250`; advisory;
`automatic_promotions=0`. This supplements the explicit reconstruction of
(16)/(18) in `theory288-review-spectral.md`. It evaluates the newly appended
Section10 rather than treating the earlier unresolved conormal status as
fixed ontology.

Verdict: the actual native quotient and nonvanishing argument reconstruct.
They prove I!=I^2, nonzero ordinary algebraic Tor_1^A(H,H), and nonsplit
left AND right augmentation self-extensions. The new witness is not the
old specified Theory286 commutator; its class remains undecided by this
quotient. No claim about solid/completed module categories is warranted.

## 1. Cocycle and actual-ring multiplicativity

For `M=Omega_(H/T) tensor_H Omega_(H/L)`, the H-bimodule is central, but
`beta(x,y)=d_T(x) tensor d_L(y)` is not symmetric. Expanding both Leibniz
rules gives the cocycle equality

    beta(x,y)z+beta(xy,z)=x beta(y,z)+beta(x,yz).

It is exactly the associativity condition for the displayed square-zero
extension. No second derivatives occur, so commuting the two derivations
is neither assumed nor required. The first/second annihilation rules for
T and L agree with the native ordering, not its opposite.

Most importantly the author checks the ACTUAL normal product, not only a
proposed abstract relation presentation. For native pure tensors
`ell Psi(u)` and `m Psi(v)`, split `um=b+a`, b in L,a in T. Their product
is `ell b Psi(v)+ell Psi(av)`. Its second component under rho expands as

    d_T(ell b) tensor d_L(v)+d_T(ell) tensor d_L(av).

The identities `d_T(b)=u d_T(m)` and `d_L(a)=m d_L(u)` follow by
differentiating the ACTUAL equality um=b+a, since the opposite subfield
is killed in each case. Substitution yields the three terms in (26).
Direct multiplication of rho(ell Psi(u)) and rho(m Psi(v)) yields those
same three terms: the final cross term is
`d_T(ell u) tensor d_L(mv)=um d_T(ell) tensor d_L(v)`.

Therefore rho is a genuine unital F-algebra homomorphism out of native A.
It is F-balanced because F belongs to both L and T. For x in H, its
additive split in L+T shows rho(Psi(x))=(x,0); no claim that Psi(H) was
already a subalgebra is used.

On I, rho lands in M and kills I^2. The image of kappa(ell,u) is the
displayed differential pure tensor. Since H=L+T, the first differential
space is H-spanned by d_T(L), and the second by d_L(T). Multiplication of
a preimage by Psi(lambda) supplies any H coefficient, proving surjectivity
onto M. Thus both A->D and I/I^2->M are actual surjections. Centrality is
asserted only after this quotient and does not erase the unequal actions
in (18).

## 2. Independently validate both nonzero differential factors

The new h_star is exactly the inherited one-prime series
`sum pi^(-j^2)t^j`, pi=1-omega, belonging to the current T. Its coefficients
have valuation -2j^2. The necessary Theory285 affine-bound proof was read:
clearing a separable polynomial over L, truncating at an order greater than
the derivative order, and recursively solving the residual equation gives
an affine lower coefficient-valuation bound for every element algebraic
over L. Its hypotheses hold here. Hence h_star is transcendental over L.

The other witness is a CHOSEN constant tau in Q2 transcendental over the
countable number field Q(omega); uncountability supplies existence, not a
numerically specified 2-adic. It lies in L. Every element of T expands in
Q(omega)((t)), including fractions. In a hypothetical nonzero polynomial
over T vanishing at tau, take the least Laurent index where some polynomial
coefficient is nonzero. The coefficient equation is a NONZERO polynomial
over Q(omega) annihilating tau, contradiction. Thus tau is transcendental
over T as required. Merely arguing from tau not in F would be insufficient;
the actual proof correctly establishes transcendence over T.

In characteristic zero, extend a transcendental element to a transcendence
basis and extend the coordinate derivation through the remaining separable
algebraic extension. This gives a derivation taking the element to 1 and
certifies its nonzero universal differential. Both factors of
`d_T(tau) tensor d_L(h_star)` are therefore nonzero H-vectors. Their tensor
is nonzero over the FIELD H. No completion or infinite tensor product is
being used.

With kappa's sign convention, the new actual commutator
`c_star=[Psi(h_star),tau]` maps to the NEGATIVE of this tensor. Consequently
it is not in I^2. Its regularity follows from the inherited non-scalar
commutator theorem, but regularity alone is not the nonvanishing argument
for the conormal. The differential quotient is genuinely new information.

## 3. Old witness, variance, and nonsplit self-extensions

The old specified Theory286 s is a root of `z^2-hz+n` over T. Characteristic
zero makes it separable algebraic over T, so d_T(s)=0. Therefore this
particular quotient kills the OLD c. That does not prove old c belongs to
I^2, since the quotient need not be injective. The text retains exactly
this distinction and does not replace the named residual with the new one.

The standard ordinary augmentation sequence identifies
`Tor_1^A(H,H)=I/I^2` with its H-bimodule structure; hence its nonvanishing
follows. Choosing differential linear functionals gives the central scalar
square-zero target D_1. Both coordinate derivations exist as above and need
not commute. Its multiplication uses the same valid cocycle, and c_star
maps to -epsilon.

For a LEFT-module section of D_1->H, the image of 1 would be (1,b). Left
action by c_star on that lift is -epsilon, while c_star acts by zero on
the quotient. This contradicts left linearity. Right multiplication gives
the same contradiction to a RIGHT-module section. The kernel H epsilon
has the expected augmentation action on either side, so these are actual
nonsplit extensions of H by H in the two ordinary module categories.
They are not merely extensions of B_n or modules over a surrogate algebra.

## 4. Exact companions and authority

The newly added controls were inspected. The noncommuting-derivation
example `D=partial_x`, `E=x partial_y` indeed has [D,E](y)=1 and tests the
cocycle without smuggling in commutativity. The normal-product polynomial
control retains `D(b)=uD(m)` and `E(a)=mE(u)` and checks (26). The earlier
five-split control preserves the native product presentation used to show
W lies in the differential kernel.

The three selected test groups (cocycle, actual normal-product differential
quotient, and five split choices) were run with the audited absolute Python
runtime. They check 343 finite cocycle/associativity cases and 3125 split
shifts, not the transcendence of tau or h_star. The latter remains the
written mathematical proof just reconstructed. All three groups passed.

Reviewed `theory288-solid.md` digest:
`e6c890df12584e2b197df483a953e54ec8ed33a57d624bbe4e2a8279dc6c4693`.
Reviewed companion `apoly/theory288_solid.py` digest:
`fa8346159b11c8f3749b49318c5fa137537ed96250347540e1582d7e58f4d500`.

Remaining limits are essential: no determination of the whole conormal,
no automatic equality with its central differential quotient, no decision
for old c, no strictness theorem for every I^n, no domain/unit classification,
and no solid or completed derived-category transport.

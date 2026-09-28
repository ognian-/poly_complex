# Theory306 — independent rational-prefix and ordered-swap review

Advisory review by the fresh blind/corpus agent, after its blind packet was
frozen. Baseline: `7167b0488ef73250facf822c724368dd04055ffe`.
`automatic_promotions=0`. This review changes no implementation, native
theorem, atlas, grammar, benchmark obligation, or frozen earlier packet.
The author of this review did not author either reviewed lane. No external
source or corpus mirror was needed for this bounded internal review.

## Verdict and executed evidence

No blocking mathematical or implementation issue was found in the stated
scope. The rational service executes a genuine bounded subset of the
inherited actual separate-univariate localization; the ordered service
retains the full integral ambiguity and uses an actual group involution.
Neither finite computation establishes the broader native realization or
cohomology comparison on its own.

All 17 existing tests pass: nine rational-prefix and eight ordered-swap
tests, in 0.742 seconds on the audited `apoly-audit4` interpreter through
`glibc-local-run`, with bytecode disabled. Command:

```sh
env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex:/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest apoly.test_theory306_native apoly.test_theory306_ordered -v
```

Additional independent exact probes passed:

- Both inverse orders and the full inverse differential identity for
  coefficient lists `[3]`, `[0,1]`, `[2,-1,0,1]`, `[1,1,1,1,1]`, and
  `["1/3","-2/5",0,0,"7/11"]`, at precision five.
- A full Leibniz identity with both factors in odd prefix degree,
  `f=u(X0-X1)/((X0²+1)(X1+2))` and
  `g=(X0+1)/(u(X1²+2))`, retaining degrees two and four. Every final
  denominator passed the separate-prefix guard.
- Degree-five input, an over-budget rational coefficient, and a boolean
  polynomial coefficient were rejected.
- The dilation is a homomorphism as an all-variable polynomial identity;
  `sigma*S=R` is strict; S vanishes when either argument is the identity.
- The four integral period rows in order `(R,S,AT,BT)` have determinant
  exactly `-1`, not merely rational rank four.
- Both frozen JSON receipts equal freshly recomputed receipt objects.

These probes were read-only executions. They are extra finite controls,
not universal proofs by sampling.

## 1. Rational-prefix derivation: independent reconstruction

The named degree-n module is a localization of independent prefix variables,
not a claim that the native C commutes past e. On a separated word

    a(u) f0(C) e f1(C) ... e fn(C),

moving a right factor's coefficient through n copies of e sends `u` to
`(-1)^n u`. Concatenation also identifies just the common endpoint. This
gives exactly `concatenate`, including the coefficient parity. Because a
derivative insertion adds two e letters, it preserves parity; this is
necessary for compatibility with multiplication and the u relation.

Replacing the e after slot i by `-u C e` moves that u across i preceding
copies of e. Its contribution is therefore

    -(-1)^i u Xi f.

Summing i=0,...,n-1 gives the code's unchanged-e-count term. There is no
extra right endpoint contribution from an e that does not exist.

For an arbitrary positive integer m, the ordinary noncommutative Leibniz
rule gives

    [s,C^m] = -u^-1 sum_(l=0)^(m-1) C^l e² C^(m-1-l).

Thus its prefix coefficient is `-u^-1 (x^m-y^m)/(x-y)` for every m, not just
the tested degrees. For any polynomial q, linearity gives the polynomial
divided difference. For a nonzero q whose inverse exists in the stated
receiver, the two-sided inverse rule gives

    [s,q(C)^-1] = -q(C)^-1 [s,q(C)] q(C)^-1.

Consequently the same divided-difference formula holds for rational P/Q.
At slot i, crossing the preceding i copies of e changes the initial
`-u^-1` to `-(-1)^i/u`; two inserted e letters shift exactly the later old
prefixes by two. This reconstructs the remapping and sign in `derivative`.
Linearity and products extend it from separated tensors to arbitrary
elements of this separate localization.

The putative mixed denominator cancels algebraically: for

    (P(x)Q(y)-P(y)Q(x)) / ((x-y)Q(x)Q(y)),

the numerator vanishes on x=y and is polynomially divisible by x-y.
All remaining denominators are separately univariate. This is a
general-degree argument; the callable literal grammar independently caps
each entered polynomial degree at four. The final factor check is a useful
executable guard, not the reason the cancellation theorem holds.

The Ore binomial law in `multiply` is the usual repeated Leibniz identity
for right-normal s powers. Its derivative never lowers the e count, so
truncation at e-count p is a quotient operation and discarding high-count
terms early is legitimate. In particular, the implementation does not
accidentally discard an intermediate term that can later return below p.

The displayed `(C²+1)^-1` curvature has the correct positive numerator
`X0+X2`, denominator `u(X0²+1)(X2²+1)`, and e-count two. It cannot be replaced
by a commutative derivative evaluated at a single C. This coefficient is
nonzero independently of any unsupported nonzero oracle for the whole E:
u is a unit and X0,X2 are the independent native prefix coordinates supplied
by the inherited theorem.

### Native realization and finite-matrix boundary

Theory305's unit-lifting argument constructs the inverse inside the actual
ordinary completion because q(b) is nonzero; it does not assert that the
inverse lies in the uncompleted A. Its faithful presentation clears finitely
many separate denominators and invokes the inherited prefix injection. The
necessary Theory301 injection uses an all-dimension family of actual
independent-shift receivers and an infinite-field density argument, not a
single matrix example. I read that proof's injection step and Theory305's
localization argument as dependencies of this review.

The present six matrix comparisons are at one five-by-five receiver with
precision three. They do not separate arbitrary words or detect all
precision-four/five terms. The docs explicitly avoid that inference; the
written inherited theorem is indispensable. The coefficient implementation
also treats u symbolically and is only a Laurent-Q[u] shadow. It is not a
decision procedure for equality or nonzero in E. No conclusion about the
full A, mixed-prefix inverses, s/e inverses, or solid completion follows.

The public packet parser actually enforces the declared field names,
precision, term/word budgets, token sorts, rational literal bounds, and
separate polynomial syntax. Polynomial lists are canonical: their final
coefficient must be nonzero, so `[1,0]` rejects although `[1]` is accepted.
This syntactic convention does not exclude a mathematical polynomial.
Internal algebra helpers are not independent unrestricted input services.

## 2. Ordered Heisenberg lane: full integral argument

For `sigma(x,y,z,t)=(y,x,xy-z,t)`, expansion of the central coordinate in
the group law gives `sigma(gh)=sigma(g)sigma(h)`; applying sigma twice gives
the identity. The coordinate correction `xy-z` is essential. It follows
that pullback is an invertible strict map of normalized integral group
cochains with their ordered cup product, before any CE comparison.

Pulling back the entire old defining system gives

    sigma*A=B, sigma*B=A, sigma*C=D, sigma*U=V,
    delta D=BA, delta V=BB,
    sigma*R=BD+VA=S.

Here `U=-binom(x,2)` and `V=-binom(y,2)` are integer-valued even at negative
coordinates. The Leibniz signs give `delta(BD)=-BBA` and
`delta(VA)=BBA`. Thus the omitted-primitive hostile control is a real
nonzero defect. Since sigma is an involution, `sigma*S=R` follows strictly,
not merely up to a coboundary.

The four commuting-generator pairs really define integral bar cycles:
the two product terms in the bar boundary cancel only because the pair
commutes. Their period matrix for `(R,S,AT,BT)` is

    diag(-1,1,1,1).

This numerical matrix alone would not prove that all H² is detected.
The integral Gysin argument supplies the missing exhaustion: the
Heisenberg nilmanifold is a circle bundle over T² with primitive Euler
class. In its Gysin sequence the map
`H^0(T²,Z) -> H^2(T²,Z)` is an isomorphism. Therefore H¹ of the total space
is Z², and integration over the fibre identifies its H² with
`H^1(T²,Z)=Z²`. The inverse images of the two base circles are precisely
the two central-horizontal detecting tori, up to their stated orientations.
Integral Kunneth with the additional circle contributes the other two
free generators. There is no hidden torsion or additional H² summand.
The determinant calculation hence proves an integral basis, not only
independence over Q.

The full H¹ is `Z A + Z B + Z T`, by abelianization. For fixed degree-one
representatives, changing either defining primitive changes R by exactly
`A H¹ + H¹ B`; analogously S changes by `B H¹ + H¹ A`. The squares and AB,
BA are exact by the exhibited binomial and central-coordinate primitives.
The remaining ambiguity in either case is exactly `Z[AT]+Z[BT]`;
graded commutativity changes the signs of TA and TB but not this subgroup.
One can verify that sign without assuming strict commutativity:
`delta(ty)=-(TB+BT)` and `delta(tx)=-(TA+AT)`.

Thus the period matrix proves the ambiguity is primitive, and R,S give an
integral basis modulo it. No nonzero integer combination of their quotient
classes vanishes. In particular both full affine Massey sets exclude zero.
On the Heisenberg factor alone the ambiguity is zero. These statements
retain the entire defining-system freedom, not only the selected cocycles.

Invertibility matters for the equality of full Massey sets: sigma maps all
defining systems forward, and its inverse maps all systems back. This proves
equality rather than the usual one-sided naturality inclusion. An arbitrary
noninvertible dilation does not inherit that equality claim.

For the actual group homomorphism
`phi_(p,q,r)=(px,qy,pqz,rt)`, signed integer p,q,r are allowed, including
zero. Its square with sigma commutes before cohomology. More explicitly,

    phi*D=pq D,
    phi*V=q² V+(q-q²)B/2,
    phi*S-pq² S=delta(p(q-q²)D/2).

The last coefficient is integral. This independently reconstructs the
documented correction and explains why dilation naturality of the selected
representative is not strict. The strict swap and corrected dilation
claims are not conflated. No holomorphicity, strict CE-to-ordered DGA map,
all-higher-operation comparison, or arbitrary-map theorem is proved here.

## 3. Nonblocking implementation observations

The ordered receipt sets its unimodularity flag after checking ranks and
fixed expected representative rows, rather than explicitly asserting the
determinant. Its concrete returned data are indeed unimodular, as the extra
review probe verifies; an explicit determinant assertion would strengthen a
future regression test but is not needed to correct this receipt.

The native test prose mentions several inverse orders while the named
two-sided inverse unit test directly uses C²+1; the other stock cases test
the inverse differential rule. This review separately tested both orders
for all five listed families. The general statement rests on the algebraic
localization proof, not on that description of finite coverage.

Reopen this review if the allowed denominator grammar, coefficient receiver,
e/u parity, normalization convention, group law, integral coefficient ring,
or full ambiguity changes. A new matrix specialization or larger sample
does not by itself reopen or enlarge the all-degree native authority.

## Frozen read inputs

SHA-256 values below pin the reviewed bytes. The last two code files are
transitive runtime dependencies of the finite native matrix control; the
Theory301 proof was inspected at its native-injection step, not exhaustively
reaudited as an unrelated older campaign.

```text
a9da119992e9a1f5339bd9a6571ed73560e5fd19e814f9c98519b5c5f586aa1c  theory306-native.md
241b77e27c9b2d790ced8a4d6820c06d99337bdf8078482e6aaafdf17aa698fc  theory306-native.json
d754a74b702042f588333154f6452afeb4d2b11b25406c72b2bd48df88051b50  apoly/theory306_native.py
f368f4a68da8bb476c5b84a58f723480ed277e3e4d805d5811f5eb922bb9a65d  apoly/test_theory306_native.py
33ed78e9cb9c8c8c616441c0fc9d3546519a908f084d95a1098a58f5adf885f0  theory306-ordered.md
c6838efd28568545285b28f74c6dc85f9b07e3dbad74226faa534beab190708b  theory306-ordered.json
f03578c48a8c496ac23ec96c358c6c6c6c3720acd25c18b39dc4e981391da563  apoly/theory306_ordered.py
ac6728eb3c105c3cbba2e03d24dff4e49727a27ed8a799f869a70db2ee136eea  apoly/test_theory306_ordered.py
678218557dec6d85efd96bff354516fa37c97a31d065ed4d04f88061ef5ac8e4  theory305-native.md
6ace060accd901a0379e14bc0b0fabdd25fbd5c981f5ec61be9fab5920fda22a  theory305-massey.md
10857bf0264f7edc4ab2a3e4ea7f36818e493f5a255d810f01eeee896e108e89  apoly/theory305_massey.py
b3683dda390ba1525b22abd995fbd7bc7dac5f23ae8460ca884fed1d64ee7d41  apoly/theory304_native.py
1a28160a41538d31cdb3b03d18a5adeb669741c445ed6c3cb50a2d50110831b6  theory301-native.md
baf3dcc4a012b39909a9eec22f82e626106019703f15822e9b40f0562fcbd762  apoly/theory301_native.py
c196b1e4b226b091f6864133f04303754233bd260f243552088dda2610ccb3c3  apoly/theory300_native.py
```

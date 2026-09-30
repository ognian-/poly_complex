# Theory327 — the next relative coherence and an explicit all-arity bar log action

Baseline `178580730367ed6e159134840d6da87153a1aced`; the paired blind
packet was frozen first at SHA256
`534ff12b2f7685c0fecebf27d8dea72221b485bf6075da83cf1545dbf613be93`.
This is advisory receiver-local mathematics for main-agent adjudication.
`automatic_promotions=0`. It changes neither the inherited operations nor
the old-W obstruction. The construction is on the finite relative algebra
for `(P1_Q,{0,infinity})`, not a conjectural categorical Kähler carrier.

## 1. Result and exact conventions

The endpoint-equivariant first homotopy from Theory326 extends to an explicit
normalized **all-arity suffix-bar action**. We solve the next arity-three
coherence, identify its remaining gauge parameter, and give a diagonal-local
choice at every arity. The bar action preserves F and declared DecW and has
an all-arity finite Betti/Tate comparison. It does not supply a singular-Betti
enhancement, an enhanced comparison from the native sheaf model, or a native
categorical geometric arrow.

Retain B with degrees `(0,1,1,2)` on `(e,c0,ci,v)`, `de=c0+ci`, and products

`ee=e, c0 e=c0, ci e=ci, ev=v, ve=v`, all others zero.

The ordinary exterior log input has `|ell|=1`, `F(ell)=1`,
`DecW(ell)=2`, and the actual right action `c0 ell=v`, `ci ell=-v`.
The first homotopy is `H(c0,c0,ell)=-v`, `H(ci,ci,ell)=v`, zero otherwise,
including every log-unit input. Work on the reduced tensor coalgebra
`T^c(sB)`, where `|sa|=|a|-1`, with deconcatenation and

`b1(sa)=-s da`, `b2(sa,sb)=(-1)^|a| s(ab)`.

Insertion after a prefix has Koszul sign
`(-1)^sum_prefix(|a|-1)`. This fixes every sign used below. Associativity
and Leibniz of the retained DGA give `b=b1+b2`, `b^2=0`.

Let `r_n:(sB)^tensor n -> sB` have degree one. Extend it by **suffix**
operations, not by inserting it in every possible interval:

`R(sa1...saN) = sum_(j=0)^(N-1) (-1)^sum_(k<=j)(|ak|-1)
                sa1...saj r_(N-j)(sa_(j+1)...saN)`.

This satisfies the left-comodule equation `Delta R=(1 tensor R) Delta`
with its graded tensor sign. It is not asserted to be a coalgebra morphism
or a coderivation. A right-log input is converted to this degree-one shifted
operator with the explicit signs

`r1(sa)=(-1)^|a| s(a ell)`,
`r2(sa,sb)=(-1)^|b| s H(a,b,ell)`.

Thus `r1(sc0)=-sv`, `r1(sci)=sv`, `r2(sc0,sc0)=sv`, and
`r2(sci,sci)=-sv`. The relation `bR+Rb=0` is the suspended compatibility
equation; its length-two core is
`(-1)^|b| s(Delta(a,b,ell)-(dH+Hd)(a,b,ell))=0`.
Here `Delta=(ab)ell-a(b ell)`. This identifies the new convention with
the actual old first homotopy, rather than fitting a new unrelated action.

## 2. The next coherence: solved, but symmetry does not fix its gauge

F and degree force the normalized `r3` core to vanish except on triples
of boundary generators, where it is a multiple of sv. Write its coefficient
on `(c_i,c_j,c_k)` as `K_ijk`. The length-three core of `bR+Rb` at a word
with one e requires that summing K over any one index gives the first
homotopy matrix `M=diag(-1,1)`. For example at `(e,c0,c0)`, the contribution
from r2 is `-sv`, and the unary differential contributes
`-(K_000+K_100)sv`. Cancellation requires `K_000+K_100=-1`.
The same signed computation at `(c_i,e,c_j)` and `(c_i,c_j,e)` gives the
other two marginal equations. All other input patterns have zero core.

The complete solution of these elementary marginal equations is, with
`x=K_000`,

| Number of ci inputs | K coefficient |
|---|---|
| 0 | x |
| 1 | -1-x |
| 2 | 1+x |
| 3 | -x |

Indeed fixing K000 determines its three one-ci neighbors by the (-1)
marginals, its three two-ci neighbors by the zero marginals, and K111 by
the (+1) marginals; substitution verifies every marginal. This is an
explicit one-parameter family, not just a sampled construction.
Endpoint exchange complements all three indices, fixes v and negates ell.
Every value of x already obeys `K_complement=-K`. Consequently endpoint
equivariance alone does **not** select the next filler.

We impose an additional stated gauge: all mixed-boundary higher cores
vanish. It selects `x=-1`, giving `r3(sc0,sc0,sc0)=-sv` and
`r3(sci,sci,sci)=sv`. Removing r3 while retaining r1,r2 leaves the actual
nonzero core `-sv` at `(e,c0,c0)`. This is a genuine next-coherence repair,
not a zero-obstruction claim.

## 3. An all-arity formula and proof

For every n>=1 put

`r_n(sc0,...,sc0)=(-1)^n sv`,
`r_n(sci,...,sci)=-(-1)^n sv`,
`r_n=0` on all other basis words.

It agrees with r1, r2 and the chosen r3. Every sum in R is finite on a
finite word; no completion, infinite convergence or truncation is needed.

It suffices to prove every length-one core of `bR+Rb` vanishes. Indeed b is
a coderivation, R is a left-comodule endomorphism, and the graded cross
terms cancel to give
`Delta(bR+Rb)=(1 tensor (bR+Rb))Delta`. A comodule map on this conilpotent
reduced tensor coalgebra is determined by its length-one core, by induction
on word length. Equivalently the suffix formula reconstructs it from those
cores.

At length n>=2 the only core terms are `b1 r_n+r_n b1`, the final binary
product after the suffix r_(n-1), and r_(n-1) applied after each binary
merge. There are four exhaustive input cases:

1. All inputs are boundary generators. Unary differentials and all internal
   products vanish, and a boundary times v is zero. The core is zero.
2. Exactly one input is e and all others are boundary generators. If the
   remaining boundary labels are not identical, every possible core is
   zero. If they have one common label c, put `epsilon_c=1` for c0 and
   `epsilon_c=-1` for ci. The unary differential on e contributes
   `-(-1)^n epsilon_c sv`. If e is first, the final product `e*v=v`,
   together with the degree-minus-one prefix sign, contributes
   `-(-1)^(n-1) epsilon_c sv`. If e is later, the only surviving binary
   merge is its preceding `c*e=c`; its b2 sign is -1 and it contributes
   that same latter value. These two contributions cancel. The products
   `e*c` vanish. This includes n=2.
3. At least two inputs are e. A unary differential or one binary merge
   leaves an e in any potential higher core; r vanishes. The final suffix
   case also vanishes. The core is zero.
4. A v occurs. Unary differentials retain it; every surviving binary merge
   also retains it; such r cores vanish. The only possible suffix output
   followed by a first v has product `v*v=0`. The core is zero.

At length one, `b1 r1+r1 b1=0`: the only potentially nonzero input is e,
and `r1(-sc0-sci)=sv-sv=0`. This proves `bR+Rb=0` in **every arity**.

Moreover `R^2=0`: every R output ends in sv, and every suffix of such a
word contains v, so every second R core is zero. Thus the bar differential
and R define an explicit degree-one exterior-log action in this shifted
convention. On a log-unit input take the identity unary operation and zero
higher operations; this is the stated unit-log normalization. No operation
has been supplied on arbitrary additional external generators.

## 4. Filtrations, endpoint naturality, and finite Tate comparison

Desuspending r_n while retaining the single ell input gives degree `1-n`
as a map `B^tensor n tensor Q ell -> B`, or degree `2-n` if ell is fixed.
Every nonzero input has n boundary generators (F=DecW=0), plus ell
(F=1,DecW=2), and output v (F=1,DecW=2). Thus the entire construction
preserves F and declared DecW, including all prefix factors. Endpoint
exchange switches c0/ci, fixes v and negates ell; the displayed opposite
coefficients prove its naturality in all arities.

Inherited W remains different: the nonzero n-ary input has W `1-n`, while
the output has W 0. Its W amplitude is `n-1`, **unbounded across arities**.
Already n=2 is the unchanged exact old-W obstruction `0=-v` at
`(e,c0,ell)`. Higher coherences do not repair an unsatisfied W-preserving
first equation. No uniform inherited-W amplitude is claimed.

For the finite Betti diagram set `tau=2*pi*i` and retain
`v_B -> tau^-1 v_dR`, `ell_B -> tau^-1 ell_dR`, with e,c0,ci fixed.
The bar differential preserves the number of v factors in each surviving
term. Each nonzero R core introduces exactly one v and uses exactly one
ell. Hence tensorwise Tate scaling commutes with b and the entire R,
not merely the first homotopy. This is an all-arity comparison of these
**finite enhanced bar models after the declared complex coefficient
extension**, not a multiplicative singular-Betti realization.

## 5. Validation and remaining native debt

`apoly/theory327_hodge.py` is standalone exact arithmetic. A second direct
tensor-expansion implementation in `apoly/test_theory327_hodge.py` checks
every one of the 87,380 basis words of lengths 1 through 8 against the
companion and verifies `bR+Rb=0`, `R^2=0`. Separate checks verify
deconcatenation, degree/F/DecW, endpoint/log signs and finite Tate exponents
through that same bound. The written core recursion, not this finite
census, establishes all arities. The next-filler family, removal-of-r3
hostile and old-W witness are independently inspectable.

The actual compact-support sheaf module from Theory326 remains a geometric
source for the unary action. This work does not construct an all-arity
enhanced comparison from that K to this new bar model; one must supply its
map, chosen filtration, transferred action and compatibility. Likewise the
old finite Betti chain comparison is not promoted to a singular-Betti
enhancement. These native realization debts and all four categorical hard
gates remain open. The new portable kernel is a checked, explicitly gauged
suffix-bar construction, not a freely promoted categorical filler.

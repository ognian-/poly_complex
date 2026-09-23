# Theory 248 — independent skeptical reconstruction

**Verdict.** Both proposed geometric positives pass an independent algebraic
and cohomological audit in their *stated restricted scopes*: a single native
relative rational class on the split octic pencil after the finite étale
cover, and a nonline rational divisor class on the fixed Fermat octic
surface. Neither is an arbitrary-octic spread or an integral saturation
result. The restricted DB/Connes pilot is a valid **chosen two-cell** mixed
map, but its source is not canonical without a choice of cocycle lifts, and
it is not a relative DB-chain comparison. This wording should be kept in
the publication. No atlas or grammar promotion is made here;
`automatic_promotions=0`.

The review uses the pinned baseline in [the plan](theory248-plan.md), the
advisory packets [relative family](theory248-relative-family-agent.md) and
[orthogonal pilots](theory248-orthogonal-agent.md), the finite
[relative](theory248-relative.json) and [nonline](theory248-nonline.json)
receipts, the inherited [Theory 247 graph](theory247-explicit-correspondence.md)
and [Theory 246 join](theory246-fermat-join-closure.md), and
[Ran, §4](https://www.numdam.org/item/CM_1980__42_1_121_0.pdf).

## 1. Relative quotient-graph join: pass, with essential guards

For `h=1-t²/4`, `c⁴=2`, the quotient equation follows directly from
`X⁴=2x⁴y⁴`, `X⁸=4x⁸y⁸`, and
`x⁸+y⁸=1-tX⁴/2`:
`Y²=1-tX⁴-hX⁸`. Generic recovery of `x⁸,y⁸` from `(X,Y)` and
the eight choices of `x` proves degree eight and the anti-diagonal
deck group. The plane curve and genus-three quotient are smooth for
`t²≠4`; the discriminant of the quadratic in `X⁴` is four and its
leading coefficient is nonzero there. The fourfold cover
`a⁴h=1` is étale on this base. With `b=ia²`, one has
`b²=-1/h`, and substitution verifies exactly, not just to first order,

`(bY/X⁴)² = 1+t(a/X)⁴-h(a/X)⁸`.

The reciprocal map therefore extends between the smooth complete
curves; `j_{-t}j_t` is the hyperelliptic involution. Its differential
matrix is `j_t^*ω_{-t,k}=-(a^k/b)ω_{t,4-k}`. The apparent `X=0`
poles do not obstruct the complete-curve map. The source graph is a
relative Cartier divisor: the product of the two quotient maps is
finite flat of degree 64, and the graph is flat over the cover. The
left involution `τ:x↦-x` acts by `(-,+,-)` on the three quotient
holomorphic forms and by `+` on `H⁰,H²`. Thus `(1-τ_1^*)/2`
retains only the `1↔3` graph pairings, including all complex
conjugates, and removes the middle and degree components. At the
Fermat fibre the resulting cohomology has exactly
`(1,1,6|5,5,6)`, `(3,3,2|7,7,2)` and their reversals. Direct
enumeration of the surviving `H`-character fibres gives
`χ:{(1,1,6),(5,5,6)}` and
`χ̄:{(3,3,2),(7,7,2)}`; no hidden fifth `(1,1)` address occurs.
The `H×H` projector is rational, but its equality with the simple
involution projector is **cohomological on this graph class**, not a
Chow equality. The graph integral with
`\barω_1⊗ω_3` is `64i∫\barω_1∧ω_1≠0`, so the selected
component does not vanish.

The resolved join is the indicated `P¹`-bundle over the product of
curves. Pulling a divisor to its threefold and pushing to the
fourfold produces a codimension-two cycle; taking the entire join
would give the wrong dimension. At the central Fermat fibre Ran's
Proposition 4.6 and Corollary 4.7 give primitive injectivity and
character concatenation. Ran's Theorem 4.8 also states smooth-case
injectivity via local systems, although central injectivity plus the
proper relative cycle already suffices for the claimed nonzero flat
class on this pencil. The cycle is rational in its *coefficients* and
Betti class, not descended to `Q(t)`. The monodromy cover matters:
the unweighted four-branch trace cancels the odd component.

The Jacobian-ring hostile is consistent with the family. For
`q=z₀⁴z₁⁴-z₃⁴z₄⁴`, multiplication on the four orbit monomials has
the two matched target pairs `u=1,5` and `u=3,7`, rank two and
kernel two. It does **not** annihilate the whole orbit; the graph
class lies in a particular kernel vector. The independently rerun
finite checker returned 12 passes, 671 individual-orbit common
annihilator monomials, and kernel dimension two. A transverse mixed
tangent remains hostile. No claim for all four orbit lines, all 45
orbits simultaneously, a nonsplit family, or a general octic follows.

The constant-unit class `S_t·{2}` is degree-correct in
`CH³(X_t,1)_Q` and has zero divisor boundary. Its regulator is the
cup product of `log(2)` with the nonzero rational `(2,2)` class;
the real/anti-real Tate argument from Theory 247 gives nonvanishing
on every smooth fibre (subject to the usual Deligne normalization).
This is decomposable and neither a collision precycle nor a
ray-to-exceptional-Chow or normalized fourfold-period comparison.

## 2. Fermat-surface curve `C_+`: pass, with a transfer cross-check

On `Q:z₃²=λz₀z₂`, `λ⁴=2`, one has
`z₃⁸=2z₀⁴z₂⁴`, so the Fermat equation factors as
`(z₀⁴+z₂⁴-iz₁⁴)(z₀⁴+z₂⁴+iz₁⁴)`.
On `z₀=1`, writing `s=z₃` gives
`z₂=s²/λ` and
`z₁⁴=-i(1+s⁸/2)` for `C_+`. Its eight simple zeros
make this Kummer equation irreducible; the finite `z₀=0` boundary
adds no component. Thus each `C_±` is an integral degree-eight
curve and `[C_+]+[C_-]=2h_S`. This split alone would *not* prove
escape from the line span.

For the two quotient maps, `φ_A=(x,y⁴)` has degree four, while
`φ_B=(cu/v²,(1+u⁸)/v⁸)` with `c⁴=2i` has degree eight:
`c⁸=-4`, and `U⁸+V²=(1-u⁸)²/v¹⁶=1`.
Generic `V` determines `v⁸=2/(V+1)` and then `u`; hence the
degree assertion is exact. Their pulled-back forms are
`dx/y⁴` of character `(1,4,3)` and
`c³u²du/v⁶` of character `(3,2,3)`.
The graph of `j(X,Y)=(X^{-1},iY/X⁴)` pairs their first and third
quotient forms, with integral
`32i∫_D\barω_1∧ω_1≠0`. Dualizing the second Hodge factor
gives the surface character `a=(1,4,5,6)` rather than the
non-descending old `(1,1,5,5)` shortcut.

The rational map `q:F×F⇢S` is resolved by one blow-up at its 64
base points: locally the four projective coordinates generate the
ideal `(e,f)`. On the dense graph the equations are
`v²=cxu` and `(1+u⁸)/v⁸=iy⁴/x⁴`; they imply
`u⁴+ix⁴+y⁴=0`. With `ξ⁴=-i` and `λ=cξ`, these become precisely
the two equations of `C_+`, not those of `C_-`. Conversely a generic
point of `C_+` has eight lifts under `q`, all satisfying the graph
equations, so the strict transform pushes to `8[C_+]`.

There is an independent degree check on the exceptional correction.
The graph divisor projects to the first and second Fermat curves
with degrees eight and four; its intersection with the pullback of
the surface hyperplane before blow-up is therefore
`8·8+4·8=96`. At `e=f=0`, the second quotient approaches
`(X,Y)=(0,-1)`, and the reciprocal first quotient agrees exactly
when `y⁴/x⁴=i`: four of the eight first-factor infinity points,
paired with all eight second-factor points. Thus the graph meets
**32** of the 64 base points. Its local leading equation there is
`e=κf`, so each has multiplicity one. The strict-transform degree
is `96-32=64`, exactly `8·deg(C_+)`. Any total-transform exceptional
terms map to Fermat lines; more importantly, their characters have
pair sums zero and cannot contaminate `a`.

The map is equivariant for coordinatewise `μ₈⁴/Δ` scaling and has
generic degree eight. Hence `q_*q^*=8` on `H²(S)`, making pullback
injective. The `a`-eigenspace of `H²(S)` is one-dimensional; on the
blown-up product its only matching non-exceptional line is
`H¹(F)_(1,4,3)⊗H¹(F)_(5,6,5)`. Exceptional-point permutation
modules have zero sum in each coordinate pair, whereas `a` has
pair sums five and three modulo eight. Thus this pullback is an
isomorphism on the `a`-lines, and the nonzero graph pairing forces
`[C_+]_a≠0`.

Independently enumerating all four-coordinate residue tuples gives
175 rational primitive Hodge characters, 127 with a complementary
pair (the line-supported criterion), and 48 without one. The
selected tuple has residue sum 16 under every unit `1,3,5,7`
and no complementary pair. The 48 missing addresses have exactly
the two multisets `(1,4,5,6)` and `(2,3,4,7)`, 24 each; the
coordinate permutations of `a` generate 12 four-character rational
orbits. Rational orbit projectors therefore give explicit
cohomologically spanning **Q-divisor recipes** for the missing
directions. The independent enumeration and a rerun of the finite
nonline checker agree (11 passes). This does not establish an
integral basis or Smith saturation.

## 3. Restricted DB/Connes map: qualified pass, wording correction

Given *chosen* degree-zero Tate-one cocycle lifts in the path cdga
`P`, their product `R` is a degree-zero Tate-two cocycle representing
the inherited nonzero class `r`. In normalized Hochschild chains,
`B(R)=1|R`, `b(1|R)=B(1|R)=0`, and internal `d` vanishes on both
cells. The Tate Euler derivation detects `1|R` by
`Φ(1|R)=2R`, so its Hochschild class is nonzero whenever `[R]=r`
is nonzero. Sending these two cells to `r,1|r` in the inherited
relative target respects `d,b,B`. The type correction from a
degree-zero-only map is genuine.

**Correction required:** call `V_R` a *chosen* restricted two-cell
subcomplex, not a canonical one: it depends on the cocycle lifts of
the two DB classes. The map is specified only on that subcomplex;
it is not induced by a multiplicative `P→E`, not a model for a
relative DB-chain kernel, and not the requested filtered/Tate-
compatible comparison on all Hochschild degrees. The source's
postcohomology square-zero projection must not be promoted to a
strict cdga quotient. No conclusion about the integral order-two
hostile follows from this rational two-cell map.

## Publication boundary

Pass the two geometric claims as receiver-local, bounded
constructions. Keep the cover/branch, rational-coefficient, same-
family, character-versus-Chow, and central Ran-character guards
explicit. Record the DB two-cell as a noncanonical chosen pilot, not
as a comparison theorem. No standing unrestricted Hodge, integral
Smith, semistable ray-to-Chow, or filtered-period hard gate is
discharged by these checks.

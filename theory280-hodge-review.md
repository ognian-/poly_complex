# Theory280 Hodge — independent review of maps, weights and normalization

Advisory independent skeptical reconstruction by a different agent from the
Hodge author. `automatic_promotions=0`. Verdict: accept the guarded statements
for main adjudication. No blocking mathematical counterexample found. This
review does not evaluate the remaining trace or decide a Chow class.

## The boundary is not inferred from dimensions

The projector uses an actual rational finite-group algebra element. Tau
commutes with G and tau squared lies in G, so its anti-invariant operator is
idempotent after averaging. Inversion fixes the average and replaces tau by
the same operator on G-invariants; hence the compact-support action is the
required dual projector. The three cuts are stable, including C because B
and D have equal parity.

On h=0, the Thom–Sebastiani decomposition can be tracked before taking any
invariants: `(b^4-d^4)^2` contributes reduced degrees zero and one, then the
a-suspension and q-factor move them to degrees two and three. Every resulting
summand contains one of the seven nontrivial q-characters. The stated group
witness rotates only q on this stratum, so no invariant survives. The same
argument on the diagonal d=0 and intersection strata proves vanishing, not
merely matching ranks. H^0 is anti-tau killed, and equivariant smooth duality
transfers vanishing to compact supports.

On the C-cut the four components are genuinely disjoint because d is a unit.
G permutes them transitively; the stabilizer has B=D and Q+H-B divisible by
four. The induced representation is essential: averaging on the full
four-component representation agrees with stabilizer invariants, not with
independent arbitrary averages on four copies. I reconstructed that full
representation over `Q(zeta_8)` in the review script. All 343 character modes
and both projector idempotences yield the three invariant modes and precisely
the two anti-tau modes printed by the author.

The Brieskorn–Pham spectral sums are 7/4, 2 and 9/4. In dimension three the
two nonintegral sums have weight three and types (2,1),(1,2); the integral
middle has type (2,2), weight four, and is tau-even. Duality to H_c^3 sends
(p,q) to (3-p,3-q), preserving weight three on the selected pair. Deleting
d=0/h=0 on each component is harmless only after the displayed stabilizer
q-rotation witnesses are checked. This establishes the actual B and its
degree concentration using localization. It does not make the C-cut acyclic.

The extension-by-zero triangle then gives `0 -> B -> eH_c^4(U) -> A_c -> 0`
because the adjacent compact cohomology groups are zero. It is an exact MHS
sequence; strictness of weights makes W3 exactly B. No splitting follows.
The required inherited global/local weighted-fibre comparison is an explicit
mathematical input for these MHS identifications, not a finite-rank test.

## Proper support variance and trace

The complement of N_U in the integral normalization surface N has dimension
at most one: it is a proper algebraic closed subset. Its H_c^3,H_c^4 vanish,
so `H_c^4(N_U)->H_c^4(N)` by extension by zero is an isomorphism. This is
valid despite N's isolated A1 singularities. The actual finite normalization
is proper, and its base change to U remains proper. Pullback of compact
supports is therefore defined on both vertical arrows of the Cartesian
square. Proper base change with extension by zero makes the square commute.
It follows that the specific localization boundary B pulls back to zero;
this does not rely on a guessed compactification or a weight-only argument.

The inverse formulas for the product map recover R and adjoin the fourth
root Y of the unit `(u^4+v^4)/v^4`. They recover W=vY and the two curve
equations, so this is a genuine finite etale degree-four torsor over N_U.
It is proper there. Composing with the finite normalization and the closed
K_U inclusion is proper into U; the author correctly does not promote this
to properness of the open product map into X.

Both product curves are smooth and connected: the Fermat difference curve
is irreducible, and `Y^4-(1+R^8)` is irreducible by its simple-zero Kummer
criterion; removing finitely many points keeps each connected. Compact
Kunneth gives the pure Q(-2) top group, and the complex-oriented degree-four
trace is positive. Thus the factor 1/4 and the inherited cycle sign -1/4
are correct. The weight-three boundary also has zero MHS map to Q(-2),
providing a separate guard. Neither argument evaluates the induced map on
the weight-four quotient. In particular the ranks do not imply trace zero.

## Full-center blowup and the two missing fibres

The center curve is smooth because the simultaneous derivatives 2a and
-8q^7 cannot vanish on `a^2=q^8-1`. It is irreducible, and its codimension-
three regular ideal is globally framed by b,d,h. Hence the exceptional
divisor is the actual `T × P^2`.

Its pullback ideal to N is (h), a Cartier ideal. The blowup lift lands in
the h-chart because its direction is `[u:v:1]`, and in that chart N is a
closed subscheme with the printed equations. Direct substitution checks
the ambient strict-transform equation. The map to the entire blowup is
proper: its graph in `N ×_X Bl_T(X)` is closed and the second projection
is proper. The image is closed, equals the dense h-nonzero piece of the
same reduced K, and therefore is precisely its strict transform. This
establishes normalization by an actual map, not by equality of function
fields alone. A1 singularities away from the center persist.

The two local covers are inverse presentations, not just necessary equations.
Using `q^8=a^2+1` and `k^4=-4`, the u-chart reconstructs
`v^8=(a-i)^2/4`, the sum relation and the a-coordinate; the v-chart does the
same in reverse. Their derivatives are invertible on their respective opens,
which together cover T. At q=0 each displayed fibre has eight simple roots
of `z^8+1`. Thus the degree-eight cover is etale across both a=±i points.
This makes h=0 reduced and intersection multiplicity one. Restricting its
class to a P2 fibre gives degree eight; `H^i(T)=0` for i≥2 leaves only the
xi-squared summand of H4(E). Both signs therefore have class `8 xi^2`.
No infinity or ambient Chow equality is implied.

## Exact companions and limits

The independent script imports no author's Hodge code. It reconstructs
the full induced projector, coefficient-field arithmetic, dual Hodge labels,
both local inverse charts and resultants, q=0 squarefreeness, the blowup
identity and product inverse algebra. Its receipt pins the exact reviewed
sources. None of this executes geometry, MHS functors, compact-support
cochains, traces or rational equivalence. The actual map-level proofs above,
together with the explicitly retained inherited normalization and MHS
inputs, support admission; all hard trace/Chow obligations stay open.

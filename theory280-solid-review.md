# Theory280 solid — independent skeptical reconstruction

Advisory independent review by the AC-lane author, not the solid author.
`automatic_promotions=0`. Verdict: accept the stated guarded theorem, pending
root adjudication. No blocking gap was found. The native category is not
evaluated by the finite tests, and its inherited foundations are explicit
inputs rather than reproved here.

## Native construction and operation order

The coefficient inclusion `Z/2^n -> Z/2^(n+1)` lifts to identity in degree
minus one and multiplication by 2 in degree zero. Dualizing and shifting
therefore yields multiplication by 2 in degree minus one and identity in
degree zero. This is the genuine quotient reduction, with the required
variance. It proves `RHom(T2,E)[1]=Rlim E/2^n` before any localization.
The latter tower is a tower of commutative derived E-algebras. Its algebra
limit supplies actual multiplication, not a ring structure reconstructed
from observed section groups. Localization at t gives the native algebra V.

Representable sections preserve that inverse limit and finite cofibers.
The section tower is the surjective `(Z/2^n)[[t]]` tower, hence concentrated
in degree zero after derived limit. Compactness of B then passes sections
through the *subsequent* filtered t-localization. Thus the section ring is
`D0=Z2[[t]][1/t]`, with one common lower t-exponent bound. Since the entire
section algebra is degree zero, its ordinary ring action lifts coherently to
multiplication maps on V. This is stronger than unrelated choices of maps
for individual scalar classes.

Q need not be monoidal: applying an exact algebraic functor to the coherent
action diagram preserves its compositions and scalar relations. Constants
agree with the specified Prüfer Z2 action at every quotient level. Only on
QV, identified with the already rational W, is 2 inverted. This supplies
`D=D0[1/2]`, not arbitrary `Q2[[t]][1/t]`, and uses the same specified Q2
action as Theory278/279.

## Faithfulness is genuinely native

The inherited actual triangle `V -> Z_(1,2) -> R[1]` proves that V is compact
in N: both other terms are compact there. Compactness is not inferred from
the inverse-limit expression, and W is not promoted to compactness in N.

For arbitrary k choose constants `a_i` in Z2 independent over Q. A C-linear
relation among them has a common finite t-pole; after clearing it, every
coefficient is an integral relation, forcing every coefficient to vanish.
Hence `C^k` injects into D0 for every k. Flat field localization preserves
these injections. For any nonzero `g in D0`, multiplication is injective in
the domain D0, so its image retains infinite Frac(C)-rank.

If `Q(m_g)=0`, Theory274's *map-level* compact-domain theorem factors this
actual multiplication through `F(P)` with P perfect over C. After sections
and flat passage to Frac(C), its image in degree zero must be finite rank,
a contradiction. This is the correct direction of the section obstruction;
it does not assume sections conservative. Inverting 2 preserves faithfulness.
The joint commutative D action supplies coherent F-linearity for these maps,
and forgetting F-linearity detects their asserted nonzero underlying maps.

## Strictness, completion hostile, and jets

The coefficient-minor proof for `C tensor_Z Q2 -> D` is sound: finitely many
Q-independent rational Laurent series have a full-rank finite coefficient
minor. Otherwise the descending sequence of finite-dimensional kernels
stabilizes nontrivially and produces a forbidden global relation. The minor
stays nonzero over Q2. Tensor coefficients necessarily span a finite-dimensional
Q-subspace; the powers of a transcendental `tau in Z2` do not. Thus the
geometric series `(1-tau*t)^-1` is genuinely outside the old tensor ring
while supplying an actual native inverse in the new algebra. No particular
computable tau is asserted or needed.

Completion after localization permits an unbounded negative t-tail whose
coefficients tend to zero 2-adically. The compatible series with coefficients
`2^j t^-j` witnesses nonsurjectivity of sections of kappa and therefore
nonequivalence. This is a valid obstruction, not a converse use of sections.
Separately, `sum 2^-j t^j` has no uniform valuation bound and is outside D.
Neither example proves absence of some other inverse in the unknown full A.

For mixed jets, the faithful coefficient action on W puts `d_j` on the j-th
superdiagonal of `sum d_j J^j`. A nonzero coefficient remains nonzero after
forgetting z-equivariance, so the supplied truncated-polynomial action is
faithful. Coherent equivariance follows from the joint D[u] action, not from
arbitrary pairwise commuting homotopies. This proves a subalgebra only;
full-map classification, centrality and extra shifted maps remain open.

## Independent finite evidence and remaining debt

The review script does not import the author's solid implementation. It
reconstructs chain transitions; exhaustively checks small truncated finite
coefficient rings; checks precision/truncation coherence; reconstructs upper
Toeplitz multiplication and every elementary coefficient coordinate; exhibits
noncommuting lower-corner matrices; and checks completion separators and
finite coefficient minors. Exact counts and source/code digests are retained
in `theory280-solid-review.json`.

These are finite companions to the independent argument above, not tests of
native faithfulness, all-index completion or a specified transcendental
constant. The inherited Theory273/274 compactness/finite-cell foundation and
Theory278 actual Prüfer triangle were read at their necessary interfaces.
No historical experiment was replayed and no author file was changed.

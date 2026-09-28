# Theory299 — independent skeptical Hodge review

Advisory independent review; baseline `f6fd138c5e17d24dfd21a8561d6e4bf4207ba5cd`.
`automatic_promotions=0`. Reviewed mathematical submission:
`theory299-hodge.md`, `apoly/theory299_hodge.py`, and its JSON packet.
Exact reviewed bytes and necessary inherited dependencies are pinned in the
companion review JSON. No authoritative atlas/grammar/publication edits,
source downloads, mirrored-corpus changes, or mathematical promotions were made.

**Verdict:** both bounded conclusions survive independent reconstruction.
No mandatory mathematical repair was found. The valid authority is a
receiver-local written proof with explicitly inherited geometric and
integral premises, corroborated by independent exact arithmetic. The tests
import neither the submitted implementation nor inherited arithmetic
helpers. They are not formal proofs of the inherited topology or geometry.

## 1. Actual curve maps and all-fibre orthogonality

I reconstructed both elliptic equations from the rational maps and
differentiated the actual coordinates, using the implicit derivative of
`z^8=x^8+s*x^4+1`. Reducing modulo this curve equation gives

    f_+^*(dU/V)/a_+=-(1+x^4)dx/z^6,
    f_-^*(dU/V)/a_-=(1-x^4)dx/z^6.

Thus the new lines are not individually the Fermat character lines. Their
joint coefficient determinant2 is nonzero. Any interpretation that assigns
one new map to one of those character lines would be incorrect, but the
submission explicitly avoids it.

The generic-fibre equation, with `xy=c`, is
`x^8-V*x^4-sign*c^4=0`. It has degree8 and generically no repeated roots;
`y=c/x` is then determined. Hence each new map has degree8, not16.
Nonconstant rational maps between the smooth projective curves extend to
morphisms; smoothness and nonzero fourth-root factors require `s²!=4`.

I also checked equivariance directly on the rational coordinates, not only
on a character table. Under `x->i*x`, the four holomorphic pullbacks have
eigenvalues `1,-1,i,i`; the antiholomorphic eigenvalues are their conjugates.
Polarization preservation forces vanishing cross-pairings between the two
old factors and between either old factor and either new factor. On the
two new factors, swapping x,y induces respectively `V->-V` and the
identity, so their entire H1 images have eigenvalues -1 and +1. They are
orthogonal too. Target origin preservation is not needed for this H1
argument; a translation component has trivial action on H1.

Degree8 push-pull makes each pullback injective. Adjointness with respect
to the polarizations and the vanishing cross-pairings give
`f_i* f_j^*=8 delta_ij` on H1. This genuinely proves the all-smooth-fibre
orthogonal rank8 H1 projector, rather than extending a Fermat-point
linear-independence calculation by assertion.

## 2. Why the non-Tate gain is rank32, not duplicated rank8

The inherited Theta correspondence has two nonzero conjugate components.
Writing their coefficients as nonzero a,b, Theta and its [i]-transform
have coefficient determinant `2iab`, up to the harmless order/sign
convention. Thus two actual rational cycle classes span each rank2 block.
This uses the inherited existence and nonvanishing theorem for Theta;
neither the submitted finite checker nor this review manufactures it.

The sixteen curve-factor blocks are independent by the actual orthogonal
pullback projectors above. K averaging retains four antiholomorphic lines
per curve over `(2,2,2,2)` and four holomorphic lines per curve over
`(6,6,6,6)`. Hence the total rank is `4*4+4*4=32`, wholly type(2,2), and
the32 specified pullback/averaged cycles span it. Components involving
curve H0/H2 cannot survive the nonzero deck characters. The displayed
curve correspondence is only an H1 projector; no Chow-idempotence or
unwanted-degree identity is silently used.

Independently enumerating the resulting native characters confirms32
distinct entries of sum24, exactly8 entirely even inherited entries,
closure under all units mod8, and rational orbit sizes `2,2,2,2` plus
six copies of4. In particular the additional24 entries are not twelve
separately rational rank2 character orbits. The geometric block proof
does not require that false interpretation.

I separately counted the full native nonzero-pair receiver as10836. The
inherited theory proves the source K-invariant receiver has that same
rank, and the resolved identity `Gamma_*Gamma^*=64` first supplies
injectivity. **Both** facts are needed to obtain the source isomorphism
and conjugate the rank32 projector. Thus the replacement arithmetic
`10179-8+32=10203`, with remaining projector rank4504, is correct under
the pinned inherited comparison. The remainder is not a rational Hodge
dimension. Fourth-root changes leave the cohomological projector
unchanged, but do not prove individual generator descent.

## 3. Independent upper bound for integral gluing

The proof needs two separate saturated-lattice premises in the same
absolute marking: the plane-sector K of discriminant `2^1623` and
`Lambda4=8Z{A,B,C,D}`, with Gram `2048 I4`. Orthogonality follows from
their disjoint characters. Saturation of each component does not imply
saturation of their sum.

Every plane period depends on `(p,q,c)=(b0-b1,b3-b4,b2) mod8`.
The marked phase is
`r=p+5q+6c+2b1+10b4 mod8`. For **each** of all512 fixed plane-period
fibres, independent exhaustive reconstruction gives exactly the four
phases of parity p+q. This is stronger than merely pooling phases by
parity over all decks.

Differences of the actual eight marked period rows give an integral
six-by-four constraint matrix on `(a/8,b/8,c/8,d/8)`. Its independent
Smith form has nonzero factors `(1,1,2,2)`. The permitted cosets modulo
Z4 are exactly

    (0,0,0,0), (1/2,1/2,0,0),
    (0,0,1/2,1/2), (1/2,1/2,1/2,1/2).

This proves an upper bound four on the gluing quotient, not only an
example of possible halves. Indeed projection to V4 induces an injection
from `J/(K+Lambda4)` to `V4/Lambda4`: a class whose marked part lies in
Lambda4 has integral plane part and hence lies in K after subtraction.
The hostile 4A cannot be repaired by *any* plane component: deck vectors
`(0,0,0,0,0)` and `(1,1,0,0,0)` give equal periods on all512 planes but
differ by1/2 on4A.

## 4. Explicit witnesses and the full-lattice integrality gate

I rebuilt W_even and W_odd as literal labelled plane sums, using independent
parity sequences rather than the author's closed difference expression.
Their coefficients total192 and128. The absolute signed plane-period
formula reconstructs each of their512 possible period values; evaluating
all32768 decks verifies65536 combined integral pairings for the proposed
g_even and g_odd. Their marked projections are the two independent
nonzero allowable half-cosets.

Integral pairings with primitive homology alone would not suffice. The
submission supplies the missing full-lattice check: the literal degree-one
plane Pi000 has pairing zero with the marked sector, while direct
primitive-plane Gram evaluation gives pairings -12,-8 with the two
half-plane sums. The inherited integral Pham generation,
`H4=L+Z Pi000`, and **full** unimodularity therefore prove that both
g_even,g_odd are integral cohomology classes. This is not an invocation of
false primitive unimodularity.

Each double lies in K+Lambda4; the two nonzero independent cosets attain
the upper bound. Therefore the exact quotient is `(Z/2)^2`, index4.
I recomputed the Gram matrices directly from all literal plane pairs,
without the submitted tensor shortcut:

    Gram(W_even,W_odd)=[[1536,1024],[1024,1024]],
    Gram(g_even,g_odd)=[[1408,256],[256,1280]].

Consequently the rank347 union saturation has discriminant
`2^(1623+44)/4²=2^1663`. Adding a degree-one plane has orthogonal
ambient contribution h²/8 of square1/8, so the full rank348 union has
discriminant `2^1660`. This agrees with index4 over the inherited full
plane lattice plus Lambda4.

## 5. What remains open

The result is lattice gluing, not cycle gluing. Integral cycle
representatives for K and Lambda4 imply only that the quotient of J by
its integral cycle image is a quotient of `(Z/2)^2`; it can be zero.
No nonzero integral Hodge obstruction or actual integral representatives
for the glued halves were proved. This scope is correctly retained.

The integral union result is at the Fermat fibre. The all-smooth-fibre
scope of the rank32 non-Tate construction cannot be transferred to the
marked ABCD Hodge sector. Absolute graph coefficients a_m,b_m remain
uncomputed. No denominator minimization, arbitrary Hodge class theorem,
effectivity, individual descent, or Chow-idempotence follows.

Five independent exact tests cover maps/differentials/equivariance,
character and10836 counts, exhaustive gluing and literal Gram,
agreement with the submitted receipt, and inherited digest pins.
All five pass. No mathematical counterexample or mandatory repair was
found. The geometric correspondence formalism, signed Betti calibration,
integral generator theorem, and full unimodularity remain named inherited
premises, not new external source certifications by this review.

Reopen on changed curve/deck formulas; singular parameters; a changed
CI/Betti orientation or marking; altered Pham generation; a lost
degree-one supplement; an unproved source/target comparison; a claim of
Chow-idempotence; or an assertion that the glued halves already have
integral cycle representatives. The main agent alone owns integration.

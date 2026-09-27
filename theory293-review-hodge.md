# Theory293 — independent skeptical review of the special-Fermat packet

Reviewer role: native Work2/completion attacker, independent of the Hodge
producer. Baseline `1b1ef28e29de58fc6d965c86274361dd31107352`.
Advisory acceptance within the stated scope; main alone adjudicates and
`automatic_promotions=0`. Reviewed file digests are frozen in the companion
JSON. No atlas or grammar changes are made by this review.

## Verdict

No mathematical blocker found for the rank-four rational e-Hodge space at
the smooth T=0 fibre, its exhaustion by the four actual signed rational
cycle classes, the Gram matrix 32 I4, or the first-order departure of every
marked class outside the old rank-two plane. This is not acceptance of a
full integral period matrix, an integral cycle-lattice saturation, or any
all-fibre Hodge-generation claim.

## Independent checks rather than only agreement with the producer

1. Enumerated all 7^6 nonzero Fermat exponent tuples, imposing degree
   congruence and the inherited projector-character condition separately.
   This reconstructs 24 characters, six full unit-group orbits, and exactly
   one four-character orbit entirely of pole order three. The enumeration
   did not call `fermat_characters()` or `character_orbits()`.
2. Reconstructed the four-by-four coefficient matrix directly from the
   displayed four determinant polynomials. Paired only complementary
   exponent vectors, using the antidiagonal socle form. Reduction by
   a^4=-2 and zeta8^4=-1 gives 32 I4 without calling `special_cycles()` or
   its socle helper.
3. Differentiated the four displayed monomials directly against
   x0^4*x1^4-x3^4*x4^4. Only unreduced pole-four terms contribute to the
   first F2 response. The old two columns cancel; the two new columns have
   minor 75497472*zeta8^2. This reconstruction imported neither the
   Gauss--Manin matrix nor `response_jets()`.
4. Executed the producer's entire test suite, including exact frame
   transition, independent Fermat connection, contact filtration, and
   geometric hostiles. A zero-order input issue in `response_jets` was
   reported and corrected by its author. Explicit integer/boolean/order
   guards now have a regression test; the final suite has thirteen tests.

## Rational Betti descent and source boundary

I independently read the primary Looijenga PDF, Corollary 2.2 and the
character/Griffiths discussion on PDF pages 5 and 8, and independently
hashed the fetched bytes; the digest matches the producer's pin. The source
provides the integral diagonal-group representation and its character
comparison with residue eigenspaces. The signed-to-all-plus coordinate
scaling is an actual complex algebraic isomorphism and commutes with the
diagonal group. These are the relevant source inputs, not a theorem about
the receiver's new four cycles.
[Primary paper](https://arxiv.org/pdf/1005.1733v1).

The packet's rationality argument is valid: each fixed geometric group
element acts on rational Betti cohomology, so scalar Galois action permutes
the rank-one character idempotents. A rational Hodge vector must have its
entire nonzero unit orbit in middle type. Conversely an orbit-sum idempotent
is rational and has the stated rational dimension. This does NOT require
algebraic period scalars, coefficient conjugation of de Rham polynomials,
or algebraic definition of each geometric automorphism over Q. The source
uses inverse character labels; the packet correctly uses direct pullback
labels and notes that global inversion preserves the middle-orbit test.

I also read the pinned CI class/intersection statements from the read-only
1812.03964v5 source archive and the smooth residue/filtration statement at
2007.13786/source/gauss.tex lines 163--185. The CI statement permits the
actual complete intersections used here; the source explicitly treats
nonsmooth cycle schemes by deformation. At Fermat the four residue lines
are themselves middle type, so its middle-type projection introduces no
unaccounted non-middle component. These source inputs remain source-scoped.

## Geometry, topology and orientation checks

The two monic quadratics followed by the quartic give a genuine regular
sequence; the homogeneous Cohen--Macaulay quotient has positive irrelevant
depth and is saturated. The explicit containment certificate cancels the
two mixed quartic terms using a^4=-2. Pullback by rho0 means inverse-image
ideals, as written. It preserves F0 but changes F_T by -2T*x0^4*x1^4, so it
does not furnish a generic-family cycle. The e-correspondence has rational
coefficients but signed output; effectivity is not claimed.

The determinant factor in residue pullback is essential. The negative
Fermat coordinates occur twice in the Hessian, so their signs multiply to
+1 in the socle denominator. The inherited Omega convention gives the
displayed positive one-quarter class coefficient while the intersection
formula retains its minus sign. The independent Gram reconstruction checks
these combined signs.

At T=0 the new monomial residues, not the old T-denominator frame, establish
the basis. The exact overlap identity and denominator check establish a
regular connection. The F2 response of a marked rational class is a genuine
Betti-horizontal response in this frame. A nonzero first response supplies
a component T times a holomorphic unit, while all components vanish at0;
the marked local Hodge ideal is consequently (T). This statement is for
each fixed marked class, not a single neighbourhood excluding all other
rational Hodge jumps.

## Residuals and reopening conditions

No explicit 24-by-24 normalized integral period matrix was reconstructed.
No integral saturation, full cohomology cycle basis, fifth e-Hodge class at
T=0, extension of C,D along the original curve, old-W algebraization, or
T284/E11 map follows. Reopen if the actual projector/character convention,
the inherited geometric class formula/Omega adapter, native ideals,
regular-frame connection, or source pins change. The fourteen-dimensional
complex jet-obstruction rank is not itself an algebraic-cycle certificate.

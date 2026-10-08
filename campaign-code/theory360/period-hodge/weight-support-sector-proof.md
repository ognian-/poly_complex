# Explicit support-to-weight argument, with imported theorems isolated

This supplements full84-and-integral-weight-addendum without rewriting its
freeze. The complex primitive-character premise is pinned in
weight-source-context-v1.json: Looijenga1005.1733, section Characters and
the Griffiths-DeRham description, lines167-174. We import only the complex
all-nonzero primitive eigenline basis; the incorrect raw integralnorm
quotient corrected in Theory359 is not used. The source's Hodge-type formula
is not needed. Other named imported premises are the rational SNC weight
spectral sequence/purity/Tate-twist theorem and the Griffiths primitive
residue/Jacobian theorem. Their complete analytic/Hodge proofs are not
reconstructed or Lean-verified here.

The compactification is the smooth Fermat cubic threefold in P4. Its five
coordinate boundary divisors are SNC, and each nonempty p-fold stratum D_I
is the smooth projective Fermat cubic on5-p remaining coordinates, of
complex dimension3-p. Fourfold coordinate intersections are empty. This is
verified directly by the nonzero remaining gradient and disjoint coordinate
normal equations. Deck rotations act on every stratum and on the weight
spectral sequence.

For a compact Fermat cubic on r remaining coordinates, the Jacobian ring is
C[Z_i]/(Z_i^2). Each standard residue monomial has numerator exponent0or1
on every coordinate, so the residue's primitive character has exponents
1or2 at every remaining coordinate. Homogeneity imposes their sumzero
modulo3. The imported primitive-residue theorem makes these the one-dimensional
primitive middle eigenlines, all of them. Ambient projective cohomology has
only the trivial character. The same primitive reduced H0 statement holds
for the r=2 three-point stratum.

Now let alpha be a nontrivial projective five-coordinate character, with
sumzero modulo3 and supportsize r>=2. Let J be its set of zero coordinates,
so p=|J|=5-r. In the SNC E1 sequence a stratum D_I containing a nonzero
character coordinate contributes0: that coordinate deck generator fixes
the stratum pointwise, and its complex normal rotation preserves the
oriented Thom class. If I is a proper subset of J, at least one remaining
coordinate has zero character. Its primitive eigenline contribution is
therefore0 by the preceding all-nonzero basis, and its ambient contribution
is0 because the whole character is nontrivial.

Exactly D_J remains. Its primitive middle degree is q=3-p=r-2 and its
normal Tate twist is(-p), so its pure weight is

    q+2p = 3+p = 8-r.

There is one eigenline and no other E1 term of this character. Every
incoming and outgoing differential is equivariant and has zero character
space at the other end, so the eigenline survives. Its entire H3 character
space is pure of that weight. This is a specific SNC receiver argument,
not an inference from the observed Gamma exponents.

There are10 support5 characters,30 support4,20 support3 and20 support2.
The remaining trivial-character part has dimension4: the80 nontrivial
characters already account for80 dimensions of the exact rank84 native
H3. Four independent triple logarithmic forms have weight6, since each
dlog coordinate is the pullback of the pure weight2 class of C*. Their
independence is witnessed by the inherited actual torus periods. Thus the
trivial sector is pure weight6 as well, giving total graded counts
(10,30,20,24) in weights(3,4,5,6).

Galois conjugation pairs alpha with-alpha and preserves support, so every
weight-sector sum is defined overQ. Rational finite-group character
projectors are morphisms of the MHS because the deck actions are algebraic.
The imported SNC identification therefore gives the actual rational
cohomological weight subspaces. Applying the marked integral phase
comparison identifies their canonical integral intersections with the
primitive lattices computed in integral-weight-deck-comparison.json.
It does not provide an integral character projector or erase the index3^73
of the separate pure-weight intersections. The exact nonsplitting conclusion
here is integral deck-equivariant splitting along these rational sectors.
A broader classification of integral MHS extensions is left open.

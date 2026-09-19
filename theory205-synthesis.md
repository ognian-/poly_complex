# Theory 205 — diamond syzygies and the first three-cell comparison

Theory205 executes Claims 205.1–205.192 and Works 19809–20000 in six
validated semantic phases.  It advances the exact K7/TL6 comparison by one
categorical degree: from filling individual one-cycles by two-cells to
computing relations among those two-cells and testing native three-cell
fillers.

## Main exact result

The 780 operation-witnessed TL6 commuting diamonds have boundary rank 345.
Their complete relation module therefore has rank

\[
\dim \ker\!\left(\partial_2:\mathbb Q^{780}\to\mathbb Q^{476}\right)
=780-345=435.
\]

This is not only a rational count.  A unit pivot minor gives an integral
saturation certificate, and the recorded 435 kernel generators have
coefficients in \(\{-1,1\}\).  Thus the native diamond boundaries span the
entire saturated integral cycle lattice of the TL6 graph.  Erasing operation
labels admits 84 spurious induced squares, while deleting one native diamond
reduces relation nullity from 435 to 434.

An independent octagon-dissection construction recovers the entire K7 face
profile

\[
(132,330,300,120,20,1).
\]

It identifies all 120 addressed three-faces:

- 36 associahedra of type \(K_5\);
- 72 pentagonal prisms \(K_4\times K_3\);
- 12 cubes \(K_3\times K_3\times K_3\).

The exact cellular maps satisfy \(\partial_2\partial_3=0\), with

\[
\operatorname{rank}\partial_2=199,
\qquad
\operatorname{rank}\partial_3=101,
\qquad
\dim\ker\partial_3=19.
\]

Every codimension-two incidence in a K7 three-boundary occurs once with each
orientation.  The finite Lean client retains all 1,980 addressed cancellation
pairs and proves their universal cancellation.

## Normalized lift and its ambiguity

A lexicographic unit-pivot normal form supplies a deterministic integral
section of the TL diamond boundary map.  It lifts all 300 K7 two-faces, with
1,275 diamond occurrences, support at most 23, and coefficients in
\(\{-1,1,2\}\).  Three alternative pivot orders change respectively 177,
133, and 110 representatives; every difference lies in the 435-dimensional
diamond-syzygy module.  This realizes the expected statement exactly:

\[
\{\text{lifts of a fixed boundary}\}
\quad\text{is a torsor over}\quad
\ker\partial_2^{TL}.
\]

The most informative surprise is that all 120 K7 secondary responses vanish
*strictly* for the normalized lift.  This is structural, not an empirical
coincidence: the lift factors through the transferred edge boundary,

\[
L=s\circ T_1\circ\partial_2^{K7},
\]

and therefore \(L\partial_3^{K7}=0\).  Lean proves this factorization lemma
generically.  Adding a single nonzero diamond syzygy to one two-face keeps
every degree-two boundary correct but activates a rank-one degree-three
response.  Hence strict collapse belongs to the normalization; it does not
mean that the receiver has no higher relation space.

## Native TL three-cells

Operation-level enumeration finds 2,038 commuting-triple witnesses and 611
distinct native cubes.  Their types are

\[
20\,LLL+312\,LLR+268\,LRR+11\,RRR.
\]

Every signed cube boundary is a six-diamond syzygy.  Their span has rank 421,
and the 611 cubes themselves have a 190-dimensional relation module.  Thus
the receiver's internal two-homology relative to commuting cubes is

\[
\dim\left(\ker\partial_2^{TL}/
\operatorname{im}\partial_3^{\mathrm{cube}}\right)
=435-421=14.
\]

The quotient has explicit integral representatives.  The numerical equality
\(14=C_4\) is retained as a candidate clue, not promoted to a Catalan theorem.
The rank-one perturbed K7 response is not cube-fillable; its exact residual is
the three-diamond chain \(d_{444}-d_{445}+d_{447}\).

Neighbor Temperley–Lieb identities were deliberately not installed as
three-cells.  The equality \(e_i e_{i+1}e_i=e_i\) alone does not supply the
full loop-weighted planar incidence needed to authorize such a cell.

## What the comparison now says

Two conclusions that previously risked being conflated are now separated:

1. The normalized K7-to-TL comparison is unobstructed through degree three:
   every source three-boundary maps strictly to zero.
2. The TL receiver is not exhausted by commuting cubes: it retains a
   14-dimensional noncubical higher-coherence quotient.

The first is a statement about a chosen chain-level comparison.  The second
is an intrinsic statement about the selected target receiver.  Neither
implies the other.

This also sharpens the Work2 ladder:

\[
\text{closed two-chain}
\;\neq\;
\text{freely attachable three-cell}
\;\neq\;
\text{receiver-native three-cell}.
\]

Lean kernel-checks the general chain-map, torsor, rank-nullity, normalized
collapse, and native-filler separation theorems.  The large finite ranks are
independently reconstructed exact facts and remain explicit hypotheses at
the formal boundary.

## Publication and search

The default `EnvLean` build imports all three Theory205 modules.  Its
environment exporter inventories 102 owned declarations and finds only the
accepted foundational axioms `propext`, `Classical.choice`, and `Quot.sound`.
No Theory205 formal source contains `sorry`, `admit`, a project axiom,
`native_decide`, `unsafe`, or `Prop := True`.

The append-only atlas delta adds 244 nodes, 244 edges, six higher cells, 44
proof/search routes, and eight residual signatures.  Eight executable
adapters expose relation-kernel reconstruction, K7 three-face incidence,
normalized lifts, lift-torsor comparison, native-cube enumeration, fill
adjudication, kernel boundary certificates, and residual registration.  The
206-row grammar delta and the full atlas reconstruct to semantic digests
`bcd98800155523f993de66e08f077e107f96919b012f2534e1ae6904c1586d95`
and
`75f27d1e6f48e5275087b6a4d5135237b8f863430c86e3c4710628eab0cb8b4e`.

## Ranked successor frontier

1. Construct the missing loop-weighted planar or neighbor-TL three-cells and
   determine how much of the 14-dimensional quotient they fill.
2. Test whether that quotient naturally carries the 14-state Catalan module
   suggested by its dimension, with hostile controls against numerology.
3. Extend addressed K7 incidence through its 20 four-facets and unique
   five-cell.
4. Seek an equivariant or otherwise intrinsic normalized section, and
   classify the address-dependent sections already constructed.
5. Compute the diamond/cube/residual sequence uniformly for TL\(_n\).
6. Move representative native cube boundaries and reusable finite-rank
   consequences into Lean.
7. Build operation-occurrence-resolved two-cells so neighbor TL and loop
   scalars have sufficient incidence to support native higher cells.
8. Feed the new relation kernels and fill quotients into abductive
   multiscale search without allowing automatic promotion.

The first lane is the recommended successor because the 14-dimensional
quotient is now an exact, small, receiver-internal target.  The other routes
remain present in the atlas rather than being frozen out.

> **Freeze evidence, not ontology.**

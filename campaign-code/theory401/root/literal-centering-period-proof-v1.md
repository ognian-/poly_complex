# Literal coefficient and period adapters

## Sign-character centering, with the coefficient ring retained

The actual elliptic base used in Theory369 has named generators A,B and
character chi(A)=-1, chi(B)=1. Let R be a commutative unital ring, with this
rank-one R-module action. A cocycle is determined by a=sigma(A), b=sigma(B).
The commuting relator says a-b=b+a, hence 2b=0. Conversely every such pair
defines a cocycle on the entire group by

    sigma(A^m B^n) = a (m mod 2) + n b.

Here m mod 2 is 0 or 1, including negative m. The alternating geometric sum
gives the first term; 2b=0 makes the sign on the second term immaterial.
Substitution in sigma(gh)=sigma(g)+chi(g)sigma(h) proves the formula for all
integers, so this is a presentation calculation, not an inference from a
finite word sample. Gauge by c changes (a,b) to (a-2c,b). Thus, with these
named generators,

    H1(Z^2,R_chi) = (R/2R) direct sum R[2].

The whole cocycle can be centered exactly when a belongs to 2R and b=0.
When nonempty the set of centers is the torsor c0+R[2]. Consequently a gauge
adapter must retain both the obstruction and the choice of center. These
statements are natural under coefficient maps together with their retained
generators; a coefficient map can kill an obstruction and does not establish
that it vanished in the original ring.

Over Z, R[2]=0, so the old a=1,b=0 example has the nonzero Z/2 class. Over
Z[1/2] it has the unique center 1/2. Over Z/4, a=0,b=2 has a divisible A
value but cannot be centered; a=2,b=0 has the two centers 1 and 3. In
characteristic two chi becomes trivial: both a and b survive and every
coboundary vanishes. The source's complex averaging formula assumes its
complex/probability coefficients. Its division by 2 or 4 cannot silently be
performed in these rings. This computes the actual sign-character receiver;
it supplies no higher target cycle or original Gale map.

The separate exact program enumerates all cocycles, gauges, orbit classes
and center torsors for eight residue rings and checks the explicit cocycle
formula on integer word pairs. These are hostile controls for the general
argument, not the proof of its universal quantifier.

## Actual 324-coordinate compact period formula

In the literal periodic cubical receiver, a degree-three address is

    4*(27*v0+9*v1+3*v2+v3)+slot,

with vi in Z/3 and slot ordered (012),(013),(023),(123). The coordinate
three-cycle for each slot has the 27 addresses with the unused coordinate
zero, with coefficient +1. The exact Python adapter compares all 324
addresses, 26244 translated addresses and all four sparse chains directly
against apoly/theory348_integral.py; each chain has zero actual boundary.

NativePeriodAdapter401.lean states the address and the literal 27-term sum
on Fin 324. Translation invariance makes each slot's values constant, so
its period is 27*f(address(0,slot)). It proves that an integral invariant
cochain cannot have period one. This strengthens the earlier isolated
27*a divisibility lemma with a finite coordinate adapter.

The coefficient and invariance assumptions are necessary. The rational
cochain equal to 1/27 on the slot's 81 addresses has period one and is
invariant. A single addressed integral face functional has period one but
is not invariant. Neither hostile alters the theorem's assumptions.

The Lean kernel proves the declared finite formula. The equality of that
formula with the Python receiver is the separately pinned exhaustive
computational comparison. Geometric identifications, native execution of
the formal proof, original topological maps and any torsor/splitting choices
remain separate obligations. No compound parent is closed by this adapter.

Authority: written coefficient classification; exact finite computational
controls; kernel-checked finite period formula under its explicit premises.
Automatic promotions remain zero.

# Candidate: the selected octic sector may have no exceptional summand

Status: root research candidate, not adjudicated or published. This is an
attempt to resolve an original receiver obligation, not a general assertion
about rational maps. Inputs are Theory295's literal group action and
Theory404's actual four-center resolution. The exact representation calculation
and independent review are still required.

At the Fermat fiber use pullback characters on the source coordinates
`(x,y,z;u,v,w;A,B,C,D)`. The inherited projector and deck invariance require

    (u,v,C,D)=(-n,-n,2n,2n), n odd,
    z+A=0, w+B=0 mod 8.

For a finite divisor z=0 on a plane Fermat curve, its eight H0 permutation
characters are `(a,-a,0)`, a modulo8. The analogous description holds for w=0
and for the eight points A=B=0 on T, with characters `(0,0,c,-c)`.
For H1 of a plane Fermat curve, all three entries are nonzero and sum to zero.
For primitive H2(T), all four entries are nonzero and sum to zero; the ambient
class has trivial character. The normal bundle does not twist a blowup
cohomology summand's character: complex orientation and the exceptional
hyperplane class are invariant. This point must be checked against the actual
lifted finite actions and the successive centers, including their permutations.

The prospective exclusions are:

1. First center, z=w=0: deck invariance forces A=B=0 on H2(T), excluding
   its primitive characters. The remaining ambient character is killed by
   the rho_C squared minus projector.
2. Second center, w=B=0: the finite w=0 divisor has u+v=0, whereas the
   selected character requires u+v=-2n, impossible for odd n.
3. Second center, z=A=0: in the H1(C_t) tensor H1(T restricted to A=0)
   summand, the selection gives w=2n, B=-2n and C=D=2n. Their sum on
   the Fermat curve is 2n, not zero. Its other two H2 summands have trivial
   C-action and are excluded by the minus projector.
4. Last center, the P1 over A=B=z=w=0: the finite w=0 divisor again excludes
   odd n. The two P1 cohomology contributions are both to be retained in
   the enumeration, even though each should be excluded.

Enumerate all 48,608 exceptional dimensions with these actual representations,
reconstruct the 24 surviving main tensor characters, and test changed projector
and omitted deck guards. If the exclusions hold equivariantly over the smooth
base, then p* of the selected target lies entirely in q* of the main source:
its exceptional correction is zero on this precise sector. One could then
deduce Gamma_* Gamma^*=64 id on that sector from the resolved morphism's
projection formula. Equal source/target rank would also control the reverse
composition on the selected 24-dimensional source. This would not assert
that identity for an unrestricted rational map.

The next separate test is whether the actual signed degree-896 surfaces have
a nonzero selected source component, and how that component compares with the
four initial classes A,B,C,D and the original 24 residue columns. A zero
exceptional summand would remove one obstacle; it would not by itself supply
the marking matrix, integral normalization, or an inverse equation algorithm.

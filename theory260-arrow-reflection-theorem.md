# An explicit elementary chain-valued cut comparison

This main argument constructs the elementary A2 reflection. It does not
construct the full admissible-cut equivalence of arbitrary finite posets from
the Theory259 corpus. Its native receiver is
`apoly/theory260_reflection.py`, on bounded finite exact rational cochains.
The algebraic formulas themselves work for complexes of modules over any
ring, since they use no division.

Let f:X→Y be a cochain map. Use the convention

    Cone(f)^n = Y^n ⊕ X^(n+1)
    d(y,x) = (dY(y)+f(x), -dX(x)).

Define S(f) to be Y→Cone(f), y↦(y,0). For g:Y→Z, define
T(g):Cone(g)[-1]→Y by (z,y)↦-y. The sign in T is essential. The
reflections reverse the orientation of the two-vertex arrow diagram; they
are not an unlabelled isomorphism of its incidence poset.

## The first round trip

Write T S(f)^n = Y^(n-1) ⊕ X^n ⊕ Y^n with coordinates (u,v,w).
Its differential and arrow to Y are

    d(u,v,w) = (-dY(u)-f(v)-w, dX(v), dY(w)),
    t(u,v,w) = -w.

Set j(v)=(0,v,-f(v)), r(u,v,w)=v and h(u,v,w)=(0,0,-u).
Direct substitution using dY f=f dX gives

    rj=1,  d j=j d,  d r=r d,  dh+hd=1-jr,  t j=f.

Thus (j,idY) is a strict natural map of arrow diagrams from f to TS(f),
objectwise a chain-homotopy equivalence. The displayed retraction alone is
not generally a strict map of arrow diagrams: t need not equal f r. It must
not be sold as a strict inverse functor on the unlocalized arrow category.

## The other round trip

Write S T(g)'s target in degree n as Y^n ⊕ Z^n ⊕ Y^(n+1), with
coordinates (y,z,v). Its differential is

    d(y,z,v) = (dY(y)-v, dZ(z)+g(v), -dY(v)).

The maps j(z)=(0,z,0), r(y,z,v)=z+g(y), h(y,z,v)=(0,0,-y) satisfy
the same SDR equations. In this direction (idY,r) is a strict natural
comparison ST(g)→g, since r(y,0,0)=g(y).

For a commuting square (a,b) between cochain maps, the cone map is the block
map (b,a[1]). Substitution shows that both displayed comparison maps commute
with these square maps. Hence they are natural in the full arrow diagram,
not merely coincidences of homology dimensions. Cone reflection preserves
objectwise quasi-isomorphisms: the short exact sequences defining the cones
give a map of homology long exact sequences, with isomorphisms on both outer
terms. Consequently S and T induce mutually inverse equivalences after
localizing arrow diagrams at objectwise quasi-isomorphisms.

## Why this matters here

This supplies actual intermediate complexes, differentials, arrows and
comparison homotopies where Theory259 retained a chain-valued comparison
request. It is a reusable elementary receiver, rather than a claim that every
poset cut or every atlas correspondence has become executable. It also gives
a concrete test for the new multi-step planner: reflect an actual cochain
arrow, expose the target chain with the degree reversal recorded, and apply
the existing contraction receiver. Degree labels cannot disappear during
that translation.

Native validation checks both round trips on every displayed degree, including
nonzero differentials, zero objects and negative degrees. Invalid cochain maps,
nonzero d² and floating inputs are rejected. These computations check actual
instances of the argument; they are not Lean proofs of a derived-category
equivalence. Classical Hodge and categorical Kähler effectivity remain open.

**Freeze evidence, not ontology.**

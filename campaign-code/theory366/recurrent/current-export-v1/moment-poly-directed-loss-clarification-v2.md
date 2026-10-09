# Directed pinch producer: complete integral loss clarification

This append-only clarification leaves the original directed cup proof and v1
advisory packet unchanged. The independent skeptical reconstruction reported
by root passes the ordinary integral argument. Native cellular/cochain maps,
choice fibres, correspondences and Floer response adapters remain pending.

Use the same actual X3, L0, positive orientations and explicit map g as in
`moment-poly-directed-cup-candidate-proof-v1.md`. Write t_i, t_ij and t_ijk
for the primitive oriented coordinate cycles, dual to the coordinate cups.
Since g* is injective, the lost classes are ker(g_*) in homology or
coker(g*) in cohomology, rather than ker(g*). The exact free ranks of these
lost groups in degrees1,2,3 are respectively3,5,83.

In degree1, g_*(t0) is the circle generator and t1,t2,t3 vanish. In degree2,
g_*(t12) is the sphere generator, while t01,t02,t03,t13,t23 vanish. The
selected coordinate classes have primitive period+1, so these statements
also give primitive integral splittings; the splittings are additive and
must not be treated as ring/topological inverses.

For the full top loss, use the actual pair (T4,X3). Here H4(X3)=0 and
H4(T4,X3)=Z^81. The fundamental class of T4 maps to the sum of its81
oriented cubical four-cells, a primitive vector. The homology exact sequence
therefore identifies a primitive rank80 lattice

    B = im(d4 of the ambient T4) inside H3(X3,Z),
    0 -> B -> H3(X3,Z) -> H3(T4,Z)=Z^4 -> 0.

The four coordinate three-tori t012,t013,t023,t123 give a marked section
of the last map. Thus, as integral abelian groups with these retained
choices,

    H3(X3,Z) = B direct-sum Z<t012,t013,t023,t123>.

This use of ambient d4 records cycles already in X3; it does not add a
native four-cell or fill those80 cycles inside the original carrier.
The explicit formula for g extends continuously to all of T4, so g_* kills
B. It maps t012 to the positively oriented generator [S1xS2], and kills
t013,t023,t123 by the displayed coordinate cup periods. Consequently

    ker(g_* on H3) = B direct-sum Z<t013,t023,t123>,  rank83.

The dual coker(g*) has the same free ranks3,5,83. All complements and the
map's coordinate/pinch choices remain data. Ordinary cohomology contains
no discarded H3 class in ker(g*), since g* is injective.

The current finite ring shadow checks the selected four-class subring and
wrong-variance/module-product hostile cases. It does not construct a full
native cellular matrix or compute an explicit integer basis of B. Those
are meaningful successor obligations; the full lost-class fibre and parallel
choice dependence must accompany such an implementation.

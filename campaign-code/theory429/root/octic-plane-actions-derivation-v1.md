# Exact cups and two distinct actions on the moving octic planes

Candidate for independent review, using the peer's six-class inverse only after
its independent primitive-normalization check. All planes are actual degree-one
reduced supports with three linear equations on the smooth two-parameter octic.

For two of these planes let m be the number of shared root labels. Their
intersection is P^(m-1), with P^(-1) empty. Villaflor,1812.03964v5, Corollary8.3,
gives intersection (1-(-7)^m)/8. In order m=0,1,2,3 this is 0,1,-6,43. The
self-intersection also follows directly from c2((1+H)^3/(1+8H))=43.
For the512 ordered planes their integral cup matrix is therefore

    G=(J512-(J8-8I8) tensor (J8-8I8) tensor (J8-8I8))/8.

Decompose each Q8 into the constant line and its seven-dimensional sum-zero
subspace. G has eigenvalue64 on the constant tensor and on the triple sum-zero
tensor, and zero on the other summands. Its rank is344, of which343 is primitive.
Equivalently G²=64G. The exact implementation verifies these identities and the
343 independent rectangular difference cycles.

Fixing two root labels and summing over the third gives h²: intersecting the
fourfold with the corresponding two hyperplanes factors the remaining binary
octic into eight distinct planes. This supplies actual integral cycle relations.
Every plane has degree1, so h² is primitive in the full integral H4 lattice and
has square8. The primitive projection of a plane is [P]-h²/8. Its pairing with P
is343/8, proving that its least denominator is exactly8. Unimodularity of the
full middle lattice then gives discriminant group Z/8 for its primitive
orthogonal complement. These facts are compatible with the old Milnor norm
index8, but equal quotient orders do not identify their marked lattices.

The six explicit inverse outputs W have zero total degree. Their cup matrix
is two copies of the block

    [[2816,0,1536],[0,512,0],[1536,0,1024]],

with determinant2^56 in total. They pair integrally with every plane. This does
not prove they lie in the full integral H4 lattice: four input rows have
denominator2 in the original64 coordinates. No saturation claim is inferred.

There are two different D4 actions on the first binary pair, and independently
on the second. At s=0 label the eight roots r*zeta8^a with r=exp(pi*i/8).
Fiber coordinate automorphisms x0->i*x0 and x0<->x1 act by

    a -> a+2,  a -> -a-1.

They preserve every fibre and its cup product. The root field of
s=-r^4-r^(-4) is instead continued by r->i*r and r->1/r while i stays fixed.
Writing even roots as i^k*r and odd roots as i^k/r gives parameter actions

    even a -> a+2, odd a -> a-2;
    even a -> a-1, odd a -> a+1.

The root cover is connected of degree8 and unramified over C minus{−2,2}; these
permutations describe its full D4 monodromy group. A particular based loop
still requires a path-to-label convention. The two displayed group actions
commute, as the implementation checks. Conflating them produced the rejected
v1 interpretation; v2 preserves that history and computes them separately.

For the two binary pairs the group has order64. All64 permutations preserve G.
The six-class span grows to rank20 under actual fiber automorphisms and to rank12
under parameter monodromy. These are exact ranks of classes, computed from their
pairings with all512 planes. The kernel of G is precisely cohomological
relations here: the primitive algebraic classes have positive-definite Hodge
pairing, and the ambient line is positive as well. Thus no numerically trivial
nonzero class is hidden by this pairing test.

These are new geometric producer spans, not original24/Pham coordinates. Their
intersection with the previous36-dimensional central catalogue, integral
saturation, combined action closure, and original parameter-action marking need
their own checks. The peer's completed moving rank2 equations remain intact;
the four other constant CM classes and general Hodge algebraicity are not
settled by this plane calculation.

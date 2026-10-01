# Theory345 — actual integral3-cells, signed cups, and the honest quotient

Baseline `098a568df5635a33613ebea6368ca7bc76ac10b4`, closed Theory344.
This native author role began only after the separate fresh blind packet was
frozen. The written derivations and bounded exact constructions below are
advisory for root adjudication; `automatic_promotions=0`. No old evidence,
atlas, grammar, or standing-client specification is rewritten here.

## 1. The newly adjoined receiver, not an ambient-filler relabeling

Let `T4=R^4/(3Z)^4`, oriented by `dx0 wedge dx1 wedge dx2 wedge dx3`.
Its cubical cells have origins `v in (Z/3)^4`, in historical lexicographic
tuple order, and increasing selected axes `I`. A cell is the actual image
of the unit product cube on those axes, with the other coordinates fixed
at v. Distinct origins and directed axis occurrences are retained, including
seams. This is a geometric CW attachment, not a vector declared to be a disk.

The new `X3` is the cubical **3-skeleton**. It contains the old graph and all
486 squares, and now ACTUALLY adjoins all324 addressed coordinate3-cubes.
No4-cell is adjoined. Its chain counts are

    (C0,C1,C2,C3) = (81,324,486,324),   C4=0.

The degree-d address is `binomial(4,d)*origin-index+axis-subset-index`.
The increasing-axis wedge fixes the orientation. For
`I=(i0,...,i(d-1))`, the actual upper/lower face maps give

    d[v,I] = sum_k (-1)^k ([v+e_ik,I without ik]-[v,I without ik]).   (1)

For3-cubes this has all six signed square occurrences. Opposite face deletion
commutes, so every two-step face occurrence appears twice with opposite sign:
`d^2=0` integrally, including all wraparound faces.

The native simplicial arrow subdivides `[v,I]` by every permutation w of I:

    J[v,I] = sum_w sign(w) sign(entered vertices)
                         [sort(v,v+e_w0,...,v+sum e_w)].            (2)

Native integer vertex IDs use the inherited geometric four-torus convention,
not the historical tuple-index order. Every bracket in(2) is a genuine
Freudenthal simplex; entered-to-sorted permutation signs retain seam
orientations. Interior faces cancel in pairs and the outside faces reproduce
(1), hence `dJ=Jd`. There are six distinct tetrahedra per attached cube and
1944 distinct tetrahedra altogether. They and all their faces form the actual
subdivision of X3, with counts

    (81,1134,2916,1944).

This is NOT the full native Freudenthal3-skeleton of T4, whose counts are
`(81,1215,4050,4860)`. The missing simplices use four selected coordinates
inside a4-cube; they are not automatically source cells. Compatible cellwise
subdivision is a homeomorphism of the described geometric carrier, so it
preserves integral homology, not just rational Betti numbers.

Coordinate translations act freely. Entered brackets before and after
translation differ by exactly the new sorted-basis sign. Thus(2) is
equivariant in degree3 as well as the inherited lower degrees. The new checker
verifies all324*81=26244 cube/action squares, not only the identity action.

## 2. An integral deformation certificate through degree2

On one oriented three-edge circle, write o for vertex0, ell for its full
positive loop, and h(v) for the nonseam path `0->1->...->v`. Define

    P0(v)=o,       P1(e(t))=1_(t=2)u,
    I(o)=vertex0,  I(u)=ell.

Direct subtraction on each vertex/edge gives

    dh+hd=Id-IP,       PI=Id.                                (3)

For the fourfold tensor complex define

    K = sum_(a=0)^3 (IP)^tensor a tensor h tensor Id^tensor(3-a),

with `(-1)^(preceding edge count)` when h is inserted. The mixed differential
terms cancel in adjacent tensor summands, while their remaining terms
telescope. The result is the **integral** identity

    dK+Kd=Id-I P,      P I=Id,      Pd=0.                    (4)

The minimal degree-d complex has one generator for each increasing d-axis
subset and zero differential. Explicitly P counts cells simultaneously at
the selected seams; I sends that generator to the entire coordinate d-torus
through0 (3^d positive cells).

For source degrees0,1,2, K lands in degrees1,2,3 **actually present in X3**.
For any integral2-cycle c,

    c-I P(c)=d3 K(c).                                      (5)

Conversely P annihilates every d3 boundary and evaluates the six plane cycles
as the six standard integral basis vectors. Hence P and I induce inverse
isomorphisms, without rational division or saturation assumptions:

    H0(X3;Z)=Z,   H1(X3;Z)=Z^4,   H2(X3;Z)=Z^6.             (6)

The six H2 representatives are

    t_I = sum_(v_i,v_j=0..2; other coordinates0) [v;(i,j)],

for `I=(01,02,03,12,13,23)`, each a positively oriented9-square torus.
Their P coordinates prove primitivity and independence. Equation(5) gives
an addressed integral3-filler of every remaining zero-class2-cycle. This is
the precise new transition from Theory344's H2=Z^246: the primitive rank240
cube-boundary subgroup has become an ACTUAL boundary subgroup, while the
six plane classes survive. Its redundancy of324 occurrences is preserved.

Independent integer matrices reconstruct(1) without calling the production
differential. Their nonzero Smith entries are all1, with boundary ranks

    rank d1=80,   rank d2=240,   rank d3=240.                (7)

Thus the images are primitive in the corresponding integral cellular groups.
This supplies an alternate torsion-free proof route; the constructive
primitive splitting(4)–(5) remains the primary explanation, not an erased
rank-only receipt. Reduction mod3 preserves these three boundary ranks.

## 3. Why H3 is Z^84, not the full torus's Z^4

The source has3243-cells and no4-cells, so

    H3(X3;Z)=ker d3=Z^84.                                  (8)

A subgroup of a finite free integral group is free. The Euler check is
`81-324+486-324=-81=1-4+6-84`.

For explanation, separately allow the81 AMBIENT4-cube addresses of T4. The
same tensor identity on degree3 reads

    c-I P(c)=d4 K(c)  for a closed3-chain c,                (9)

but its K(c) lies in the AMBIENT receiver, not X3. Its resulting d4K(c) is
a3-cycle of X3, not a source boundary. The ambient four-boundary image is
primitive of rank80: the full tensor contraction gives H3(T4;Z)=Z^4 and
H4(T4;Z)=Z; independently the 324x81 d4 matrix has80 nonzero Smith entries,
all1. Projection P gives a split coordinate3-torus complement of rank4.
Consequently

    H3(X3;Z) = im(d4_ambient) direct-sum Z^4.

In cohomology, the four triple seam products below span the coordinate
summand, not all of H^3(X3;Z)=Z^84. No source fundamental4-class exists.
The public boundary, contraction, native-cell and cup interfaces reject the
degree4 cast; explicitly named ambient helpers preserve the separate role.

## 4. Signed cup representatives, including native comparison

The tensor interval Alexander–Whitney diagonal is
`Delta e(v)=v tensor e(v)+e(v) tensor(v+e)`. Reordering the four factor
diagonals gives, for disjoint axis partitions `I=L union R`,

    Delta[v,I] = sum_(L,R) (-1)^(# {(r,l):r<l})
                                  [v,L] tensor[v+sum_(l in L)e_l,R]. (10)

The shifted right origin and Koszul sign are both essential. The one-factor
diagonal is a chain map, and tensoring proves(10) is a chain map. Direct
checks cover all1215 source cells. In particular it gives the full
nonclosed-cochain Leibniz law

    delta(a cup b)=delta a cup b+(-1)^p a cup delta b.       (11)

Let a_i be the integral seam1-cochain: it is1 on an axis-i edge exactly when
`v_i=2` and0 otherwise. Square incidences cancel its two opposing values,
so it is closed. On a coordinate d-cell define the seam d-cochain mu_I to
be1 precisely when its axes are I and all selected origins equal2. Equation
(10), with disjoint selected axes, proves the actual cochain identities

    a_i cup a_j = sign(i,j) mu_sort(i,j),
    a_i cup a_i =0,
    a_i cup a_j cup a_k = sign(i,j,k) mu_sort(i,j,k).        (12)

Their pairings with the named2/3-torus representatives are integral Kronecker
delta matrices. Therefore mu_ij, not merely their ranks, give the exact H2
dual basis. Triple products lie in the four-coordinate H3 summand described
above; they do not erase the other80 top classes.

There is also a receiver-local signed simplicial comparison. For a sorted
native edge `(u,v)`, use its unique unit-cube integer lift and define

    alpha_i[u,v] = ((lift(v)_i-lift(u)_i)-(v_i-u_i))/3.      (13)

The numerator is an actual multiple of3, and triangle deletion shows these
seam cochains are closed. Evaluate the sorted simplicial AW word product
on the entered/sorted subdivision(2). For EVERY ordered distinct-axis word
of lengths1,2,3 and every source cell of that degree, the signed value equals
the corresponding cellular seam cochain in(12). The14904 exact comparison
columns retain all permutation and seam signs. This is a comparison on the
specified named representatives; it does not claim every arbitrary cellular
cochain is literally the same as an independently chosen simplicial cochain.

## 5. The ambient intersection pairing, with its missing source guard explicit

X3 itself has no oriented4-fundamental cycle and its degree4 cup group is0.
It therefore does NOT acquire a native4-dimensional H2 intersection form by
attaching only3-cells. We separately compare the smooth coordinate-plane
representatives t_I in the actual ambient T4.

Complementary planes meet at the origin, with local sign `sign(I followed
by J)` in the named orientation. Noncomplementary planes share an unused
coordinate; a small translation in that coordinate separates them inside
T4. This translated representative need not lie in X3, which is precisely
why the calculation is labelled ambient. In ordered basis `(01,02,03,12,13,23)`
the only nonzero pairings are the symmetric complementary pairs

    (01,23):+1,     (02,13):-1,     (03,12):+1.             (14)

An independent native cup check uses the actual ambient fundamental chain:
81 oriented4-cubes subdivide into1944 signed4-simplices, whose boundary is
zero. The Poincare dual of t_I is
`sign(I,I-complement) mu_(I-complement)`. Evaluating every one of the36
products of these exact simplicial representatives on that fundamental
chain reproduces(14), including all zero pairs. The integral matrix is
unimodular, with determinant-1 and three hyperbolic blocks. This certificate
is explicitly a FULL4-torus comparison; `adjoined_four_cells=0` remains true
for the source. No smooth/projective elliptic-product algebraic cycle or
Hodge comparison map is supplied by this topological calculation.

## 6. The actual cellular quotient, with degree and locality separated

The free coordinate-translation action of `(Z/3)^4` has honest quotient
`Y3=X3/(Z/3)^4`, the cubical3-skeleton of `R^4/Z^4`. It retains CW cells even
though its loops have repeated endpoint vertices; periods1 is NOT passed
to a distinct-vertex Freudenthal decoder. Its cell counts are `(1,4,6,4)`.
The cubical face pairs coincide in the quotient with opposite signs, so all
cellular differentials are zero. Its commutator2-cell and coherent cube
attachments are actual quotient maps, not a bare bouquet with fake disks.

The cellular quotient q sends each addressed d-cell to the same oriented
axis-labelled quotient d-cell. T sends that quotient cell to ALL81 distinct
origin lifts. These are actual covering maps and full cellwise transfer:

    q d=d q,       d T=T d=0,       q T=81 Id               (15)

in every cellular degree. The local fibre size is always81, not9 for a
square nor27 for a cube. On the minimal homology generators, however,

    q_* t_I=3^d [I],         P T[I]=3^(4-d)[I].             (16)

The first counts the3^d cells of the coordinate torus through0; the second
counts the selected seam lifts among the81 local lifts. Their product is81.
These are different quantities, neither a permission to divide a class by
the covering degree nor an erasure of cell occurrences.

There is a further TOP-DEGREE guard: `P T3=3I` is only the minimal projection
of the transfer, not its entire native H3 class. T3[I] is the sum of the
three parallel coordinate3-tori at complementary coordinates0,1,2. Thus

    T3[I]-3t_I is a nonzero81-cell3-cycle of X3.             (16a)

It has zero P coordinate and zero quotient image, and an actual AMBIENT
4-cube filler, but no source4-cell can fill it. The receiver preserves all
four such top-transfer kernel corrections and their addressed ambient
fillers. Only through degree2 does the transfer reduce to the exact minimal
homology multipliers `(81,27,9)`; the degree3 multiplier3 describes projection
alone. Forgetting these corrections would erase part of the80 surviving
top classes while still satisfying the numerical product81.

In degree2 the new primitive source basis is six t_I. Thus

    q_*:H2(X3;Z)->H2(Y3;Z) is9 I6,
    ker q_*=0,   image=9Z^6,   coker=(Z/9)^6.               (17)

The old rank240 kernel from the square-only source is now killed by native
3-cells, but its nonprimitive image defect remains. An independent integer
Smith test of this map gives six9 entries. Over Q it is invertible; over F3
its rank is0, not6. No hidden universal-coefficient term changes that:
H1 of both carriers is torsion free. In degree3, equations(9) and(15) give
`q_* c=27P(c)`; its image is27Z^4, its kernel is the retained80 ambient
four-boundary classes, and its cokernel is `(Z/27)^4`.

The bare bouquet still cannot receive the square attaching disk: its reduced
free-group word `i j i^-1 j^-1` is nontrivial. A zero degree2 chain extension
does not repair that geometric obstruction. Nor is division of(17) an
integral cellular fold: a single square would acquire coefficient1/9.

## 7. Hostile controls, scope, and executed validation

The literal receiver binds every cube address, every increasing orientation,
the fixed coefficient Z, periods, source degree, and role/authority guards.
Missing, duplicated, reordered, reversed, Boolean/nonintegral and degree4
recipes reject before construction. A consistently reoriented basis would
be a different valid description, not a claimed mathematical impossibility;
reversing only the native filler with incidence held fixed fails `dJ=Jd`.

A missing cube is NOT automatically a new H2 obstruction. The boundary of
one ambient4-cube gives a relation among eight addressed3-cube boundaries:
any chosen missing column is an integral sum of the other seven. Removing
that cube leaves im d3 (and H2=Z^6) unchanged but reduces top H3 to rank83
and destroys the frozen81-lift cover recipe. The tests retain this explicit
counterexample to a rank-only missing-cell detector. The ambient4-cell used
to exhibit this relation is still not adjoined to the source.

The ten fresh tests cover independently reconstructed incidences/subdivision,
integer Smith entries and mod3 ranks, primitive fillers, missing/reversed
cell controls, nonclosed odd-sign cup Leibniz, signed native cup/intersection
evaluation, honest fold and local transfer with nonzero top-degree kernel
corrections, and literal authority guards.
The launcher is:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly \
/home/ogi-agent/.local/bin/glibc-local-run \
/home/ogi-agent/.local/sage-10.9/bin/python -m unittest discover \
-s /home/ogi-agent/github/poly_complex/tests -p test_theory345_overlap.py -v
```

Authority: full elementary receiver-local integral derivations and fresh
exact finite checks, with independent Smith/subdivision reconstruction.
Not Lean/kernel verification, arbitrary actions/buildings, a global rigidity
map, a projective or Hodge algebraic-cycle producer, a solid/condensed limit,
or a broad standing benchmark discharge. Root reviews and adjudicates any
publication. The strongest continuation is an actual named source-to-target
cycle/class map or a deliberately adjoined4-cell receiver, not renaming X3
as the full torus.

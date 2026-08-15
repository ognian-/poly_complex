# Work 71 — cluster, tropical, Gröbner, and moduli-space repair

Status: complete and independently adversarially reviewed; one theorem-scope
finding fixed.

This Work gives the proposed associahedral identifications their strongest
typed form.  The finite cluster/tree maps are exact.  The full tropical fan,
positive tropical subfan, and full Gröbner fan remain distinct.  All fifteen
retain-four morphisms from the fixed six-point chart are explicit, but the
declared Work-55/Work-65 intertwining trial fails by exact Jacobian and
the selected contractible chamber cannot test the nontrivial global
monodromy.

Artifacts:

- `apoly/cluster_moduli_bridge.py` — immutable split/tree, initial-form,
  chamber-face, forgetful-map, and obstruction certificates;
- `experiments/exp86_cluster_moduli.py` — 73 exact and adversarial checks with
  independent leaf-insertion, split, initial-form, and boundary oracles;
- this Work log.

## 1. Three explicit fourteen-element sets

The polygon convention labels the side from vertex `i` to `i+1` by `i`.
Cutting along a diagonal therefore gives a declared circular split of the six
side labels.  With that convention, the code constructs literal mutually
inverse correspondences among:

```text
14 labelled hexagon triangulations,
14 type-A3 clusters of noncrossing diagonals,
14 cyclic-planar six-leaf trivalent-tree split systems.
```

An independent leaf-insertion oracle obtains `1,3,15,105` labelled trivalent
trees on three through six leaves.  Their 105 maximal compatible split systems
are all distinct, and the circular-interval test selects exactly the same 14
rows as the triangulation map.  The induced exchange graph has 21 edges and is
cubic.

This is a finite combinatorial bijection.  It is not a coordinate-linear
identification of all the surrounding fans.

## 2. Positive tropical is a strict subfan of full tropical

There are 25 nontrivial split rays and 105 labelled trivalent-tree types.  For
each tree the module constructs an exact integral tree metric and checks all
15 three-term Plücker quadrics.  Each quadric has at least two minimum-weight
terms, so all 105 representatives lie in the full tropical `Gr(2,6)` fan.

The signed minimum test defining the selected positive part succeeds for
exactly the 14 cyclic-planar tree types.  A representative nonplanar tree is
still tropical but has a same-sign minimum obstruction to positivity.  A
generic ambient weight instead gives one monomial initial term in each of the
15 quadrics and is not tropical.

Thus the checked inclusions are

```text
14 cyclic-planar positive tree cones
       ⊊ 105 full tropical tree cones
       ⊂ the nine-dimensional quotient ambient Gröbner fan.
```

The last ambient fan is not enumerated and no number of its maximal Gröbner
cones or initial ideals is claimed.

## 3. One real associahedral chamber

Noncrossing subsets of the nine hexagon diagonals give 45 nonempty faces and
93 cover relations:

```text
14 vertices, 21 edges, 9 facets, 1 three-cell,
plus the empty face when the complete face lattice is requested.
```

This is the face poset of one closed chamber in
`Mbar_(0,6)(R)`.  The certificate stores that precisely one of the 60 chamber
closures is selected.  It never identifies the whole real moduli space with
one polytope.

Devadoss's chamber theorem, Speyer--Sturmfels's tree-fan theorem,
Speyer--Williams's positive-tropical theorem, Kapranov's Chow-quotient
isomorphism, and the extension of forgetful morphisms to stable compactified
curves remain named imported inputs at the Work-68 source boundary.

## 4. All fifteen retain-four maps

Fix the complex six-point chart

```text
(z0,z1,z2,z3,z4,z5) = (infinity,0,1,u,v,w).
```

For every four-element subset `{a<b<c<d}`, the module computes the exact
cross ratio in Work 65's convention.  All 15 rational functions are
nonconstant.  The first is literally the Work-65 coordinate, and an
independent hard-coded formula table verifies all of them.

Every one of the chamber's 45 strata is then restricted along every map.
The resulting 675 images are classified by the induced stable two-two split.
On this cyclic real chamber they land only in the open interval, `lambda=1`,
or `lambda=infinity`; the crossing `lambda=0` boundary does not occur.  Open
complex formulas, compact complex stable maps, and the selected real face
poset are stored as three separate loci.

## 5. Exact negative Work-55/Work-65 screen

The declared viable trial substitutes

```text
a=u,       b=v
```

in each of the 14 Work-55 triangulation potentials.  If such a potential
factored through one retain-four cross ratio `lambda`, then
`dP wedge d(lambda)` would vanish.  For every one of the `15*14=210`
map/potential pairs, the implementation finds and stores a nonzero exact
Jacobian minor.  Hence none factors through the corresponding one-dimensional
forgetful coordinate under this declared chart trial.

The selected real chamber is contractible, while Work 65's loop `gamma_0`
acts nontrivially on projective Legendre `H1` by

```text
[ 3   2 ]
[-2  -1 ].
```

Restriction to that chamber has trivial monodromy and therefore cannot
witness or reproduce the nontrivial global `gamma_0` action.  This does not
rule out a morphism between the restricted (trivializable) local systems.
Moreover, scalar Work-55 filtration data are not local-system transport data.

The Jacobian minors rule out only the declared chart factorization.  They and
the chamber calculation do not rule out pulling the Work-65 local system back
along a full complex forgetful morphism.  That larger comparison is retained
as an exact nonclaim.

## 6. Reproduction and adversarial controls

Run in Environment A:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-exp86-pycache \
  python -u experiments/exp86_cluster_moduli.py
```

The gate passes `73 PASS, 0 FAIL`.  Its independent controls include leaf
insertion, circular-split recognition, Plücker minimum/sign calculation,
face-poset covers, all rational cross-ratio formulas, all 675 restricted
strata, and all 210 Jacobian minors.  It rejects a noncyclic split, incompatible
tree, inexact/corrupted initial form, whole-space chamber promotion, malformed
retained labels, corrupted cross ratio, and forged intertwiner.

Proportional regressions pass unchanged:

```text
Work 55 / exp70: 56/56
Work 65 / exp80: 82/82
Work 68 / exp83: 80/80
```

## 7. Exact nonclaims

Work 71 does not prove:

- that the full tropical fan or full Gröbner fan is the associahedron;
- that the 14 positive cones are all initial ideals;
- that GKZ heights are cross ratios;
- that the whole real `Mbar_(0,6)(R)` is one polytope;
- that Work-65 `M_(0,4)` is a Fock--Goncharov fixed-surface moduli space;
- a Work-55 filtration/Work-65 local-system intertwiner; or
- that the negative chart trial forbids every full-complex pullback.

## 8. Independent adversarial review

Complete.  A second Prüfer-code/tree-distance reconstruction confirmed the
`105/14` tree split, Plücker sign convention, side-label offset, `45` faces
and `93` covers, all fifteen affine cross-ratio formulas, all `675` stratum
images, and the `210` nonzero Jacobian witnesses.  The review caught one
material overstatement: contractibility of the selected chamber makes its
restricted monodromy trivial but does not forbid morphisms between restricted
trivializable local systems.  The module, experiment, and Sections 1 and 5
were narrowed to say only that this chamber cannot witness the nontrivial
global `gamma_0` action.  The repaired 73-check gate and all three regressions
pass.

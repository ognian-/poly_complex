# Work 75 — typed `Phi` fibres, weighted boundary moduli, and the spectrum screen

Status: complete and independently reviewed after repair of the public
geometric-section certificate.

This Work tests whether the three proposed equal-`Phi` phenomena are objects
of one category.  They are not at their present scopes.  Work 59 supplies a
finite move groupoid, Work 65 supplies a based realization loop groupoid with
a rank-two local system, and Work 58 supplies categorical boundary data plus
an algebraic solution scheme.  Each has an honest functor to a typed discrete
scalar category, but no cross-source arrows or equivalence are manufactured.

The predeclared boundary enlargement is nevertheless positive.  Independent
central insertion weights

```text
a -> u X,                 b -> v X
```

retain formal `a,b` after gluing.  The Fibonacci solution is a reduced finite
etale degree-two Galois scheme; only its positive root carries the checked
Work-58 boundary datum.  This algebraic enrichment is not a categorical
rigidity theorem.  The spatial-refinement lane exits negatively with the
exact missing flow/Burnside data, not with a relabelled Eilenberg--Mac Lane
control.

Artifacts:

- `apoly/phi_fiber_types.py` — typed scalar functors, the finite normalized
  nerve, the based realization presentation, and the spatial-data inventory;
- `apoly/boundary_moduli.py` — weighted state evaluation, exact solution
  schemes, the selected weighted-record identity subgroupoid, and the
  cross-source comparison;
- `experiments/exp90_phi_fibers.py` — 87 deterministic exact checks and
  predecessor regressions;
- this Work log.

## 1. Three source types and one discrete target type

A scalar point stores its coefficient domain, ordered variable tuple, and
exact polynomial expression.  Its constructor checks actual membership in
exactly `ZZ`, `QQ`, or `QQ(sqrt(5))`; it rejects rational functions,
undeclared symbols, parser collisions, inexact values, and string-parsed
expressions.  Equality therefore cannot silently identify `QQ[a,b]` with
`QQ[a,b,c,d]`, even when printed expressions happen to resemble one another.
A scalar-forgetting functor records every source object and arrow and verifies
that each arrow fixes its scalar.

The resulting diagram is deliberately only

```text
Work-59 M0 groupoid  --------> typed discrete scalar category
Work-65 based loops  --------> typed discrete scalar category
weighted records     --------> typed discrete scalar category.
```

The three structural coefficient maps into the common ring
`QQ[a,b,c,d]` are explicit:

```text
QQ[a,b]             -> QQ[a,b,c,d],       a |-> a, b |-> b,
QQ[alpha,beta]      -> QQ[a,b,c,d],   alpha |-> a, beta |-> b,
QQ[a,b,c,d]         -> QQ[a,b,c,d]                 (identity).
```

The complete source functors are base-changed through these maps.  For the
finite groupoid, identity, inverse, and every composition are exhausted.  For
the presented realization group, the generator images and puncture relator
are recomputed.  The selected boundary subgroupoid has its complete identity
and composition table.

There is no horizontal functor between the three source categories.  Mapping
several objects to one scalar point is not full, faithful, essentially
surjective between sources, or a categorical fibre equivalence.

## 2. The finite Work-59 groupoid

The named Work-59 category has 14 objects, 18 arrows including identities,
and 12 connected components.  Its normalized nerve through degree three has
chain counts

```text
C0,C1,C2,C3 = 14,4,4,4
rank(d1,d2,d3) = 2,2,2,
```

and every nonzero Smith factor is one.  Thus the displayed low integral
homology is

```text
H0 = ZZ^12,             H1 = 0,             H2 = 0.
```

All object stabilizers are trivial.  The three Work-59 equal-scalar
separators remain exactly

```text
(T0,T9),                (T2,T10),            (T5,T11).
```

Each pair lies in two different components.  This is a cross-component
statement for the declared move family; no larger family is supplied, and no
claim is made that a future enlargement cannot connect them.

## 3. The Work-65 realization fibre

The ordered cross-ratio base has the based puncture presentation

```text
<gamma_0,gamma_1,gamma_infinity |
 gamma_0 gamma_1 gamma_infinity = 1>.
```

The exponent boundary is the primitive column `(1,1,1)^T`.  Its displayed
presentation 2-complex—not the infinite normalized group nerve—has

```text
H0 = ZZ,                H1 = ZZ^2,            H2 = 0,
stabilizer = F2.
```

The retained local system has rank two.  In the fixed Work-65 projective
basis the three matrices are

```text
gamma_0        [[ 3, 2],[-2,-1]],
gamma_1        [[ 1, 0],[-2, 1]],
gamma_infinity [[ 1, 2],[ 0, 1]],
```

whose product is projectively the identity.  Every loop fixes the ordered
colors and `Phi=a*b*c*d`, while `gamma_0` moves the selected primitive slope
from `(0,1)` to `(2,1)`.  Scalar forgetting therefore discards genuine
rank-two monodromy; it is not a rank-one hypergeometric local system and not
the Work-59 finite groupoid.

## 4. One controlled boundary enlargement

Before solving, the enlargement was fixed to independent central insertion
weights `u,v`.  No module object, nonregular boundary vector, associator,
cylinder, or observable was changed.  For fusion parameter `n` and
categorical dimension `d`, pairing a weighted monomial gives

```text
<(1,d),(uX)^i (vX)^j> = (u*d)^i (v*d)^j.
```

Demanding the formal polynomial therefore imposes

```text
d*u=a,                  d*v=b.
```

For Fibonacci, the full scheme over `QQ[a,b]` is

```text
d^2-d-1=0,              d*u-a=0,              d*v-b=0.
```

Its lexicographic Groebner basis is

```text
u-a*d+a,                v-b*d+b,              d^2-d-1.
```

The discriminant is five, and an explicit Bezout identity between
`d^2-d-1` and `2d-1` proves that the degree-two scheme is reduced and etale.
It has no two sections over `QQ[a,b]`.  After the explicit quadratic base
change to `QQ(sqrt(5))[a,b]`, its two geometric sections are the
Galois-conjugate roots

```text
d=(1+sqrt(5))/2,        d=(1-sqrt(5))/2.
```

Only the positive section carries the complete checked Work-58 datum.  The
negative section is an exact algebraic solution, not a newly constructed
boundary category.

For each externally chosen pointed cocycle, `d=1` and the scheme is one
reduced rational section `u=a,v=b`.  The two pointed cocycle choices remain
separate categorical inputs; the scalar equations do not classify them.

The gate verifies all 25 monomials with `0<=i,j<=4`, a nontrivial
multiplicativity identity, and the selected face polynomial.  Formal `a,b`
survive because the new weights carry them.  The unweighted Work-58 control
still has `a-b` in its kernel.

## 5. What the selected boundary subgroupoid says

The currently selected categorical records consist of the positive Fibonacci
datum and the two externally chosen pointed cocycles, each with its chart,
coefficient ring, weights, multiplicity, source section, and scalar tag.  The
only constructed arrows are their identities, so the selected three-record
subgroupoid has

```text
H0 = ZZ^3,              H1 = 0,               H2 = 0,
selected stabilizers = trivial.
```

No ambient boundary groupoid, ambient morphism family, or full automorphism
group has been constructed.  The degree-two Galois solution scheme and this
selected identity subgroupoid are different objects.  In particular, a
reduced point, a finite arithmetic orbit, a selected-record stabilizer, and
categorical rigidity are not interchangeable classifications.

After the explicit maps to `QQ[a,b,c,d]`, precisely `T0,T9` from Work 59 and
the three selected weighted records have scalar `a*b+a+b+1`.  Work 65 maps to
the distinct scalar `a*b*c*d` in that same target.  The low-homology profiles
remain

```text
M0 nerve              (12,0,0),
selected subgroupoid   (3,0,0),
realization 2-complex  (1,2,0).
```

No cross-source arrow follows from this comparison.

## 6. Spatial refinement stops at missing structure

The Work-68 Lipshitz--Sarkar pin starts from the paper's framed Khovanov flow
category.  Work 59 stores chain generators and differentials, a filtration,
filtered maps/homotopies, and spectral-sequence pages.  It does not store the
required signed zero-dimensional moduli points, higher moduli manifolds with
boundary decompositions, neat embeddings, coherent framings, Burnside
correspondences, or coherent face 2-isomorphisms.  Seven missing data classes
are retained in the certificate.

Only the underlying chain-rank and free-homology profile is recorded.  The
differential matrices and filtration are not serialized in that profile, and
no `HZ`/Eilenberg--Mac Lane realization is constructed.  Consequently there
is neither a relabelled control spectrum nor a Lipshitz--Sarkar refinement,
and no `Phi` spectrum is constructed.

## 7. Reproduction and adversarial controls

Run in Environment A:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-exp90-pycache \
  python -u experiments/exp90_phi_fibers.py
```

The repaired gate passes `87 PASS, 0 FAIL`, including the `46/46` Work-58,
`147/147` Work-59, and `82/82` Work-65 regressions.  Independent routines
rebuild the nerve boundaries and Smith factors, the puncture presentation
boundary, all Groebner bases, the etale Bezout identity, and the weighted
monomial panel.  Controls reject coefficient-domain violations,
nonpolynomials, undeclared or colliding names, inexact or text expressions,
bad simultaneous substitutions, incompatible ring maps, incomplete functor
law tables, a forged realization relator, a rank-one local system, false
splitting fields, relabelled or flag-swapped geometric sections, a spurious
pointed root, a negative-root categorical record, ambient-stabilizer and
rigidity promotions, invented cross-source arrows, reordered or duplicated
missing data, and forged `HZ` or spectrum flags.

## 8. Exact nonclaims

Work 75 does not prove:

- a common comparison category containing arrows between all three sources;
- that the three Work-59 separators remain disconnected under every larger
  move family;
- categorical rigidity, existence, or equivalence for the negative
  Fibonacci algebraic section;
- a classification of boundary algebras, module categories, or nonregular
  boundary vectors;
- that arithmetic Galois conjugacy is categorical equivalence;
- a framed flow category, Burnside functor, Lipshitz--Sarkar construction, or
  new stable homotopy invariant; or
- an `HZ`/Eilenberg--Mac Lane realization of the recorded rank profile; or
- that any such future control would be a spatial refinement of `Phi`.

## 9. Independent adversarial review

The first read-only replay passed `248/249` independent probes but refused
sign-off because the public `GeometricBoundarySection.verifies()` checked its
field and equations without binding its name and Work-58 flag to the selected
root.  It therefore accepted a negative root relabelled as categorical, a
positive root with its flag removed, arbitrary name swaps, and a spurious
pointed `d=-1,u=-a,v=-b` branch, even though the enclosing certificates
correctly rejected those mutations.

The repair binds every public section to its exact canonical tuple of fusion
parameter, name, base-change map, coefficient ring, root, weights, and
Work-58 flag.  `exp90` now contains a direct four-forgery control and passes
`87/87`.  The final reviewer replay passes the unchanged `249/249` harness
plus `61/61` additional name/base-change/ring/root/weight/flag mixtures.  It
also independently replays all M0 identity, inverse, and composition laws;
the presented realization relator and monodromy; quadratic splitting,
Bezout etaleness, and Galois exchange; boundary identity-subgroupoid scope;
cross-source collision attacks; and the exact ordered spatial-data deficit.
The explicit Work-58, Work-59, and Work-65 predecessors pass `46/46`,
`147/147`, and `82/82`, respectively.  No blocker remains.

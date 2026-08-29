# Theory 23 — Jacobian–Trace–Vanishing Adapter Coherence

Status: promoted theory from Works 355–369. Date: 2026-08-29.

## 1. The promoted theorem

The campaign identifies a common algebraic mediator without identifying all
of its surrounding carriers. Let

```text
A = O/(F_1,...,F_n)
```

be a zero-dimensional local complete intersection with an oriented regular
parameter system, and put

```text
J_F = det(partial F_i / partial x_j).
```

Grothendieck residue gives a perfect pairing on `A`, and the finite-algebra
trace is residue weighted by the Jacobian:

```text
<a,b>_res = Res(ab),
Tr_A(m_h) = Res(h J_F),
Tr_A(1)   = Res(J_F) = length(A).
```

For a holomorphic hypersurface germ `f` with an isolated critical point,
take `F=grad(f)`. Then `J_F=Hess(f)` and the Jacobian algebra

```text
Jac(f) = O/(partial f)
```

has dimension equal to the Milnor number. Milnor's theorem therefore gives

```text
Tr(1) = Res(Hess(f)) = dim Jac(f) = mu(f)
      = rank reduced middle homology of the Milnor fiber.
```

This is the **Jacobian–Trace–Vanishing Adapter Coherence Theorem**, identifier
`jacobian-trace-vanishing-adapter-coherence`.

The equality is stronger than a coincidence of independently computed
numbers on the algebraic side: trace and residue use the same finite algebra,
Jacobian class, and perfect pairing. The topological attachment currently
lands at rank. No natural chain equivalence between the Koszul/Jacobian
carrier and geometric vanishing cycles has been supplied.

## 2. Monogenic trace duality is the one-dimensional face

For a monogenic finite separable extension

```text
B = A[s]/(P(s)),
```

the derivative controls all of the following:

```text
different ideal       (P'(s)),
inverse different     P'(s)^(-1) B,
trace-dual lattice    {x : Tr(xB) lies in A},
discriminant          det(Tr(s^(i+j))),
residue integration   Tr(m_h)=Res(h P').
```

Eight exact characteristic-zero trace pairings and nineteen separable DVR
panels realize this face. Five inseparable derivative-zero controls and
nilpotent characteristic-`p` trace pairings show why separability is a real
boundary, not a removable technicality.

Thus differentiation first appears intrinsically as a relation derivative,
while integration appears algebraically as a perfect trace/residue
functional. Neither requires choosing an analytic branch.

## 3. Systems of equations acquire a chain carrier

For a regular sequence, the Koszul complex records more than the determinant:
it retains relation generators, homological degree, syzygies, and coordinate
transport. Six regular systems are exact through 125 graded slices. Three
nonregular controls have positive first Koszul homology and are not promoted
to complete intersections.

This distinguishes three nested shadows:

```text
Koszul/cotangent complex  -> determinant/Fitting line -> scalar length.
```

Each arrow forgets information. The determinant is powerful because it is
coordinate-natural up to the expected unit and obeys a chain rule, but it
cannot reconstruct the full complex.

A second distinction is equally important. The relation

```text
z^e-x=0
```

defines a smooth graph because its absolute gradient contains a unit. Its
projection to `x` is nevertheless critical at the ramification point. The
defect belongs to the relative map/cotangent object, not to the absolute
singularity of the graph.

## 4. Residue is the finite algebraic integral

Twenty-three exact panels realize trace as residue at infinity, eight local
complete-intersection residue pairings are perfect, and ten trace towers
compose. In the Fermat sector

```text
f=x^a+y^b,
Jac(f)=k[x,y]/(x^(a-1),y^(b-1)),
mu=(a-1)(b-1),
Res(Hess(f))=mu.
```

This gives the integral operation a precise finite meaning:

```text
class/function --multiply--> finite algebra --Res--> coefficient field.
```

Orientation is retained data. Five orientation twins show that dimension
alone does not choose the residue functional or its sign. This is the
finite-algebraic counterpart of the earlier observation that integration on
cells needs orientation.

## 5. Topology attaches through the Milnor fiber

For isolated complex hypersurface singularities, the Jacobian algebra and
Milnor fiber are linked by a general theorem, not by a campaign-invented
basis. Eight bounded chain models, twelve `A_k` panels, and good/bad
characteristic guards make that relation computationally visible.

The adapter currently has the form

```text
Jacobian algebra --dimension/mu--> vanishing homology rank.
```

It does not yet have the stronger form

```text
Koszul/Jacobian complex --natural geometric map--> vanishing-cycle complex.
```

The tournament deliberately withheld the eight points assigned to that map.
This is now the most precise open bridge in the theory.

## 6. Work2 topology is the tame one-variable boundary

For `f(z)=z^e`, the Milnor fiber consists of `e` points and

```text
mu=e-1=rank reduced H_0.
```

Eight Work2/Fox rows recover exactly the same `e-1` on the tame critical-map
face. The graph remains smooth, the projection is ramified, the ordinary
specialization cone has dimension `e-1`, and Swan is zero.

In wild characteristic, nineteen separable critical maps split into twelve
tame and seven wild cases. The tested numerical carrier becomes

```text
relative Jacobian/different length
  = ordinary specialization rank + Swan depth.
```

Twenty-six literal filtered shadows realize that total, including ordinary
twins with unequal Swan decorations. They are not actual `R Phi` sheaves.
This keeps the Work2 topology exact where it applies while making the missing
arithmetic depth explicit outside the tame face.

## 7. Factorization is simultaneous chain, determinant, and trace transport

For a tower

```text
u=t^a,   t=s^b,
```

thirty-six literal cotangent short exact sequences realize

```text
ab-1 = (b-1) + b(a-1).
```

The same tower has:

```text
Tr_(C/A) = Tr_(B/A) o Tr_(C/B),
J_(F o G) = (J_F o G) J_G,
different_total = different_inner + degree_inner * different_outer.
```

Factorization is therefore not merely syntax. The intermediate block is the
place where cotangent defects, trace integration, determinant multiplication,
and ramification weights meet. Flattening preserves the total but loses the
intermediate transport law.

Ninety-six bounded wild shadow changes and thirty successive changes are
exact after the required reduction. No literal wild trace/base-change map was
built, so general wild naturality remains open.

## 8. Object-per-dimension gains a genuine double grading

The finite-system line provides homological degree. The wild line provides
ramification depth. Their product produces twenty-six bigraded K0 carriers
and thirty exact system-depth arithmetic products:

```text
(Koszul degree, ramification depth).
```

This is real progress for object-per-dimension. It separates two independent
sources of structure that a scalar conductor or Milnor number collapses.
However, six vertical probes found no canonical nonzero depth differential,
and one carrier has fractional weights. The promoted object is a bigraded
Euler/K0 carrier, not yet a bicomplex or cellular ontology.

For differential and integral operations, the current dimension ladder is:

```text
relations in degree 0,
Koszul/cotangent response in homological degrees,
residue/trace pairing as an oriented finite integral,
Milnor homology as a topological output degree,
ramification depth as an independent filtration grading.
```

## 9. The main polynomial complex natively carries Jacobian expansion

The original polynomial face-sum complex is not merely a decategorified
output format. Ten exact signed determinant panels show that Leibniz
expansion is already a face sum over addressed derivative occurrences.
Coordinate changes, complete-intersection blocks, and block-triangular
factorizations fold correctly.

Five panels require leading cancellation; one determinant vanishes. Hence

```text
valuation(det J) != minimum valuation of unsigned terms
```

in general. Signs and occurrence provenance are essential until the final
fold. This gives the poly line an unexpectedly strong native role: it is the
combinatorial expansion geometry of the Jacobian class that trace/residue
later integrates.

## 10. EML and ETP have complementary boundary roles

For supplied characteristic-zero charts, twelve order-six-to-eight rational
EML jets satisfy

```text
E(x,y)=exp(x)-log(y),
dE=exp(x) dx-dy/y
```

coefficientwise and obey the chain rule. Thus EML is a uniform local syntax
for the differentiable chart of the adapter. Six wild controls remain
algebraic/inertial because positive-characteristic logarithmic syntax is not
their semantics.

Seventy external ETP proof cells package trace, residue, cotangent, fold, and
declared vanishing certificates with literal boundaries and occurrence
addresses. The frozen native ETP constructor count remains zero. EML charts
values and derivatives; ETP charts proof incidence; neither replaces the
intrinsic algebraic carrier.

## 11. Higher coherence now composes once

The new Jacobian–trace cube has axes

```text
trace       <-> residue,
local       <-> integrated,
atomic      <-> factorized.
```

It glues to the Theory-22 conductor cube along the common
different-transitivity face. Opposite orientations cancel that square. The
union has twelve vertices, eleven distinct square faces including the
internal face, ten external faces, and `boundary^2=0`.

This is stronger than two unrelated diagrams: the common law is literally
shared and its proof incidence composes. It is weaker than a four-cell. A
tesseract boundary needs eight three-cubes; only two are supplied, leaving six
missing three-faces.

## 12. Symbolic lift

Six two-parameter complete-intersection schemas carry bilinear formulas for

```text
degree,
Jacobian coefficient and valuation,
trace of one,
Milnor/Jacobian length,
Hessian residue,
fiber Euler,
tower transitivity,
reindexing,
signed cancellation,
adjacent cubes.
```

They represent `6*10^12` systems. Seven wild affine schemas add `7*10^12`
filtered shadows, and the two cube templates represent `12*10^12` literal
cube instances. No quotient basis, residue matrix, cotangent sequence,
occurrence expansion, or cube was materialized.

The wild schemas retain the missing trace/base-change map flag. Symbolic scale
therefore preserves both positive formulas and negative boundaries.

## 13. Unified lineage map

The current architecture is:

```text
relation system / EML chart
        |
        | derivative or finite jet
        v
Koszul-cotangent complex -------> depth-bigraded K0 shadow
        |                                  |
        | determinant/Fitting              | filtered fold
        v                                  v
signed poly occurrence complex -------> different / conductor
        |                                  |
        | residue pairing                  | Swan-zero specialization
        v                                  v
trace integration --------------------> Work2/Fox topology
        |                                  |
        | Hessian/Jacobian length          | reduced homology rank
        +---------------> Milnor vanishing +

factorization towers transport every horizontal algebraic arrow;
external ETP cells certify selected faces;
the two cubes record one compositional coherence;
symbolic schemas lift the diagram without enumeration.
```

The fold is the conserved pushforward through this diagram. It may forget
bases, occurrences, filtration steps, chain degrees, or orientations, but
each loss is attached to a named adapter. Factorization preserves the
intermediate route. EML supplies uniform local syntax. ETP supplies external
proof incidence. Work2 supplies the tame topological realization. The main
poly complex supplies the signed determinant expansion. None is redundant.

## 14. Promotion and live frontier

Promoted:

- perfect trace/residue integration on finite complete intersections;
- derivative/different/trace-dual coherence in the separable monogenic face;
- regular-system Koszul carriers with nonregular controls;
- the Hessian-residue/Jacobian-length/Milnor-rank spine;
- exact tame specialization to Work2/Fox topology;
- filtered ordinary-plus-Swan wild shadows without `R Phi` overclaim;
- cotangent, trace, determinant, and different tower transport;
- bigraded homological-depth K0 carriers;
- signed polynomial Jacobian occurrence folds;
- rational EML jet charts and external ETP proof cells;
- two glued oriented cubes and the explicit four-cell obstruction;
- thirteen-trillion-system symbolic lift;
- the Jacobian–Trace–Vanishing Adapter Coherence Theorem.

Retained for discovery:

```text
natural Koszul/Jacobian-to-vanishing-cycle chain map
general wild nearby-cycle and trace/base-change comparison
intrinsic vertical differential on ramification depth
extension from isolated hypersurfaces to broader singularity/system classes
orientation-free or duality-native formulation of residue transport
the six missing three-cubes of a four-dimensional coherence boundary
native ETP admission without weakening constructor semantics
relation-native positive-characteristic alternatives to EML
geometric realization of the bigraded carrier by actual cells and metrics.
```

The clean Work-369 reconstruction awards the seven withheld review points,
bringing the selected pairing-centered adapter complex to `89/97`. The
missing eight points continue to name the deliberately unclaimed natural
vanishing map.

> **Freeze evidence, not ontology.**

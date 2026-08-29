# Jacobian–Trace–Vanishing Adapter Atlas

Status: operational atlas for Theory 23. Date: 2026-08-29.

## Master adapter complex

```text
relation list F / local EML chart
          |
          | derivative / jet
          v
Koszul-cotangent carrier ---------> (homological degree, depth) K0 carrier
          |
          | det / top Fitting
          v
signed Jacobian occurrence fold --chain rule--> factorization tower
          |                                      |
          | Grothendieck residue                 | trace transitivity
          v                                      v
perfect residue pairing --------------------> trace integration
          |                                      |
          | Res(J_F)=length                      | inverse different
          v                                      v
Jacobian/Milnor number ---------------------> different/conductor
          |                                      |
          | Milnor theorem                       | Swan=0
          v                                      v
vanishing homology rank -------------------> Work2/Fox tame topology

filtered ordinary+Swan shadows attach below the conductor;
external ETP cells certify selected arrows;
two cubes record one shared factorization coherence;
symbolic schemas lift the entire bounded diagram.
```

The arrows are typed and directed. Equal scalar outputs do not identify their
sources.

## Carrier table

| Carrier | Retains | Exact outgoing adapter | Forgets |
|---|---|---|---|
| relation system | equations, variables, projection | derivative/Koszul presentation | solutions after elimination |
| Koszul complex | syzygies and homological degree | determinant line, Euler fold | full complex after determinant |
| Jacobian determinant | signed coordinate response | residue weight, chain rule | lower minors and syzygies |
| poly occurrence complex | addressed Leibniz terms and cancellation | signed fold to determinant | terms after aggregation |
| residue pairing | orientation and perfect duality | `Tr(m_h)=Res(hJ)` | chosen basis after trace |
| trace dual/inverse different | integral lattice and discriminant | local different | monogenic generator up to units |
| Jacobian algebra | local finite algebra and socle | length/Milnor number | geometric cycles |
| Milnor fiber homology | actual vanishing topology | rank `mu` | algebra multiplication |
| Work2/Fox complex | tame monodromy and chain data | `e-1` specialization | Swan depth |
| filtered wild shadow | ordinary rank by depth plus Swan | total Artin/different number | actual nearby-cycle maps |
| bigraded K0 carrier | chain degree and ramification depth | Euler fold | nontrivial vertical differential |
| factorization tower | intermediate algebra/map blocks | trace, determinant, cotangent transitivity | blocks after flattening |
| EML jet chart | local value and derivatives | chain-rule adapter | wild characteristic-`p` meaning |
| external ETP cell | proof children, boundary, addresses | face certificate | native constructor admission |
| glued cube pair | two 3-cells and shared cancelling face | coherent exterior 3-chain | six missing tesseract faces |
| symbolic schema | affine/bilinear families and guards | restriction/reindex/fold | concrete instances until demanded |

## Core theorem routing

Use the pairing core only when:

```text
finite algebra:       locally free and separable where trace duality is used
relation system:      zero-dimensional complete intersection
residue:              oriented regular parameters/volume form supplied
topological sector:   isolated complex hypersurface critical point
```

Then:

```text
Tr_A(m_h) = Res(h J_F),
Tr_A(1)   = Res(J_F) = length(A).
```

For `F=grad(f)`:

```text
J_F = Hess(f),
length(Jac(f)) = mu(f) = rank vanishing homology.
```

Guard: the last equality supplies a rank adapter, not a natural chain map.

## Monogenic decision table

| Sector | Derivative/trace behavior | Route |
|---|---|---|
| characteristic zero, separable | trace Gram perfect, derivative norm gives discriminant | inverse different and residue pairing |
| tame DVR `u=s^e` | derivative order `e-1` | different, Milnor, Work2/Fox |
| separable wild DVR | derivative/different valid, ordinary defect needs Swan | filtered shadow and conductor |
| inseparable Frobenius | derivative and separable trace degenerate | stop; no sheet or vanishing invention |
| nilpotent finite algebra | trace pairing may degenerate | retain algebra, reject étale duality |

## System/Koszul decision table

| Input | Required check | Promoted carrier |
|---|---|---|
| regular sequence | vanishing positive Koszul homology | complete-intersection Koszul complex |
| nonregular list | retain nonzero syzygy/homology | relation complex only |
| smooth graph with critical projection | inspect relative differential | map-critical cotangent carrier |
| isolated hypersurface | finite Jacobian algebra | residue/Milnor adapter |
| bad-characteristic derivative zero | finite-length test fails | no Milnor promotion |

## Trace/residue integration

The finite integral is the functional

```text
Res: A -> k.
```

Its pairing `(a,b)->Res(ab)` must be nondegenerate. Trace is recovered by
inserting the Jacobian class. Do not replace residue by dimension: orientation
twins have the same dimension and transported functionals.

For a tower `A->B->C`:

```text
Tr_(C/A)=Tr_(B/A) o Tr_(C/B).
```

Keep the middle algebra until extraction; its pairing and factor address are
not recoverable from the flattened trace alone.

## Determinant occurrence fold

Expand

```text
det(J) = sum_(sigma) sign(sigma) product_i J_(i,sigma(i))
```

as signed, addressed poly faces. Fold only after cancellation. In particular,

```text
det [[1+s^a,1],[1,1]] = s^a,
```

although both unsigned product terms have valuation zero.

Coordinate transport may multiply by a unit. Block-triangular and composite
systems factor only with the declared interface order retained.

## Tame and wild topology routing

```text
one-variable complex/tame germ
    -> e-point Milnor fiber
    -> reduced H0 rank e-1
    -> Work2/Fox defect

wild separable relation
    -> ordinary specialization shadow
    +  Swan depth filtration
    -> Artin/different total
```

Do not turn the second route into an `R Phi` complex without sheaves and maps.
Ordinary-identical wild twins prove that the depth decoration is independent.

## Object-per-dimension protocol

The current honest carrier is

```text
K^(homological degree, ramification depth).
```

Its K0/Euler fold is exact. Promote it to an actual object-per-dimension cell
complex only after providing:

1. an intrinsic vertical incidence/differential;
2. compatibility with the Koszul horizontal differential;
3. square-zero or spectral-sequence evidence;
4. a treatment of fractional depth weights.

No nontrivial vertical differential is presently supplied.

## EML and ETP routing

```text
supplied characteristic-zero analytic branch -> rational EML jet chart
wild positive-characteristic relation         -> algebraic/inertia carrier
exact identity with declared proof boundary   -> external ETP proof cell
semantic truth without native signature       -> no frozen ETP admission
```

EML evaluates and differentiates a local chart. ETP records proof incidence.
Neither is the intrinsic trace/residue algebra.

## Adjacent coherence cubes

```text
cube A axes: different/conductor, local/global, atomic/factorized
cube B axes: trace/residue,       local/integrated, atomic/factorized
shared face: different/cotangent/trace transitivity
```

With opposite shared-face orientations:

```text
vertices:                12
distinct square faces:   11
internal faces cancelled: 1
external square faces:   10
boundary(boundary):       0
```

This is a composable 3-chain. It is not a four-cell. A tesseract boundary
would require six additional three-cubes.

## Symbolic schema

For six complete-intersection families keep

```text
a(i)=alpha*i+a_0,
b(j)=beta*j+b_0,
degree=a*b,
mu=(a-1)(b-1),
ord(J)=a+b-2,
chi=1-mu
```

as affine/bilinear coefficients over `[0,10^6)^2`. For seven wild families
retain affine break/Swan/Artin formulas. Totals:

```text
virtual complete intersections: 6*10^12
virtual wild shadows:            7*10^12
virtual adjacent cube instances: 12*10^12
materialized bases/matrices/cubes: 0
```

Missing-map flags are schema fields and must survive reindexing.

## Failure guards and reopenings

| Tempting shortcut | Counterevidence | Reopening datum |
|---|---|---|
| trace pairing survives inseparability | derivative-zero and nilpotent degenerations | separable or derived trace theory |
| every equation list is a CI | three positive-H1 Koszul controls | regularity proof or derived intersection |
| graph singularity equals map criticality | graph gradient contains a unit | relative projection/cotangent carrier |
| dimension chooses residue | orientation twins | volume form and transformation law |
| equal Milnor ranks give a natural chain map | zero geometric maps | functorial vanishing-cycle comparison |
| Work2 topology sees wild depth | ordinary-identical wild twins | arithmetic filtered chain carrier |
| bounded wild shadows give general base change | zero literal wild trace maps | Herbrand/nearby-cycle naturality |
| grading gives a bicomplex | zero vertical differentials, fractional depth | intrinsic depth incidence |
| minimum term valuation gives determinant order | five leading cancellations | signed occurrence expansion |
| true equation is a native ETP cell | frozen constructor count stays zero | signature-preserving admission theorem |
| two cubes give a tesseract | six missing three-faces | construct adjacent comparison cubes |
| symbolic means enumerated | 13 trillion members, zero materialization | demand-driven extraction only |

## Promotion boundary

The selected adapter scores `82/90` before review and `89/97` afterward. It
loses the eight-point natural-vanishing-map criterion. The score measures
evidence coverage; it does not choose a universal representation.

> **Freeze evidence, not ontology.**

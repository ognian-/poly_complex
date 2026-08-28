# Differential Constraint Complexes — Operational Atlas

This atlas is the working map for Theory 17.  It records what each carrier
retains, the exact comparison available, and the datum needed to reopen a
failed broader claim.

## 1. Core diagram

```text
guarded equations F(b,u)=0 [S!=0]
        |
        | existential gluing / boundary relation
        v
constructible solution carrier ---------------------> relative cover topology
        |                                                     |
        | dual numbers / Jacobian                             | monodromy
        v                                                     v
conormal and tangent system                         cellular solution chains
        |
        | constraint generators
        v
Koszul subset carrier -- f_i -> 1 --> simplex chains -- Hom --> discrete forms
        |                                  |                     |
        | regularity                       | Q/H/K               | cup, d, Stokes
        v                                  v                     v
constraint quotient                coherence geometry       integration pairing

EML local macro -- JVP/VJP --> occurrence DAG -- reverse fold --> source cotangent
```

No horizontal or vertical arrow is an identification unless explicitly
marked as an isomorphism on its stated scope.

## 2. Differential type table

| operator | type | square | law | not to be confused with |
|---|---|---|---|---|
| cellular boundary | `C_k -> C_(k-1)` | zero | alternating incidence | ordinary derivative |
| Hom differential | `Hom^r(C,D) -> Hom^(r-1)(C,D)` | zero | `df-(-1)^r fd` | exterior derivative without adapter |
| derivation | `A -> M` | generally nonzero | Leibniz | chain differential |
| first jet | `(x,dx) -> (f,Df dx)` | not a differential | chain rule | a jet-order chain complex |
| simplicial coboundary | `C^p -> C^(p+1)` | zero | transpose of boundary | smooth de Rham without comparison |
| integration pairing | `C^p x C_p -> R` | not applicable | Stokes | inverse differentiation |

Quick falsifier: `D^2(t^2)=2`, whereas the chain and cochain differentials
square to zero.

## 3. Constraint-cell protocol

A cell must record:

```text
boundary variables
internal variables
equations
localization/domain guards
coefficient ring
projection or elimination certificate
```

Composition identifies shared ports, conjoins equations and guards, and
existentially projects internal variables.  A wire identification is an
equation, not graphic decoration.

### Live fixtures

| fixture | positive role | failure boundary |
|---|---|---|
| `xy=1 [x!=0]` | regular localized relation | elimination ideal is zero and loses the puncture |
| `y^2=x` | cover, branch, implicit jet | source is smooth at origin; only projection ramifies |
| `y^2=x^3` | genuine singular locus | full Jacobian rank drops at origin |
| `(x^2,xz)` | nonregular Koszul control | primitive `H1` cycle `(z,-x)` survives |
| `y'=y, y(0)=c` | finite differential constraint tower | finite jets do not prove analytic existence |

## 4. Constraint–Koszul degree dictionary

For four constraints:

| Koszul degree | rank | native constraint reading | after `f_i -> 1` |
|---:|---:|---|---|
| 0 | 1 | quotient/augmentation target | augmented `(-1)`-cell |
| 1 | 4 | constraint generators | four vertices |
| 2 | 6 | pair syzygies | six correction edges `Q` |
| 3 | 4 | relations among pair syzygies | four comparison faces `H` |
| 4 | 1 | tertiary relation | one coherence volume `K` |

The evaluation point making the campaign coefficients one is not a solution
point.  At a solution, all coefficient entries become zero.

### Reopening data

- To claim reflection, supply a faithful coefficient functor.
- To claim resolution for a new sequence, prove regularity or compute its
  homology.
- To claim ETP proof meaning, retain a proof constructor and trace.

## 5. Discrete calculus table

```text
C^0  discrete functions on vertices
C^1  edge 1-forms
C^2  face 2-forms
C^3  volume 3-forms
```

The Alexander–Whitney product is ordered and associative.  Its exact law is

```text
d(alpha cup beta)
  = d alpha cup beta + (-1)^degree(alpha) alpha cup d beta.
```

The product is not strictly graded-commutative on cochains.  Do not silently
replace it by a wedge product.

Integration is evaluation on a chain.  Available laws:

- Stokes in degrees 0–2;
- interval fundamental theorem;
- subdivision with internal cancellation;
- finite integration by parts.

Unavailable without new evidence:

- Hodge star or codifferential;
- metric Laplacian;
- unrestricted antiderivative;
- smooth de Rham comparison;
- convergence of quadrature or analytic integrals.

## 6. Jacobian and conormal protocol

For each system, compare three independently constructed objects:

```text
coefficient of epsilon in F(p+epsilon v)
Jacobian product J_F(p) v
point matrix of [f] -> df in I/I^2 -> Omega_R tensor A.
```

They must agree before tangent semantics is admitted.

Separate:

```text
full Jacobian rank          smoothness of source locus
vertical Jacobian rank      regularity of chosen projection
discriminant                parameter stratum where fibers collide
coefficient characteristic  separability and denominator legality.
```

## 7. Formal ODE protocol

Represent an order-`N` jet by coefficients `a_0,...,a_N`.  The operator
`D:J_N -> J_(N-1)` lowers order.  For `y'=y`, register the finite equations

```text
a_0=c
(k+1)a_(k+1)-a_k=0.
```

Track:

- coefficient ring;
- determinant `N!`;
- truncation compatibility;
- initial/boundary conditions;
- first omitted residual;
- distinction between formal and analytic semantics.

Characteristic two obstructs the `c=1` tower at order two.

## 8. EML and reverse-fold protocol

For one EML gate on `y>0`:

```text
z = exp(x)-log(y)
dz = exp(x) dx-dy/y
bar_x += bar_z exp(x)
bar_y += -bar_z/y.
```

Every reverse contribution records:

```text
path, source, role, local derivative, incoming adjoint, contribution.
```

At a sharing fold, group by source and add contributions.  Never overwrite.
Equal source values are insufficient: tangent and branch types must agree.

## 9. Relative solution topology

For `y^2=x` over `C*`:

| view | retained | lost |
|---|---|---|
| equation | total relation and projection | branch choice |
| conormal | local tangent and ramification | monodromy |
| factorization | two local factors after choosing root | global continuation |
| EML macro | one local analytic section | other sheet/global section |
| cellular cover | components, lifted paths, homology, monodromy | analytic formula |
| HDAG history | sequence of sheet transitions | topology after forgetting history |

Root cover and trivial double cover have identical basepoint fibers and slopes
but homology ranks `(1,1)` and `(2,2)`.  This is the standing scalar-reflection
falsifier.

## 10. Lazy-family protocol

The `Map_N` lift is authorized only for independent fibers.  Its schema stores
constraints, guards, Koszul ranks, cellular ranks, cochain ranks, and exact
fiberwise laws.

Closed observations:

- normalized half-open restrictions;
- finite unions and intersections;
- declared affine bijections such as reversal;
- symbolic rank and law-count scaling.

Absent unless separately admitted:

- cross-index differential;
- coupled boundary condition;
- global monodromy between indices;
- uniform numerical or analytic estimate.

## 11. Promotion boundary

Promoted:

1. generic Koszul square-zero and simplex specialization;
2. bounded regular resolution;
3. tetrahedral cochain DGA and Stokes;
4. guarded relational composition;
5. Jacobian/dual/conormal agreement;
6. bounded finite ODE jets;
7. EML occurrence-cotangent fold;
8. root solution-cover topology;
9. symbolic independent-family lift.

Refuted:

1. one global calculus operator;
2. scalar/local data reflect solution topology;
3. arbitrary Koszul complex is a resolution;
4. coefficient specialization reflects semantics;
5. Stokes supplies indefinite integration;
6. finite jets imply analytic existence.

## 12. Recommended reopening experiments

High-value cheap probes are:

1. a non-complete-intersection constraint ideal with computed cotangent
   homology;
2. a stratified cellular model including the root branch point rather than
   deleting it;
3. a bounded algebraic de Rham comparison between Kähler forms and cellular
   cochains;
4. Hessian/reverse-over-forward occurrence folds with provenance;
5. a constructible sheaf of local solution branches and its monodromy;
6. one differential-algebraic equation whose constraint and topology interact;
7. a faithful or derived replacement for the nonreflective `f_i -> 1`
   specialization.

Failed probes should record the missing interface and remain reopenable.

> **Freeze evidence, not ontology.**

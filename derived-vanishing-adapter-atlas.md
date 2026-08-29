# Derived Vanishing Adapter Atlas

Status: operational atlas for Theory 24. Date: 2026-08-29.

## Master route

```text
EML/local relation chart
        |
        | value and jet chain rule
        v
polynomial / relation occurrence complex
        |
        | derivative, signs, factor addresses
        v
Koszul carrier (Omega, df wedge)
        |
        +-------------------------+
        | u=0                     | curved lift
        v                         v
twisted de Rham             matrix factorizations
(Omega((u)),df wedge+u d)    and HH/periodic cyclic
        |                         |
        +------ classical HP/HKR--+
        |
        | classical microlocal RH / derived V filtration
        v
monodromic vanishing-cycle object
        ^
        |
literal Fourier maps on A_k and diagonal join sector
```

The main route is a typed span.  No equality sign identifies all carriers.

## Evidence modes

| Mode | Meaning | Current examples |
|---|---|---|
| literal map | matrix/formula and chain equation are present | `A_k` Fourier, TS join, coordinate pullback, finite-system Fourier |
| literal carrier | internal differential law is present | Koszul, `D_u`, matrix factorization |
| theorem-certified arrow | hypotheses and citation are present, local matrix absent | MF/HKR, microlocal RH, analytic Sebastiani–Thom, Morse-thimble |
| typed shadow | correct boundary object but missing geometric functor | filtered wild ordinary-plus-Swan complex |
| symbolic map schema | coefficientwise map and guard, no instances | Work-380 Fourier/join families |
| external proof cell | children and proof boundary verify, frozen constructor unchanged | Work-378 adapter cells |

Never count a theorem-certified arrow as a materialized map.

## `A_k` recipe

Input:

```text
f(z)=z^n, n>=2,
chosen phase zeta,
basis z^(m-1)dz, 1<=m<n.
```

Map:

```text
Psi_n(m)=(1/n) sum_r zeta^(-m r)[zeta^r].
```

Checks:

```text
augmentation:  sum_r zeta^(-m r)=0,
inverse:       (1/n)sum_r zeta^((m-l)r)=delta_(m,l),
pairing:       <Psi(m),Psi(l)>=1/n when m+l=0 mod n,
monodromy:     rotation eigencharacter=zeta^m.
```

Guard: erasing the phase destroys canonicality.

## Thom–Sebastiani recipe

Input: phase-decorated finite fibers of sizes `a,b`.

Target:

```text
K_(a,b): C_1=Q^(ab) -> C_0=Q^(a+b) -> Q.
```

Edge orientation is first color to second.  The tensor Fourier mode is

```text
Psi_(a,b)(m,l)
  =(1/(ab)) sum_(r,s)
    zeta_a^(-m r) zeta_b^(-l s)[r,s].
```

Dimensions:

```text
rank boundary=a+b-1,
dim H_1=ab-a-b+1=(a-1)(b-1).
```

Use `b=2` for stabilization.  Retain:

```text
degree shift=1,
monodromy sign=-1,
residue factor=1/2.
```

Guard: the graph is the join model.  The analytic Milnor fiber reaches it by
the external classical theorem.

## Carrier decision table

| Input/goal | Carrier | Required law | Stop |
|---|---|---|---|
| Jacobian algebra | `(Omega,df wedge)` | finite isolated top cohomology | nonisolated derivative ideal |
| calculus/object per dimension | `(Omega[[u]],df wedge+u d)` | both squares and anticommutator zero | finite slices are not completion |
| categorical factorization | `MF(f)` | `delta^2=f Id`, graded tensor signs | curved is not square-zero |
| actual cyclic comparison | HH/HP of `MF(f)` | HP/HKR theorem with completion | citation is not local chain matrix |
| topological realization | vanishing cycles/local system | microlocal RH/V-filtered theorem | retain monodromy and shift |
| explicit diagonal topology | finite fibers and joins | character inverse and chain equation | phase torsor cannot be erased |

## Pairing routing

```text
Grothendieck residue
   -> leading higher-residue coefficient
   -> Fourier chain-dot form
   -> Cartan/intersection and Seifert form.
```

Required fields:

- volume orientation;
- relation orientation;
- phase/path torsor;
- parity and suspension shift;
- monodromy convention;
- `u` normalization.

Current boundary:

```text
leading coefficient: literal,
full higher u-series: theorem-certified, not materialized.
```

## Coordinate protocol

For a linear right-equivalence `x=A y`:

```text
pullback(d omega)=d pullback(omega),
pullback(df wedge omega)=d(f o A) wedge pullback(omega).
```

Transport both determinant factors:

```text
differential-form orientation det(A),
relation/Jacobian orientation det(A).
```

Only then does normalized residue transport cancel correctly.  Scaling the
potential by a unit additionally requires a selected root of the unit.

## Systems and ICIS routing

For a finite transverse two-equation system:

```text
W_F=lambda^T F.
```

Equation change:

```text
F -> A F,
lambda -> A^(-T)lambda,
W_F unchanged.
```

At each transverse zero:

```text
Hess(W_F)=[[0,dF^T],[dF,0]],
det Hess(W_F)=det(dF)^2.
```

Character sectors:

| Sector | Dimension | Meaning |
|---|---:|---|
| trivial | `1` | augmentation/constant |
| first axis | `a-1` | first-coordinate nontrivial only |
| second axis | `b-1` | second-coordinate nontrivial only |
| interior | `(a-1)(b-1)` | Thom–Sebastiani join sector |

For a singular ICIS point, test `rank(dF)` first.  If `ker(dF)^T` is positive,
the naive multiplier critical locus is nonisolated.  Stop and use a derived or
sheaf-theoretic route.

## EML and poly routing

| Structure | Best current role |
|---|---|
| EML cell | uniform local analytic evaluation and jet differentiation |
| polynomial face-sum | signed algebraic normal form and occurrence fold |
| relation cell | equations, ports, and elimination boundary |
| `D_u` carrier | genuine form-degree object with two differentials |
| MF cell | curved factorization source |
| copy/factor address | sharing and tensor/TS provenance |
| ETP external cell | comparison proof boundary and evidence mode |

For a supplied EML chart:

```text
E(x,y)=e^x-log y,
dE=e^x dx-dy/y.
```

Feed `E` to the potential slot and `dE` to the differential slot.  Do not use
this chart in positive characteristic or across an unsupplied branch.

## Work2/topology routing

```text
complex/tame cyclic map
  -> finite fiber
  -> Fourier reduced chains
  -> monodromy and Work2 defect.

positive-characteristic tame map
  -> etale cyclic fiber after splitting
  -> modular character map.

wild relation
  -> ordinary specialization cone
  + Swan depth pieces
  -> typed l-adic shadow only.
```

Prime-field pilot totals:

```text
route rows:                    32
tame after splitting:          23
derivative/inseparable stops:    9
literal prime-field Fourier:     6
Cartier witnesses:               4
actual wild R Phi:               0
```

## Positive-characteristic guards

| Test | If true | Route |
|---|---|---|
| `p` does not divide `n` | cyclic root scheme is étale | Fourier after splitting |
| required roots lie in base field | modular DFT has base coefficients | literal base-field map |
| `p` divides `n` | derivative coefficient vanishes | stop Jacobian/Milnor promotion |
| `d(z^p)=0` | Cartier classes occur | do not reuse Poincaré lemma |
| exp/log chart requested | denominators fail at finite order | no EML admission |
| analytic RH requested | wrong semantic category | seek étale/crystalline/l-adic comparison |

Matrix-factorization and mixed square-zero identities may survive even when
the comparison target changes.

## Proof-cell interface

Every external derived-vanishing proof cell must declare:

1. coefficient field and characteristic;
2. source and target carrier types;
3. degree/parity shift;
4. literal arrow or named zigzag;
5. phase/orientation/local-system torsor;
6. monodromy action;
7. pairing transport;
8. naturality scope;
9. child certificates;
10. literal versus theorem evidence mode.

Native ETP admission currently remains zero.  Do not weaken the interface to
manufacture admission.

## Higher-coherence ledger

```text
facet A: conductor coherence,
facet B: JTV pairing/factorization coherence,
facet C: direct/derived vanishing comparison.
```

Counts:

```text
ambient dimension:          4
required three-facets:      8
supplied three-facets:      3
missing three-facets:       5
cancelled common squares:   2
distinct square faces:     16
external square faces:     14
boundary(boundary):         0
literal four-cells:         0
```

Four faces of facet C are literal and two are theorem-certified.

## Symbolic protocol

One-variable family:

```text
n(i)=alpha*i+n_0,
dim Jac=n-1,
Fourier entries=n(n-1),
phase order=n.
```

Two-variable family:

```text
a(i)=alpha*i+a_0,
b(j)=beta*j+b_0,
edges=ab,
boundary rank=a+b-1,
H_1=(a-1)(b-1),
Fourier entries=ab(a-1)(b-1).
```

Characteristic strata solve `n(i)=0 mod p` symbolically.  Keep the bad
residue class and its exact member count as a guard.

Totals:

```text
virtual A_k members:             6*10^12
virtual TS members:              6*10^12
virtual stabilizations:          6*10^12
virtual adapter proof cells:    54*10^12
virtual comparison cubes:        6*10^12
materialized members/maps/cubes:        0
```

## Promotion boundary

The selected result has two levels:

| Level | Status |
|---|---|
| phase-decorated cyclic/diagonal | literal chain theorem |
| general isolated characteristic-zero hypersurface | canonical theorem-certified derived zigzag |
| universal direct map on bare objects | not claimed |

Theory 23's natural-map obstruction is resolved on the first level and at the
derived level generally.  The current score is `104/112` after independent
review.  The unawarded eight points are for full local higher-residue
coefficients.

## Failure guards and reopenings

| Tempting shortcut | Counterevidence | Reopening datum |
|---|---|---|
| equal rank gives a map | Fourier formula was required | construct explicit comparison |
| root ordering is canonical | character modes rotate | retain phase/path torsor |
| `D_u^2=0` is topology | zero RH maps in finite carrier | instantiate comparison theorem |
| curved means chain | `delta^2=f`, not zero | pass to HH/cyclic object |
| unsigned MF tensor works | cross residuals | Koszul sign |
| leading residue is full higher pairing | zero local higher coefficients | compute `u`-series |
| equal stabilization dimension is a functor | Work-375 zero maps | join or Knörrer construction |
| join graph is analytic fiber | external ST arrow | construct deformation/thimbles |
| every system is a hypersurface | axis sectors and multiplier kernel | ICIS theory |
| Morse label is an oriented thimble | vanishing paths absent | build path torsor |
| EML handles characteristic `p` | exp/log denominators | algebraic chart basis |
| mixed/MF survival gives same RH | Cartier and semantic fork | étale/crystalline theorem |
| wild shadow is `R Phi` | zero geometric functors | actual sheaf construction |
| proof truth is native ETP | frozen signature mismatch | admission theorem |
| three cubes fill a tesseract | five facets absent | build missing comparison facets |
| symbolic means enumeration | zero materialized instances | demand-driven extraction |

No row is a permanent ontological ban.  Each names the datum needed to reopen
the path.

> **Freeze evidence, not ontology.**

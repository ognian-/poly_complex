# Finite-Curve Adapter-Descent Atlas

Status: operational atlas for Works 327–340.

## Core carrier card

| carrier | native data | exact operation | information not reconstructed |
|---|---|---|---|
| intrinsic ramification | `Fitt_0(Omega_X/Y)`, different lengths | divisor and transitivity | ordered sheets |
| branch divisor | `B_f=f_*R_f` | finite pushforward | occurrence order and paths |
| monodromy groupoid | basepoint, paths, ordered permutations | continuation and Hurwitz action | wild different excess |
| constructible pushforward | stalks and restrictions | finite gluing/equalizer | divisor multiplicities from ranks alone |
| surface Fox | relator, right derivatives, representation | twisted chains/homology | intrinsic algebraic map |
| relation/germ | `F(t,x)=0`, ordered local branches | implicit jets and deck transport | global elementary syntax |
| EML chart | local macro, domain, branch | uniform local evaluation | path data unless decorated |
| occurrence fold | addressed local contributions | derivative/divisor aggregation | inverse provenance after collision |
| conical metric | declared target metric and local degrees | Gauss–Bonnet correction | canonical scale |
| factorization tower | `X->Y->Z` and constraints | different transitivity and blocks | full wreath equality |
| ETP admission | exact boundary signature and declaration | proof-cell admission | proof from equality alone |
| symbolic family | affine/index schemas | restriction and reindexing | materialized instances |

## Master adapter diagram

```text
Omega_X/Y --Fitt_0--> R_f --f_*--> B_f
                         |             ^
                         |             | divisor fold
                         |             |
                         +--tame--> cycle defects <-- ordered germs/factors
                                      |       |
                                      |       +--> surface right-Fox
                                      +----------> branch stalk restrictions

R_f --negative charge--> conical Gauss-Bonnet
R_g,g^*R_h -----------> composition / block systems
all declared arrows ---> symbolic affine lift.
```

Every arrow is typed and directed. Only ordered germs and ordered factors are
locally invertible on a chosen splitting chart.

## Charged finite covers

| fixture | degree | `(g_X,g_Y)` | branch partitions | `deg R` |
|---|---:|---:|---|---:|
| identity sphere | 1 | `(0,0)` | none | 0 |
| `x=t+1/t` | 2 | `(0,0)` | `(2),(2)` | 2 |
| `x=t^2+t^-2` | 4 | `(0,0)` | `(2,2)` three times | 6 |
| elliptic double | 2 | `(1,0)` | `(2)` four times | 4 |
| cyclic cubic elliptic | 3 | `(1,0)` | `(3)` three times | 6 |
| genus-two hyperelliptic | 2 | `(2,0)` | `(2)` six times | 6 |
| elliptic `[2]` isogeny | 4 | `(1,1)` | none | 0 |
| unramified genus-two double | 2 | `(3,2)` | none | 0 |

For every row:

```text
2g_X-2=d(2g_Y-2)+deg R.
```

## Intrinsic local card

```text
u=a s^e+...
delta=length(O_X/Fitt_0(Omega_X/Y))=ord_s(du/ds)
tame: delta=e-1
wild: delta>=e-1, possibly strict
inseparable: no classical sheet reflection.
```

| control | `e` | different | cycle defect |
|---|---:|---:|---:|
| tame power | `e` | `e-1` | `e-1` |
| `s^p(1+s)` | `p` | `p` | `p-1` |
| Artin–Schreier infinity | `p` | `2p-2` | `p-1` |
| Frobenius `s^p` | `p` | not a finite separable profile | none |

## Constructible pushforward card

```text
regular chamber       Q^d
branch stalk at b     Q^(c_b)
specialization        eta_b = cycle-indicator columns
seam transition       M_b
invariance            M_b eta_b=eta_b
global sections       Cech equalizer = joint invariant space.
```

Ranks alone are rejected. The connected/disconnected rank twins both have
local ranks `(2,2)` but global ranks one and two.

## Surface right-Fox convention

```text
relator     r=product_i[a_i,b_i] product_j g_j
vectors     columns
action      left permutation matrices
derivative  right Fox
identity    r-1=sum_k(x_k-1)D_k^R r
chain law   d1*d2=rho(r)-I.
```

Connected homology:

```text
punctured q>0   (1, 1+d(2g+q-2), 0)
closed q=0      (1, 2+d(2g-2), 1).
```

## Euler descent card

At a tame branch value `b`:

```text
c_b                    number of cycles of M_b
d-c_b                  ramification defect
rank branch stalk      c_b
rank(M_b-I)            d-c_b.
```

Globally:

```text
chi(X)
=d chi(Y)-sum_b(d-c_b)
=d(chi(Y)-|B|)+sum_b c_b
=Euler(Fox on Y minus B)+Euler(branch stalks)
=smooth conical mass+cone correction.
```

## Normalized base-change card

For `t^e=s^m`, put `d0=gcd(e,m)`:

| quantity | normalized value |
|---|---:|
| components | `d0` |
| residual degree | `e/d0` |
| monodromy | `M^m` |
| cycles/stalk rank | `d0` |
| defect/incidence/cone excess | `e-d0` |
| total degree | `d0*(e/d0)=e` |

Normalize after every stage. Direct and successive gcd laws agree.

## Composition and factorization card

```text
X --g,n--> Y --h,m--> Z

R_hog=R_g+g^*R_h
delta_hog=delta_g+e_g delta_h
B_hog=h_*B_g+n B_h
Mon(hog) <= S_n wr S_m.
```

| block size/count | full ambient witness order |
|---|---:|
| `2 x 2` | 8 |
| `3 x 2` | 72 |
| `4 x 2` | 1152 |

Known cover groups can be proper subgroups. Preserve the middle relation cell
and its fiber blocks.

## Germ, EML, and fold card

```text
relation             F(t,x)=0
implicit jet         dt/dx=-F_x/F_t
ordered factor       t-alpha_j(x)
deck action          same permutation on germs and factors
EML role             optional local chart on a declared branch/domain
occurrence fold      sum addressed cotangents -> relative derivative
divisor fold         source defects -> coefficients of f_*R_f.
```

Supplied EML charts: 9. Unsupplied controls: 2. An absent chart is not frozen
as impossible.

## Conical curvature card

```text
local angle multiple  e
local normalized charge 1-e
smooth mass           d chi(Y)
cone correction       -deg R_f
total                 chi(X).
```

Target metric scaling changes density and area inversely. It does not alter
integrated curvature, cone angles, incidence, or Fox ranks.

## ETP admission card

```text
exact plain Fox traces        8
exact local spectrum traces  19
frozen signature attempts     6
exact matches                 0
admitted ETP cells            0.
```

Reopen with:

```text
missing/surface-right-fox-relator-proof-cell/v2
missing/branch-cycle-spectrum-proof-cell/v2.
```

Do not infer a proof cell from `d1*d2=0` or from
`det(zI-P)=product(z^ell-1)`.

## Symbolic card at `N=L=10^12`

For `m=2g_Y+q` surface generators:

```text
C0 rank  d(1+m(L-1))
C1 rank  dmL
C2 rank  d
d1 rank  dm(L-1)+d-1
d2 rank  d   punctured, d-1 closed.
```

The unsubdivided homology remains unchanged. Four family descriptors encode
`4*10^12` virtual covers; six residue schemas encode normalized base change.

```text
materialized curve instances  0
materialized cells            0
ambient indices enumerated    0.
```

## Frozen falsifiers

- wild different versus tame cycle defect;
- rational poles versus one polynomial infinity cycle;
- unramified positive-degree covers versus degree-as-branch-mass;
- rank-twin sheaves versus stalk-rank reconstruction;
- left versus right Fox variance;
- raw versus normalized ramified pullback;
- block containment versus full wreath equality;
- target metric scale versus topology;
- relational algebraic germs versus universal EML charts;
- folded derivative versus based monodromy;
- semantic equality versus ETP admission;
- symbolic schemas versus ambient materialization.

## Reopening targets

```text
general constructible/derived base change
wild inertia and Swan-decorated cells
arithmetic surface-Fox coefficients
missing/surface-right-fox-relator-proof-cell/v2
missing/branch-cycle-spectrum-proof-cell/v2
faithful fold/history transport
alternative EML-like generators
external scheduler and hardware extraction
higher coherence among adapter squares.
```

> **Freeze evidence, not ontology.**

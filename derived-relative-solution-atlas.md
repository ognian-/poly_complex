# Derived Relative Solution Atlas

Status: operational atlas for Works 285–298.

## Charged fixture

```text
base algebra       A=Q[x]
source algebra     B=Q[t]
map                x |-> t^2
relation           t^2-x=0
punctured locus    t!=0
branch stratum     t=0
```

## Carrier map

| carrier | native object | exact signal | retained loss/control |
|---|---|---|---|
| relative cotangent | `[B --2t--> Bdt]` | acyclic off branch; fiber `(1,1)` at branch | does not recover monodromy or conditioning |
| absolute Jacobian | `(-1,2t)` | total root curve smooth at branch | cusp gradient is zero |
| cellular boundary | two-edge circle to one-edge circle | degree 2; boundary matrix `[[-1,1],[1,-1]]` | trivial double cover has `(2,2)` |
| branch filling | cone with `f0,f1` | `d(f0+f1)=e0+e1`; filled homology `(1,0,0)` | omitting branch retains `H1` |
| nearby/branch data | `(V,W,S,eta,epsilon)` | `im eta=ker(S-I)`, `im(S-I)=ker epsilon` | bounded fixture, not general sheaf theory |
| algebraic de Rham | Laurent forms | `H1=Q[dt/t]`, `q*dlog=2dlog` | characteristic two enlarges cohomology |
| EML continuation | log deck cocycle | normalized EML shift `-n` | principal value erases continuation |
| ordered factors | `(y-r,y+r)` | factor swap equals root swap | unordered factorization forgets order |
| forward/reverse AD | `2t` and `1/(2t)` | compositions and transpose pairings equal 1 | homology does not measure conditioning |
| fold/HDAG occurrence | two `t` occurrences | contributions `(t,t)` fold to `2t` | provenance does not imply monodromy |
| factor proof trace | `(-y)(x*x)+x(x*y)` | exact zero residual and divisibility witness | no matching frozen ETP constructor |
| coupled symbolic cycle | `delta_M` on `Z/N` | `I_(r(N-1)) direct-sum(M-I)` | paths do not reflect closed holonomy |

## Literal bridge matrix

Three independently constructed maps coincide on the charged bounded fixture:

```text
cellular boundary cover     [[-1, 1], [1, -1]]
nearby local system S-I     [[-1, 1], [1, -1]]
symbolic delta_S at N=1     [[-1, 1], [1, -1]]
```

This is a strong adapter identity.  It is not promoted to a general equality
of cellular chains, sheaves, and symbolic schemas.

## Degree/period bridge

```text
de Rham pullback       q*(dx/x)=2 dt/t
cellular pushforward   q*(e0+e1)=2e
normalized period      <q*dlog,gamma>=<dlog,q_*gamma>=2
log deck index         winding n
root action            swap^(n mod 2)
ordered factors        same swap
```

## Nearby/branch exact data

```text
W=Q  --eta-->  V=Q^2  --S-I-->  V=Q^2  --epsilon-->  W=Q
eta(1)=(1,1)
epsilon(a,b)=a+b
epsilon eta=2
(epsilon/2) eta=1 over Q
```

The invariant line extends to the branch.  The anti-invariant sign line has
branch rank zero and is acyclic over `Q`.

## Nonregular reopening trace

```text
I=(x^2,xy)
primitive cycle       s=(-y,x)
Koszul boundary       d2=x*s
base-changed d3       multiplication by x
next kernel witnesses x,y
missing object        simplicial/cofibrant polynomial-algebra resolution
missing ETP cell      polynomial-syzygy-proof-cell/v1
```

The first higher datum is exact; closure of the resolution is not claimed.

## Coupled symbolic laws

For `N=10^12`:

| holonomy | fiber rank | rank of `delta_M` over Q | `(H0,H1)` over Q | integral note |
|---|---:|---:|---:|---|
| swap | 2 | `2N-1` | `(1,1)` | free |
| identity | 2 | `2N-2` | `(2,2)` | free |
| sign | 1 | `N` | `(0,0)` | `H1=Z/2` |

Tiling by 256 yields 3,906,250,000 tiles.  Intratile edges, ordinary
intertile edges, and the one monodromy seam total exactly `N` symbolically.

## Typed transformation legality

| transformation | status | condition |
|---|---|---|
| contiguous restriction | admitted | output is a path with exposed boundary ports |
| tiling | admitted | tile size divides `N`; edge count and seam retained |
| cyclic reindexing | admitted | seam transported from `(N-1,0)` to `(s-1,s)` |
| orientation reversal | conditional | replace `M` by `M^-1` |
| drop seam | rejected | changes swap to trivial holonomy |
| duplicate swap seam | rejected | total holonomy becomes `S^2=I` |
| coefficient lowering | conditional | exactness/degree claims retyped after base change |
| extraction | admitted | coefficient, fiber, incidence, and holonomy checked before cost |

## Information-channel separation

```text
cotangent homology    exact rank loss / etaleness
metric sensitivity   magnitude of inverse derivative
fold provenance      occurrence-wise derivative contributions
monodromy             continuation around punctures
cellular attachment  global cycle killed at branch
```

None of the five channels is allowed to classify the others without a new
adapter.

## Characteristic-two panel

```text
2t                         0
q*(dlog)                   0
cellular degree in F2      0
bounded de Rham H0/H1      (5,5), not (1,1)
sign local system          becomes trivial
epsilon eta                0
normalized half-split      unavailable
```

Reduction preserves some commutative squares but does not reflect the
integral degree or complex analytic sheet swap.

## Promotion boundary

Promoted:

- the relative square-map cotangent/degree/monodromy theorem over `Q`;
- the literal bounded matrix and period adapters;
- the branch attachment and symbolic holonomy law;
- the ordered EML/root/factor continuation square.

Not promoted:

- one universal carrier or calculus operator;
- cotangent acyclicity implying trivial cover topology;
- conditioning determined by topology or homology;
- a general constructible-sheaf theorem;
- a full nonregular cotangent resolution;
- an ETP filler without the missing constructor;
- characteristic-independent reflection.

> **Freeze evidence, not ontology.**

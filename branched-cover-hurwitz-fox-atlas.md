# Branched-Cover and Hurwitz–Fox Atlas

Status: operational atlas for Works 313–326.

## Core types

| type | native object | exact operation | guard |
|---|---|---|---|
| critical profile | `(c,e_c,a_c,f(c))` | local Taylor expansion | characteristic/domain |
| branch divisor | `B_f=sum beta_b[b]` | group critical points by value | forgets ordering |
| inverse germ | domain, basepoint, root order, path | analytic continuation | no principal reset |
| ordered factors | occurrences of `t-r_i(x)` | same sheet permutation | unordered product is weaker |
| cycle attachment | coned polygons for `M_b` | `partial=P_b-I` | chosen cellular realization |
| branch diagram | chamber, seams, branch stalks | restriction/gluing | finite model only |
| Hurwitz–Fox | meridians, relator, right suffixes | `d1*d2=0` | orientation/convention frozen |
| composition tower | `(u-g(t),x-h(u))` | eliminate only through adapter | block system retained |
| metric germ | `a s^e+...` | pull back flat metric | magnitude is not homology |
| wild profile | `(e,delta,Swan/Hasse data)` | different/discriminant | not a tame cycle scalar |
| symbolic family | indexed domains and seams | gauge/collapse schemas | zero materialization |
| proof admission | frozen constructor signature | exact match only | equality is not proof |

## Charged polynomial fixtures

| name | polynomial | finite branch divisor | infinity defect | group |
|---|---|---|---:|---:|
| identity | `t` | `0` | 0 | 1 |
| power four | `t^4` | `3[0]` | 3 | `C4` |
| cubic | `t^3-3t` | `[-2]+[2]` | 2 | `S3` |
| Chebyshev collision | `8t^4-8t^2+1` | `2[-1]+[1]` | 3 | `D4` |
| decomposable quartic | `(t^2-1)^2` | `2[0]+[1]` | 3 | `D4` |
| mixed quartic | `t^4+t^3` | `2[0]+[-27/256]` | 3 | `S4` |
| mixed wreath six | `(t^3-3t)^2+(t^3-3t)` | `3[-1/4]+[2]+[6]` | 5 | `S3 wr S2` |

Exact discriminants:

```text
t                         1
t^4                       -256 x^3
t^3-3t                    -27(x-2)(x+2)
8t^4-8t^2+1               -131072(x-1)(x+1)^2
(t^2-1)^2                 -256(x-1)x^2
t^4+t^3                   -(256x+27)x^2
(t^3-3t)^2+(t^3-3t)       729(x-6)(x-2)(4x+1)^3.
```

## Local adapter card

For a finite branch value `b` in characteristic zero:

```text
critical side       beta_b=sum_(c|b) ord_c(f')
factor side         beta_b=ord_b Disc_t(f(t)-x)
monodromy side      beta_b=n-number_of_cycles(M_b)
cellular side       beta_b=rank(P_b-I)
stalk side          beta_b=n-rank(branch stalk)
metric side         beta_b=sum_(c|b)(cone_angle_c/(2*pi)-1).
```

Each arrow targets an integer but retains its source type.

## Cycle attachment schema

Let `p` be a permutation of the sheets and let `c(p)` be its cycle count.

```text
C0=<one center per cycle, p_i>
C1=<r_i,e_i>
C2=<f_i>
partial r_i=p_i-center_(cycle i)
partial e_i=p_(p(i))-p_i
partial f_i=r_i+e_i-r_(p(i)).
```

| quantity | value |
|---|---:|
| boundary block | `P-I` |
| boundary `(H0,H1)` | `(c(p),c(p))` |
| filled `(H0,H1,H2)` | `(c(p),0,0)` |
| cellular degree | `n` |
| local defect | `n-c(p)` |

All 873 permutations through degree six are regression witnesses.

## Finite cut-base schema

```text
regular chamber stalk    V=Q^n
seam i                   P_i:V->V
branch stalk             Q^(c(P_i))
specialization eta_i     cycle-indicator columns
cycle sum epsilon_i      epsilon_i P_i=epsilon_i
normalized retraction    average on every cycle.
```

Identity, restriction composition, seam gluing, specialization gluing, and
`M_1...M_m=I` are required.  Global invariant rank is the number of joint
sheet orbits, not any one local stalk rank.

## Hurwitz–Fox convention card

```text
orientation       positive based meridians, infinity last
module            column vectors, left permutation action
Fox derivative    right derivative
relator           r=g_1...g_m
d^Rr/dg_j         g_(j+1)...g_m
d1 blocks         M_j-I
d2 blocks         M_(j+1)...M_m
d1*d2             M_1...M_m-I.
```

For a connected degree-`n` polynomial cover:

```text
rank d1=n-1,
rank d2=n,
H=(1,n(m-2)+1,0).
```

### Hurwitz cells

| cell | two routes |
|---|---|
| inverse | `sigma_i sigma_i^-1` / identity |
| braid | `sigma_i sigma_(i+1) sigma_i` / `sigma_(i+1) sigma_i sigma_(i+1)` |
| distant square | `sigma_i sigma_j` / `sigma_j sigma_i`, `|i-j|>1` |
| relabeling square | conjugate then Hurwitz / Hurwitz then conjugate |

The ordered tuple changes even when the unpointed cover does not.

## Composition card

For `deg g=n`, `deg h=m`, leading coefficients `a,b`:

```text
J=[[-g',1],[0,-h']]
det J=g'h'
e_hog-1=(e_g-1)+e_g(e_h-1)
B_hog=h_*B_g+nB_h
Mon(h o g)<=S_n wr S_m

Disc_t(h(g)-x)
=b^(2n-2)a^(nm(m-1))Disc_u(h-x)^n
 * product_(h(beta)=x)Disc_t(g-beta).
```

| tower | blocks | group / ambient wreath |
|---|---|---:|
| `t^2 -> u^2` | `2 x 2` | `4 / 8` |
| `t^2-1 -> u^2` | `2 x 2` | `8 / 8` |
| `2t^2-1 -> 2u^2-1` | `2 x 2` | `8 / 8` |
| `t^3-3t -> u^2+u` | `3 x 2` | `72 / 72` |

## EML and factor card

```text
inverse semantic type = (domain, basepoint, ordered germ, path)
ordered factor type   = occurrence order plus the same path action
EML role              = local elementary syntax where a macro exists
missing EML field     = global branch/path semantics.
```

Principal evaluation and unordered factorization are intentional controls.
No degree-five radical/EML representation is inferred.

## AD and metric card

```text
forward JVP       delta_x=f'(t)delta_t
reverse VJP       bar_t += f'(t)bar_x
occurrence fold   sum_k sum_(j=1)^k a_k t^(k-1)

x-b=a s^e+...
metric order      2e-2
inverse pole      (e-1)/e
cone angle        2*pi*e
curvature charge  1-e (in units 2*pi).
```

Rescaling `a` is the frozen magnitude-versus-topology falsifier.

## Tame/wild coefficient card

| fixture in characteristic `p` | affine derivative/discriminant | infinity | lesson |
|---|---|---|---|
| `t^(p+1)` | order `p`, discriminant `unit*x^p` | tame `delta=p` | tame equality survives |
| `t^p(1+t)` | `e=p`, `delta=p`, cycle defect `p-1` | tame `delta=p` | finite wild excess one |
| `t^p-t` | derivative unit, discriminant unit | `delta=2(p-1)` | affine étale is not projectively unramified |
| `t^p` | derivative/discriminant zero | inseparable | no sheet local system |

Hasse `D^[e]` recovers local multiplicity.  The different, not the Hasse
order or inertia cycle alone, carries higher ramification.

## Symbolic card at `N=10^12`

```text
multi-seam cycle   delta ~ I_(n(N-1)) direct-sum(H-I)
rank               n(N-1)+rank(H-I)
tile size          256
tile count         3,906,250,000
materialized       0
```

For `m` meridians each subdivided into `N` edges:

```text
base vertices      1+m(N-1)
edges              mN
faces              1
twisted d1 rank    nm(N-1)+n-o
twisted d2 rank    n
homology           (o,n(m-2)+o,0).
```

`o` is the joint sheet-orbit count.  Restriction, tiling, reindexing, seam
transport, Hurwitz coherence, and composition extraction remain schema
operations.

## Proof-admission boundary

Exact plain traces exist for:

- the right-Fox fundamental identity;
- local cycle characteristic factors;
- discriminant composition;
- branch/profile transport.

No frozen ETP signature accepts the first two proof boundaries.  Reopen with:

```text
missing/hurwitz-fox-relator-proof-cell/v1
missing/branch-cycle-spectrum-proof-cell/v1.
```

## Frozen controls

- identity, disconnected, conjugate, and colliding tuples;
- cyclic, `S3`, `D4`, `S4`, and full-wreath groups;
- finite versus infinity ramification;
- principal versus continued inverse germs;
- ordered versus unordered factors;
- direct versus two-stage composition;
- tensor versus mixed-radix/wreath action;
- derivative versus Hasse multiplicity versus different;
- local metric magnitude versus normalized angle;
- finite versus trillion-scale materialization;
- semantic equality versus proof admission.

## Reopening targets

```text
general constructible/sheaf realization
missing/hurwitz-fox-relator-proof-cell/v1
missing/branch-cycle-spectrum-proof-cell/v1
higher-ramification/Swan cells
global curvature transport
higher-degree EML inverse charts
polyhedral-scheduler integration.
```

> **Freeze evidence, not ontology.**

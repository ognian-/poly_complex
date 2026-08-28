# Theory 20 — Polynomial Branch Profiles and Hurwitz–Fox Transport

Status: promoted theory from Works 313–326. Date: 2026-08-29.

## 1. Polynomial Branch-Profile Transport Theorem

Let

```text
f : P1_C -> P1_C
```

be induced by a nonconstant polynomial `f(t)` of degree `n>=1`.  For a finite
point `c`, define its local degree and the defect over a branch value by

```text
f(c+s)-f(c)=a_c s^(e_c)+...,
beta_b=sum_(f(c)=b)(e_c-1).
```

Choose a regular basepoint, an ordering of its `n` inverse germs, and ordered
positive meridians around the finite branch values, followed by infinity.
Then one typed branch profile transports through the following carriers:

```text
relative cotangent order                     ord_c(f')=e_c-1
finite discriminant order                    ord_b Disc=beta_b
local ordered monodromy                      defect(M_b)=beta_b
oriented cellular incidence                  rank(P_b-I)=beta_b
nearby/branch specialization                 n-rank(branch stalk)=beta_b
normalized pullback-cone excess              sum(e_c-1)=beta_b.
```

The equal integers are images under explicit adapters.  A divisor, an ordered
permutation, an incidence matrix, a stalk diagram, and a metric cone are not
the same object.

At infinity, the polynomial has local degree `n` and one `n`-cycle.  Hence

```text
sum_(finite b) beta_b=n-1,
beta_infinity=n-1,
sum_(p in P1)(e_p-1)=2n-2.
```

The normalized large-boundary period of `f'/f dt` and the generic cellular
degree both equal `n`.  This is the **Polynomial Branch-Profile Transport
Theorem**, identifier `polynomial-branch-profile-transport/v1`.

## 2. Local algebra and the discriminant

The relative cotangent map is multiplication by `f'(t)`.  The local expansion
immediately gives

```text
f'(c+s)=e_c a_c s^(e_c-1)+... .
```

In characteristic zero, its order is `e_c-1`.  The resultant expression for
the discriminant groups these derivative zeros by critical value:

```text
Disc_t(f(t)-x)=unit * product_c (x-f(c))^(e_c-1),
ord_b Disc=sum_(f(c)=b)(e_c-1).
```

This grouping matters.  For both quartic collision controls, two distinct
simple critical points lie over one branch value, giving exponent two.  The
discriminant remembers their total defect but neither their occurrence order
nor a based monodromy generator.

## 3. Inverse germs, factors, EML, and monodromy

An inverse is represented by a domain, basepoint, ordered roots, and a path
class.  Continuing those roots permutes the corresponding occurrence-ordered
linear factors by the same permutation.  Principal values and unordered
factor products forget this motion.

For the charged cubic and quartic fixtures, locally selected radical formulas
are elementary and therefore Exp-Minus-Log-decodable.  EML supplies a uniform
microscopic chart; it does not supply the path decoration.  For arbitrary
degree, the theorem uses analytic inverse germs and makes no radical or EML
representability claim.

The charged groups already leave the cyclic line:

| cover | finite cycle types | monodromy group |
|---|---|---:|
| `t^4` | `(4)` | `C4` |
| `t^3-3t` | `(2,1),(2,1)` | `S3` |
| `8t^4-8t^2+1` | `(2,2),(2,1,1)` | `D4` |
| `(t^2-1)^2` | `(2,2),(2,1,1)` | `D4` |
| `t^4+t^3` | `(3,1),(2,1,1)` | `S4` |

Simultaneous conjugacy preserves the unpointed cover but changes the ordered
sheet record.  A disconnected tuple proves that local cycle defects do not
force global connectedness.

## 4. Object per dimension: the branch attachment

For a permutation `p in S_n`, take one center for every cycle.  Introduce a
radial edge `r_i`, a boundary edge `e_i:i->p(i)`, and a triangle `f_i` for
every sheet, with

```text
partial f_i=r_i+e_i-r_p(i).
```

The boundary block is literally `P-I`.  If `c(p)` is the number of cycles,

```text
rank(P-I)=n-c(p),
H(boundary)=(c(p),c(p)),
H(filled)=(c(p),0,0).
```

The map to one target disk has total degree `n`.  Fixed sheets produce
one-gons/disks rather than forced ramification, and several cycles over one
branch value remain several local components.

This gives object-per-dimension a concrete differential hierarchy:

```text
dimension 0   value or inverse germ
dimension 1   tangent/cotangent and ordered transport
dimension 2   cycle disk, incidence, and pullback cone
dimension 3   assembled projective branch budget.
```

The last line is an adapter-level placement, not a claim that one scalar
3-cell evaluates every global invariant.

## 5. A finite cut-base diagram

Cut the base along the chosen meridians.  The regular chamber carries `Q^n`;
crossing seam `i` applies `P_i`.  A branch value with `c_i` cycles carries
`Q^c_i`, with cycle-indicator specialization

```text
eta_i:Q^c_i -> Q^n,
P_i eta_i=eta_i.
```

Cycle sum coequalizes the transition and normalized cycle averaging retracts
`eta_i` in characteristic zero.  Restrictions, compositions, seam gluing,
specialization gluing, and product holonomy commute in the named finite
diagram.  The colliding Chebyshev value has rank two, while the joint
invariant rank of a disconnected control is two.

This is an explicit exit-path-shaped finite model.  It is not promoted as a
general constructible-sheaf theorem.

## 6. The Hurwitz–Fox complex

Let `g_1,...,g_m` be the ordered positive meridians, including infinity, so

```text
r=g_1...g_m=1,
M_1...M_m=I.
```

The convention is essential: sheet vectors are columns with a left
permutation action, and the presentation boundary uses the right Fox
derivative

```text
d^Rr/dg_j=g_(j+1)...g_m.
```

The fundamental identity gives

```text
r-1=sum_j (g_j-1)d^Rr/dg_j,
d1*d2=sum_j(M_j-I)M_(j+1)...M_m=M_1...M_m-I=0.
```

The last suffix is the identity, so `d2` is injective.  The polynomial cover
is connected and its monodromy transitive; therefore

```text
rank d1=n-1,
(dim H0,dim H1,dim H2)=(1,n(m-2)+1,0).
```

Prefix blocks belong to the opposite convention and fail on the noncommuting
fixtures.

The Hurwitz action

```text
sigma_i(...,A,B,...)=(...,B,B^-1 A B,...)
```

preserves the product, local conjugacy classes, generated group, sheet orbits,
and Fox homology.  Inverse, braid, distant-commuting, and simultaneous-
conjugation cells supply bounded higher coherence.

## 7. Composition, discriminants, and wreath products

For a genuine tower

```text
t --g--> u --h--> x
```

retain both constraints.  Their relative conormal matrix is

```text
[ -g'(t)    1 ]
[    0    -h'(u) ],
```

whose determinant specializes to `(h o g)'`.  Local degrees and branch
divisors obey

```text
e_(h o g)-1=(e_g-1)+e_g(e_h-1),
B_(h o g)=h_*B_g+deg(g) B_h.
```

If `a` and `b` are the leading coefficients of `g` and `h`, with degrees
`n` and `m`, the exact discriminant product is

```text
Disc_t(h(g)-x)
=b^(2n-2) a^(nm(m-1)) Disc_u(h-x)^n
 * product_(h(beta)=x) Disc_t(g-beta).
```

Continuation preserves blocks of `n` inner sheets, so

```text
Mon(h o g) <= S_n wr S_m.
```

The two decomposable quartics realize the full `S2 wr S2`.  The degree-six
fixture `g=t^3-3t`, `h=u^2+u` realizes the full `S3 wr S2` of order 72.  The
power-four group is a proper cyclic subgroup.  A naive tensor of independent
swaps cannot replace its four-cycle with carry.

## 8. AD folds, inverse conditioning, and local geometry

For a polynomial written by occurrences,

```text
D(sum_k a_k t^k)
=sum_k sum_(j=1)^k a_k t^(k-1).
```

Forward mode multiplies a tangent by this fold; reverse mode returns and sums
the same occurrence cotangents.  At a local branch `x-b=a s^e+...`,

```text
f^*|dx|^2
 ~ e^2 |a|^2 r^(2e-2)(dr^2+r^2 dtheta^2),
rho ~ |a|r^e,
L ~ 2*pi*e*rho.
```

The completed leading model has cone angle `2*pi*e`, normalized excess
`e-1`, and curvature charge `1-e`.  An inverse branch has

```text
|ds/dx| ~ (1/e)|a|^(-1/e)|x-b|^(-(e-1)/e).
```

Normalized cone excess transports to cycle defect.  Metric magnitude does
not: rescaling `a` changes the metric but not the incidence matrix or
homology.

## 9. The wild boundary and Hasse jets

Hasse derivatives retain the coefficient identity

```text
f(t+s)=sum_r D^[r]f(t)s^r
```

without factorial denominators.  They recover the first local exponent even
when ordinary top derivatives vanish.  They do not, alone, decide
separability.

For a separable map of smooth curves in characteristic `p`, the correct local
quantity is the different exponent `delta`:

```text
ord_c(df)=delta_c,
ord_b Disc=sum_(c|b) delta_c,
delta_c>=e_c-1.
```

Equality is the tame case.  Geometric inertia cycle defect still sees
`e_c-1`, so higher ramification is extra data.

Two controls make this boundary sharp:

```text
f=t^p(1+t):      e_0=p, delta_0=p, cycle defect=p-1;
f=t^p-t:         affine etale, but delta_infinity=2(p-1).
```

For Frobenius `t^p`, `df` and the discriminant vanish.  `D^[p]=1` detects its
multiplicity, but the radicial map has no classical `p`-sheet étale local
system.  The separable Riemann–Hurwitz formula is not applied to it.

## 10. Trillion-scale symbolic transport

For `N=10^12`, place finitely many labelled transition seams on a virtual
`N`-cycle.  Gauge elimination gives

```text
delta ~ I_(n(N-1)) direct-sum(H-I),
rank(delta)=n(N-1)+rank(H-I).
```

Finite seams retain the inverse of infinity as their product; including
infinity closes `H` to identity.  Restriction, 256-tiling, reindexing, seam
transport, and Hurwitz transport act on schemas without ambient iteration.

Subdivide every meridian loop of the Hurwitz–Fox complex into `N` virtual
segments.  Ordinary segments add cancelling ranks, so the finite Fox homology
is unchanged.  Composition-aware extraction selects the degree-six `(3,2)`
wreath tower only after coefficient, degree, fiber, ordered branch tuple,
block, and symbolic typing.

## 11. What this adds to the unified direction

The earlier power-map theorem carried one degree through one cyclic branch.
Theory 20 shows that the durable object is a **branch-profile transport
system**:

```text
critical occurrences/fold
  -> relative derivative and different
  -> discriminant divisor
  -> ordered inverse germs and factors
  -> permutation cycles and cellular disks
  -> finite stalk restrictions
  -> Hurwitz-Fox relation and higher coherence
  -> composition blocks and virtual indexed families.
```

This gives the main polynomial line arbitrary collision and composition
profiles; factorization gains ordered continuation and exact discriminant
composition; EML gains a path-aware local role; object-per-dimension gains
literal cycle disks and metric cones; and the Work2/topological line gains a
presentation complex whose higher cells encode transformation coherence.

The fold is visible twice: occurrence cotangents fold into `f'`, while
ordinary subdivisions collapse into the finite monodromy/Fox core.  These are
related compression principles, not an identification of HDAG history with
branch topology.

## 12. Promotion and reopening boundary

Promoted:

- the Polynomial Branch-Profile Transport Theorem for all complex polynomial
  covers;
- the arbitrary-cycle attachment, finite cut-base diagram, right-Fox complex,
  and Hurwitz coherence laws;
- exact composition/discriminant/block transport;
- AD, inverse-conditioning, and local cone adapters;
- the different/Hasse boundary in the named positive-characteristic regime;
- symbolic multi-seam and Fox-subdivision laws.

Retained for discovery:

```text
general constructible/sheaf realization
missing/hurwitz-fox-relator-proof-cell/v1
missing/branch-cycle-spectrum-proof-cell/v1
higher-ramification/Swan-decorated cells
global curvature beyond local pullback cones
EML inverse charts beyond explicitly elementary degrees
external polyhedral-scheduler integration.
```

Not claimed:

- a scalar ontology identifying defects, ranks, divisors, periods, and angles;
- reconstruction of ordered monodromy from a discriminant;
- a general sheaf theorem from the finite diagram;
- ETP or EML equational completeness;
- tame reflection in wild or inseparable characteristic;
- materialization of the trillion-index family.

> **Freeze evidence, not ontology.**

# Theory 21 — Intrinsic Finite-Curve Adapter Descent

Status: promoted theory from Works 327–340. Date: 2026-08-29.

## 1. Intrinsic Finite-Curve Adapter-Descent Theorem

Let

```text
f : X -> Y
```

be a finite separable morphism of smooth projective curves. Define the
ramification divisor intrinsically by the zeroth Fitting ideal of relative
differentials:

```text
R_f = divisor(Fitt_0(Omega_X/Y)),
B_f = f_* R_f.
```

Then

```text
2g_X-2 = deg(f)(2g_Y-2)+deg(R_f),
chi(X)  = deg(f) chi(Y)-deg(R_f).
```

In the tame complex/topological sector, let `B` be the reduced branch set and
let `M_b` be based local monodromy. If `c_b` is the number of cycles of
`M_b`, then

```text
deg(R_f) = sum_b(deg(f)-c_b),

chi(X)
 = deg(f) chi(Y)-deg(R_f)
 = deg(f) chi(Y minus B)+sum_b c_b
 = Euler(surface-Fox local system)+Euler(branch stalks)
 = smooth conical curvature mass+cone correction.
```

The equal quantities arise through directed adapters. A Fitting divisor, a
based permutation tuple, a constructible pushforward, a Fox complex, a cone
metric, and an occurrence fold are not identified.

This is the **Intrinsic Finite-Curve Adapter-Descent Theorem**, identifier
`intrinsic-finite-curve-adapter-descent`.

## 2. The intrinsic spine and its characteristic boundary

At a point of a finite separable map, choose uniformizers with

```text
u = a s^e + higher terms.
```

The invariant local length is

```text
delta = length(O_X/Fitt_0(Omega_X/Y)) = ord_s(du/ds).
```

Changing either uniformizer multiplies the differential by a unit and leaves
the length unchanged. In tame characteristic,

```text
delta=e-1.
```

For wild separable maps, `delta` can be larger. The charged controls include

```text
u=s^p(1+s):              delta=p,     e-1=p-1,
Artin-Schreier infinity: delta=2p-2,  e-1=p-1.
```

The first nonzero Hasse order still detects `e`. It does not replace the
different or decide separability. For Frobenius `u=s^p`, the ordinary
differential vanishes and no classical `p`-sheet local system exists. Thus
the intrinsic divisor is the widest algebraic spine, while classical
monodromy is a tame/topological reflection.

## 3. Rational maps and positive genus

The polynomial convention that infinity carries one full cycle does not
survive a rational map. For

```text
x=t+1/t
```

the points `t=0` and `t=infinity` are unramified poles, while `x=+/-2` are
the two simple branch values. Projective points and poles must therefore be
handled symmetrically.

The genus term is equally indispensable. The campaign includes branched
elliptic and genus-two covers, the degree-four unramified isogeny
`[2]:E->E`, and an unramified double cover `X_3->Y_2`. Zero ramification does
not imply degree one, and branch meridians do not replace handle monodromy.

## 4. A genuine finite constructible pushforward

On the declared intersection-stable basis

```text
{empty, X, C, D_i, O_i},   C intersect D_i = O_i,
```

the regular chamber carries `Q^d`. A branch disk carries one basis vector per
cycle of its transition, and its specialization is the cycle-indicator map

```text
eta_i : Q^(c_i) -> Q^d,   M_i eta_i=eta_i.
```

The literal restriction matrices compose, and the Cech equalizer has the
global invariant rank. Seven diagrams satisfy existence and uniqueness of
gluing on this basis. Two diagrams have the same local ranks `(2,2)` but
global ranks one and two, proving that stalk dimensions alone are not a
sheaf.

This is a genuine finite-site sheaf result. It is not promoted as an
arbitrary constructible or derived base-change theorem.

## 5. Surface Hurwitz–Fox calculus

For an oriented genus-`g` surface with branch meridians, freeze the relator

```text
r = product_i [a_i,b_i] product_j g_j.
```

Sheet vectors are columns, permutation matrices act on the left, and the
presentation boundary uses the right Fox derivative. Its fundamental
identity is

```text
r-1 = sum_k (x_k-1) D_k^R r,
d1*d2 = rho(r)-I.
```

For a connected degree-`d` cover with `q` punctures,

```text
q>0:  H=(1, 1+d(2g+q-2), 0),
q=0:  H=(1, 2+d(2g-2), 1).
```

The closed `H2` is the global-invariant space. A noncommuting punctured-torus
`S3` control detects every left/right variance swap. The Euler characteristic
of this complex is `d chi(Y minus B)`, exactly the punctured term in the
master descent equation.

## 6. Why the master Euler bridge matters

The equality

```text
d chi(Y minus B)+sum_b c_b = chi(X)
```

is the first campaign relation that genuinely uses all of the following:

```text
ramification divisor     deg(R_f)=sum_b(d-c_b)
monodromy                c_b=cycle count of M_b
constructible sheaf      branch stalk rank c_b
surface Fox              punctured local-system Euler d chi(Y minus B)
curvature                cone correction -deg(R_f)
occurrence fold          local defects push forward into B_f.
```

It is not merely a repeated integer. It decomposes one global invariant into
different local and global carriers, with each adapter exposing exactly what
it forgets.

## 7. Normalized ramified base change

The raw fiber product of

```text
t^e = s^m
```

can be reducible and nonnormal. After normalization, with `d=gcd(e,m)`,

```text
number of components   d,
residual local degree  e/d,
local monodromy        M^m,
total tame defect      e-d,
branch stalk rank      d.
```

The same values appear in derivative, incidence, stalk, and normalized cone
routes. Direct and successive normalized pullbacks agree. The formula
`m(e-1)` is false in 121 of the 144 charged power panels, and full splitting
can remove branching entirely.

## 8. Composition, intermediate covers, and factorization

For finite separable maps

```text
X --g--> Y --h--> Z,
```

the intrinsic laws are

```text
R_(h o g)=R_g+g^*R_h,
delta_(h o g)=delta_g+e_g delta_h,
B_(h o g)=h_*B_g+deg(g) B_h.
```

The two relation cells must be retained. Their intermediate fibers form an
invariant block system, so punctured monodromy lies in an imprimitive wreath
product. Equality with the full wreath product is cover-dependent: explicit
ambient witnesses attain orders `8`, `72`, and `1152`, while known quartic
groups can be proper subgroups.

This connects algebraic factorization, constraint factorization, and
topological blocks without identifying any of them with polynomial
factorization alone.

## 9. Conical Gauss–Bonnet

Pulling back a declared smooth target metric across a local degree-`e` point
produces cone angle `2 pi e`. In normalized Euler units, the local correction
is `1-e`. Globally,

```text
smooth pullback mass = deg(f) chi(Y),
cone correction      = -deg(R_f),
total                = chi(X).
```

The identity respects composition and normalized local base change. Scaling
the target metric changes local magnitudes but not integrated curvature or
cone angles, so no canonical metric or metric-to-homology inversion is
claimed.

## 10. Relations, germs, EML, and occurrence folds

An algebraic inverse is kept relationally:

```text
F(t,x)=0.
```

Off the discriminant, ordered inverse germs correspond to ordered factors
`t-alpha_j(x)`, and analytic continuation permutes both in the same way. A
supplied local EML expression is an optional chart on this object, together
with its domain and path decoration. Nine charged charts are supplied; a
generic quintic and an elliptic-isogeny control remain relational. Their
absence is reopening data, not a nonexistence theorem.

At the differential level, occurrence cotangents fold to the relative
derivative. A second finite pushforward fold sends ramification occurrences
to coefficients of `B_f`, including collisions. The fold preserves
provenance only before aggregation and does not reconstruct based monodromy.

## 11. Proof relevance and ETP

Eight right-Fox traces and nineteen branch-spectrum traces are exact plain
certificates. Six frozen admission attempts all fail their literal boundary
signatures. In particular, semantic identities do not manufacture proof
cells.

The live reopening interfaces are

```text
missing/surface-right-fox-relator-proof-cell/v2
missing/branch-cycle-spectrum-proof-cell/v2.
```

They specify coefficient variance, word/cycle occurrence addresses,
orientation, declarations, child traces, verification laws, and charged
falsifiers. The result is a precise frontier, not a permanent ETP failure.

## 12. Trillion-scale symbolic descent

Four families over `i in [0,10^12)` carry affine target genus, branch count,
source genus, surface-generator, Fox-rank, sheaf-Euler, and curvature formulas.
Every surface generator is subdivided `10^12` times without materialization:

```text
C0 = d(1+m(L-1)),
C1 = dmL,
rank d1 = dm(L-1)+d-1,
rank d2 = d       for punctured surfaces,
          d-1     for closed surfaces.
```

The added ordinary vertex/edge pairs cancel, leaving the finite Fox homology.
Restriction, reverse reindexing, adapter evaluation, and six residue-stratified
base-change schemas commute coefficientwise. Exactly `4*10^12` virtual cover
instances and all subdivided cells remain unmaterialized.

## 13. The organizing decision

The preregistered tournament compared five possible organizers. Classical
monodromy scored highest raw (`54/65` available points) but was vetoed by the
wild and inseparable fixtures. The ramification-divisor spine scored `53/65`
and was the widest exact survivor. The six independent-review points were
awarded only after the clean Work 340 reconstruction.

The resulting architecture is

```text
intrinsic different/Fitting divisor
  |-- tame defect --> monodromy groupoid --> surface Fox
  |                                  \----> constructible stalks
  |-- pushforward --> branch divisor <---- occurrence fold
  |-- cone charge --> conical curvature
  |-- transitivity --> intermediate-cover factorization
  \-- schema lift --> virtual finite-curve families.
```

EML supplies optional local syntax; ETP supplies a possible proof-history
language only after exact admission. The poly line supplies the algebraic
relations and folds, while the Work2/topological line supplies paths,
monodromy, surface presentations, and higher coherence. Their unity is the
typed adapter complex, not a forced equality of carriers.

## 14. Promotion and reopening boundary

Promoted:

- the intrinsic different/Fitting ramification spine and Riemann–Hurwitz;
- projective rational and positive-genus transport;
- the declared finite constructible pushforward sheaf;
- surface right-Fox calculus;
- normalized tame base change;
- composition, intermediate blocks, and wreath containment;
- global conical Gauss–Bonnet;
- ordered germ/factor and occurrence/divisor folds;
- the exact ETP admission boundary;
- trillion-scale symbolic adapter descent;
- the master Euler descent relation.

Retained for discovery:

```text
general constructible/derived pushforward and base change
wild inertia, Swan, and arithmetic fundamental-group cells
missing/surface-right-fox-relator-proof-cell/v2
missing/branch-cycle-spectrum-proof-cell/v2
faithful global history adapters for occurrence folds
new EML-like generators and non-elementary analytic charts
external polyhedral scheduling and hardware extraction
higher cells for commuting adapter squares and obstruction classes.
```

Not claimed:

- one scalar or object-per-dimension ontology;
- inversion of the ramification divisor into ordered monodromy;
- a general sheaf theorem from seven finite diagrams;
- canonical metrics, automatic full wreath groups, or naïve base change;
- EML or ETP equational completeness;
- a classical sheet model for wild or inseparable maps;
- materialization of the trillion-scale families.

> **Freeze evidence, not ontology.**

# Wild Conductor Coherence Atlas

Status: operational atlas for Theory 22. Date: 2026-08-29.

## Master adapter complex

```text
lower inertia filtration I_r
        |
        | weighted fixed-space fold
        v
Artin conductor a = tame defect + Swan
        |                         |
        | conductor-discriminant | ordinary shadow (Swan=0)
        v                         v
different / R_f -------------> Work2 monodromy + surface Fox
        | pushforward                |
        v                            | punctured Euler
branch divisor B_f                   v
        |                      constructible sheaf on U
        |                            |
        +--------- GOS + invariant stalks --------+
                                                   v
                                  chi(X)=d chi(Y)-deg(R_f)

factorization tower --weighted induction--> conductor
occurrence addresses --fold---------------> B_f
constraint relation --cotangent length----> different
external ETP trace --declared boundary----> proof face
symbolic schema --coefficientwise lift----> every displayed adapter
```

The arrows are directed. Their endpoints are not identified.

## Carrier table

| Carrier | Retains | Exact outgoing adapter | Forgets |
|---|---|---|---|
| lower ramification filtration | every tested depth and invariant defect | weighted fold to Artin/Swan | based field generators |
| Artin conductor | tame plus wild total | conductor–different | individual jumps after summation |
| intrinsic different divisor | coordinate-free local/global multiplicity | pushforward, RH, tower transitivity | sheet order and filtration |
| permutation sheaf | restriction maps and invariant stalks | GOS plus boundary extension | Swan unless decorated |
| surface/Fox complex | tame monodromy and homology | Swan-zero specialization | higher inertia |
| factorization tower | intermediate degrees and blocks | weighted conductor induction | blocks after flattening |
| occurrence fold | addressed provenance | branch pushforward | provenance after collision |
| cotangent presentation | infinitesimal relation response | torsion Euler length | vanishing complex without a map |
| weighted depth grading | contribution by filtration level | local conductor fold | canonical cellular boundary |
| EML chart | supplied local analytic expression and branch | evaluation to characteristic-zero germ | wild characteristic-`p` meaning |
| external ETP proof cell | declared children, law, and boundary | face of supplied cube | frozen native admission |
| coherence cube | six faces and cubical incidence | higher witness among three adapter axes | arbitrary compositions and associators |
| symbolic family | affine laws over huge index domains | restriction, reindex, base change | concrete instances unless requested |

## Local formulas

For a local permutation representation `V`:

```text
tame(V) = dim(V)-dim(V^I),
Swan(V) = sum_{r>=1} codim(V^(I_r))/[I_0:I_r],
a(V)    = tame(V)+Swan(V).
```

For a finite separable local extension represented by `V`:

```text
a(V) = delta = length(Omega_torsion).
```

For `z^p-z=t^(-m)` with `gcd(m,p)=1`:

```text
tame  = p-1,
Swan  = m(p-1),
Artin = delta = (m+1)(p-1).
```

Guard: `u=s^p` is inseparable and has no classical `p`-sheet permutation
representation.

## Global formulas

Let `B=Y-U`. Then

```text
chi_c(U,V) = d chi_c(U)-sum_(y in B) Swan_y(V),

chi(X) = chi_c(U,V)+sum_(y in B) dim(V^(I_y))
       = d chi(Y)-sum_(y in B) a_y(V)
       = d chi(Y)-deg(R_f).
```

Guard: this determines Euler characteristics, not individual cohomology
groups.

## Factorization law

For `X -g-> Y -h-> Z` at compatible local branches:

```text
delta_(h o g) = delta_g + e_g delta_h.
```

The same intermediate-degree weighting governs the tested conductor and Swan
induction panels. Keep `e_g` and the middle block address until extraction;
flat totals do not reconstruct them.

## Base-change decision table

| Sector | Normalization rule | Valid promoted formula |
|---|---|---|
| tame power cover | split by `gcd(e,n)` | residual degree `e/gcd(e,n)` |
| Artin–Schreier monomial | remove all `p` powers from `mn` | new break `p-reduced(mn)` |
| arbitrary wild extension | not constructed | no promoted formula |
| inseparable map | reject permutation-sheet route | Hasse/radicial boundary only |

Do not apply `Swan' = n Swan` when `p` divides `n`.

## The coherence cube

```text
axes:
  0  different <-> conductor
  1  local     <-> global
  2  atomic    <-> factorized

vertices: 8
faces:    6
codimension-two edges in boundary(boundary): 12, all coefficient 0
```

Each face must name its certificate. Equal corner values alone do not supply
the face. The present cube is `wild-conductor-adapter-cube/v1`; it is a seed
for a higher theory, not that theory's completion.

## Object-per-level interpretation

Use a graded carrier

```text
G = direct_sum_r contribution(I_r),
fold(G)=a(V).
```

Allow rational weights. In particular, the tested cyclic-four character has
levels `1, 1/2, 1/2`. Promote a cellular object only after constructing an
actual differential and checking `d^2=0`.

## Constraint and calculus frontier

A relation cell `F(z,x)=0` supplies a cotangent presentation. The finite
separable tests support

```text
torsion Euler length(cotangent presentation) = different.
```

The next adapter must have a literal source complex, target vanishing-cycle
complex, chain map, and compatibility with tower and base-change faces. Do
not infer differentiation/integration or Stokes data from the scalar length.

For systems of equations, the natural candidate is the Jacobian/cotangent
complex of the complete intersection, followed by a conductor or vanishing
fold. This remains a discovery lane.

## EML and ETP routing

```text
characteristic-zero supplied analytic branch -> EML chart may be attached
positive-characteristic wild relation        -> keep algebraic/inertia form
exact conductor identity with declared trace -> external ETP proof cell
semantic equality without constructor        -> no frozen ETP admission
```

## Symbolic schema

For `p in {2,3,5}` and `0<r<p`, keep

```text
i in [0,10^12),
m(i)=p i+r
```

as one virtual family. Genus, Swan, Artin, different, and Euler are affine in
`i`. Base change transforms the formula; reversal transforms the index map;
neither operation materializes a cover. Total represented members:
`7*10^12`; materialized members: `0`.

## Failure guards and reopenings

| Tempting shortcut | Counterevidence | Reopening datum |
|---|---|---|
| cycles determine wild ramification | equal ordinary twins, unequal Swan | retain lower filtration |
| sheaf restrictions determine Swan | identical full finite diagrams | decorate the boundary |
| surface loops model wild inertia | Fox agrees only at Swan zero | construct arithmetic chain carrier |
| raw degree scales wild conductor | 118 naive formula failures | general Herbrand adapter |
| equal lengths give derived equivalence | zero supplied chain maps | cotangent-to-vanishing map |
| grading gives cell dimension | fractional weights, no boundary | intrinsic depth differential |
| identity gives ETP proof | frozen constructor count stays zero | native conductor signature |
| one cube gives a bicategory | no general composition/associator | compose several supplied cubes |
| symbolic means enumerated | seven trillion, zero materialization | demand-driven finite extraction |

## Promotion boundary

The selected organizer scores `71/77` before review and `78/84` after the
independent reconstruction. It loses only the six-point cotangent-derived
criterion. This score records evidence breadth; it does not choose an
ontology.

> **Freeze evidence, not ontology.**

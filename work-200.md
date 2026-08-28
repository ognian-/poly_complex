# Work 200 — an orthogonal observable screen

Status: complete.

Date: 2026-08-28.

Eighth work of the Interacting Semantic Carrier Atlas campaign.

## 1. Outcome

Work 200 subjects the interacting panels to seven independent readings:

```text
value and Jacobian transport
declared local-error correlation
directed path excess
unit graph distortion
weighted Hodge operators
declared Euclidean face curvature
implementation cost and affine schedules
```

The strongest common result is not that one observable dominates.  It is that
the complex makes their exact interfaces visible:

\[
\boxed{
\text{same semantics}
\not\Rightarrow
\text{same stability, path cost, metric, Hodge spectrum, curvature, or implementation cost}.}
\tag{200.1}
\]

Several useful laws nevertheless survive.  COPY and EML sharing act as the
same tangent-diagonal mechanism; branch jets follow the branch local system;
Hodge nullity retains homology under two metric declarations; and two
piecewise Euclidean declarations retain total boundary curvature while moving
it among vertices.

## 2. COPY and EML sharing at first order

At (x=0), the Work-184 EML macro is

\[
u=e^x=1,
\qquad z=e^u-\log u=e.
\tag{200.2}
\]

The expanded realization computes independent occurrences (u_L,u_R), while
the shared realization feeds one (u) into both ports.  The final-cell
Jacobian is

\[
(\partial_{u_L}z,\partial_{u_R}z)=(e,-1).
\tag{200.3}
\]

Pulling this covector back along the COPY diagonal gives

\[
e-1,
\tag{200.4}
\]

which is exactly the derivative computed by both realizations.

The same calculation also exposes a stability distinction.  Under the
declared first-order model in which each primitive contributes one unit of
local absolute error, independent expanded occurrence errors have coefficient

\[
e+2,
\tag{200.5}
\]

whereas the correlated shared occurrence has coefficient

\[
|e-1|+1=e.
\tag{200.6}
\]

The difference is exactly two.  This is a declared local-error model, not an
IEEE floating-point theorem.

The polynomial factor panel gives the same mechanism without transcendentals.
For

\[
p=x(y+z)
\tag{200.7}
\]

at ((x,y,z)=(2,1,-1)), the named gradient is

\[
(0,2,2).
\tag{200.8}
\]

The fresh-occurrence expression (x_Ly+x_Rz), in coordinates

\[
(x_L,y,x_R,z),
\]

has gradient

\[
(1,2,-1,2).
\tag{200.9}
\]

Pullback along (x\mapsto(x_L,x_R)=(x,x)) gives (200.8) exactly.  Independent
absolute perturbations have coefficient six, while COPY-correlated
perturbations have coefficient four.  Thus Work 198's algebraic COPY defect
and Work 200's tangent/error correction are two views of the same diagonal.

## 3. Branch transport and conditioning

Work 196 transports the root jet

\[
\frac{dy}{dx}=\frac1{2y}
\tag{200.10}
\]

through all sixteen branch states with zero failures; one circuit sends the
jet to its deck partner.  At base radii

\[
1,\frac14,\frac1{16},\frac1{64},
\]

the root magnitudes are

\[
1,\frac12,\frac14,\frac18
\]

and the derivative magnitudes are

\[
\frac12,1,2,4.
\tag{200.11}
\]

The first jet therefore transports exactly on the punctured panel while its
conditioning worsens toward the excluded discriminant.  Topological
transport and numerical conditioning are compatible but distinct layers.

## 4. Directed path geometry

Unit operation-edge length already distinguishes the two supplied native
faces:

| face | route lengths | excess |
|---|---:|---:|
| overlap triangle 23 | `(2,1)` | 1 |
| disjoint square 31 | `(2,2)` | 0 |

The square compares two equal-length routes.  The triangle compares a
two-step composite with a one-step macro edge.  This agrees with Work 197's
proof-lift distinction: unequal route length is visible before any proof
constructor is supplied.

EML sharing reduces primitive work from three cells to two but leaves critical
depth two.  In the bounded HDAG word panel, minimum target lengths have profile

```text
length 0: 1 target
length 1: 3 targets
length 2: 2 targets
```

Ten of the 40 words are minimum-length representatives; the other 30 have
excess two, for total excess 60.  Equal semantic realization therefore does
not fix path cost.

## 5. Acyclic cones do not force metric isometry

Work 199 found acyclic cones for EML sharing and the factor-coordinate
release.  With unit undirected edge metrics, both still contract distance.

For the 70 connected unordered EML pairs, the additive distance-decrease
profile is

\[
0^{\times21},\quad1^{\times42},\quad2^{\times7}.
\tag{200.12}
\]

Twenty-one pairs are identified.  For the factor star, the six-pair profile is

\[
0^{\times3},\quad2^{\times3},
\tag{200.13}
\]

and three leaf pairs are identified.  Both releases are nonexpanding, but
neither is an isometry.  Hence

\[
\boxed{\text{acyclic mapping cone}\not\Rightarrow\text{zero metric distortion}.}
\tag{200.14}
\]

## 6. Hodge readings of the native disk

Using the Work-195 integral boundary matrices, Work 200 declares two chain
metrics:

1. unit weights on all cells;
2. weight four on the shared edge (e_{45}), unit weights elsewhere.

The adjoints and Laplacians are recomputed over (mathbb Q).  Both have
nullities

\[
(1,0,0),
\tag{200.15}
\]

matching the disk's Betti numbers.  Their traces differ:

| declaration | \(\operatorname{tr}\Delta_0\) | \(\operatorname{tr}\Delta_1\) | \(\operatorname{tr}\Delta_2\) |
|---|---:|---:|---:|
| unit | 12 | 19 | 7 |
| shared edge weight 4 | \(21/2\) | \(47/2\) | 13 |

The complete characteristic polynomials are retained in the executable
report.  Nullity reflects homology here; trace and spectrum reflect the
declared metric.

## 7. Unit lengths still do not determine face angles

Both Euclidean declarations assign squared length one to all six native
edges and use an equilateral triangle.  They differ only in the square face:

1. a Euclidean square with four angles (pi/2);
2. a unit rhombus with alternating angles (2pi/3,pi/3).

Using boundary curvature

\[
\kappa(v)=\pi-\sum_{F\ni v}\angle_F(v),
\tag{200.16}
\]

the vertex order `(9,10,11,19,20)` gives

\[
\frac{\kappa_{\square}}\pi
=\left(\frac12,\frac16,\frac23,\frac12,\frac16\right)
\tag{200.17}
\]

and

\[
\frac{\kappa_{\lozenge}}\pi
=\left(\frac23,0,\frac23,\frac13,\frac13\right).
\tag{200.18}
\]

Both sum to (2), the boundary Gauss--Bonnet value for a disk, but their local
curvature differs.  Even unit edge length plus incidence does not select a
unique angle structure.

## 8. Cost models deliberately disagree

The expanded EML realization has three primitive cells, no fanout
materialization, and depth two.  The shared realization has two primitive
cells, one fanout, and depth two.

| model | primitive weight | fanout weight | expanded | shared | winner |
|---|---:|---:|---:|---:|---|
| compute dominant | 10 | 1 | 30 | 21 | shared |
| fanout dominant | 1 | 4 | 3 | 6 | expanded |

Both candidates compute the same function and derivative.  The winner is a
property of the declared resource algebra, not intrinsic semantics.

## 9. Honest affine-schedule comparison

The bounded iteration domain is

\[
D=\{(i,j):0\le i<2,\ 0\le j<3\},
\tag{200.19}
\]

with four reduction dependences

\[
(i,j)\prec(i,j+1).
\tag{200.20}
\]

The schedules

\[
\theta(i,j)=(i,j)
\quad\text{and}\quad
\theta'(i,j)=(j,i)
\tag{200.21}
\]

preserve all four dependences and retain the same six operation instances.
The reverse schedule ((i,-j)) violates all four.

By contrast,

\[
x(y+z)=xy+xz
\tag{200.22}
\]

changes the operation multiset from one addition and one multiplication to
one addition and two multiplications.  It is an exact algebraic decomposition
rewrite, not an affine schedule change.  This small control is deliberately
an existing-technique comparison, not a performance benchmark or a claim to
replace e-graphs or polyhedral compilers.

## 10. Consequence and scope

The screen identifies a promising multi-layer bridge for the tournament:

```text
occurrence diagonal
    -> value/Jacobian pullback
    -> correlated stability model
    -> graph contraction and path cost
    -> hardware-dependent extraction
```

It also retains the geometric fork:

```text
integral incidence
    -> homology / Hodge nullity
    + declared chain metric -> spectrum
    + declared face metric  -> curvature
```

The executable reconstructs only the bounded panels and never replays a
predecessor experiment.  Fourteen focused attacks are rejected.  No metric,
Hodge star, curvature, stability model, schedule, or cost is made canonical.

The report identifier is

```text
Coh_poly/work200-interaction-observable-screen/v1
```

with digest

```text
715430b2acfe93a478046b867bb2419b66b500ae1f30c8fad38e85f44e763cd5
```

Work 201 will score the surviving lanes without erasing the counterexamples
or forcing one ontology to win.

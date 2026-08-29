# Theory 25 — Formal Non-Diagonal Transport and Higher Residue

Status: additive theorem synthesis. Date: 2026-08-29. Predecessor:
`theory-24.md`.

## 1. What changed

Theory 24 built a literal diagonal Fourier/join comparison and a general
theorem-certified derived span, but stopped at the leading residue term.
Theory 25 crosses both boundaries in one controlled formal family:

```text
f_lambda = x^3+y^4+lambda*x^2*y^2.
```

It constructs the full higher-residue pairing coefficientwise, its
Gauss–Manin transport, and a literal formal chain map from the non-diagonal
Brieskorn carrier to the fixed phase-decorated `K_(3,4)` join carrier.  The
result is strict after its basepoint, phase, orientation, and formal path are
retained.  It is not promoted as a canonical bare or analytic map.

The governing rule remains:

> **Freeze evidence, not ontology.**

## 2. The local contraction and its perturbation

For the diagonal basepoint `f_0=x^3+y^4`, the Koszul complex of
`(3x^2,4y^3)` strongly retracts onto the six top forms

```text
x^i y^j dx dy,    0<=i<2, 0<=j<3.
```

Two literal contractions, reducing first in `x` or first in `y`, satisfy

```text
delta h + h delta = id-i p,
p i=id,
h^2=p h=h i=0.
```

Their homotopies are genuinely unequal, but their differences are explicit
Koszul boundaries.  Representative dependence is therefore retained as
proof-relevant gauge data rather than mistaken for semantic ambiguity.

With

```text
A = lambda d(x^2 y^2) wedge + u d,
```

homological perturbation gives

```text
p_A = p(1+A h)^(-1).
```

The transferred differential on the six top forms is zero because `A`
annihilates top degree.  The corrected projection is nevertheless nontrivial:

```text
x^2     = -(2/3) lambda x y^2,
y^4     = -(1/4)u + mixed terms,
x^2y^2  =  (1/6)lambda*u*x + mixed terms.
```

These are exact formal integration-by-parts relations.  The Neumann formula
is coefficientwise: every requested `(lambda,u)` coefficient uses finitely
many operations.  No analytic convergence is inferred.

## 3. The full formal higher-residue pairing

For

```text
f=x^a+y^b+lambda*x^r*y^s,
```

the Čech-chart inverse partials have closed schemas

```text
[lambda^n] 1/f_x
 = (1/a)(-r/a)^n x^(-(a-1)+n(r-a)) y^(ns),

[lambda^n] 1/f_y
 = (1/b)(-s/b)^n x^(nr) y^(-(b-1)+n(s-b)).
```

Iterating

```text
a_0=-h/f_j,
a_k=f_j^(-1) partial_j(a_(k-1))
```

and taking the Čech residue constructs every coefficient of the formal
higher-residue pairing.  Kim–Kim's local-cohomology theorem identifies this
coefficientwise construction with Saito's pairing, after the explicit
`u -> -u` convention transport.

For the primary family the leading matrix is the perfect `E6` residue
anti-diagonal with unit `1/12`.  Positive, odd, even, and mixed `u`
coefficients occur, with

```text
K_k(alpha,beta)=(-1)^k K_k(beta,alpha).
```

This resolves Theory 24's former eight-point frontier in the formal sense.  A
formal series is its coefficient family; it is not an actually printed
infinite matrix.  Theory 24 therefore reaches `112/112` under its own rubric.

An important counterexample is retained: applying the leading residue to an
HPL-reduced product is not the higher pairing.  Quotient reduction and
local-cohomology dualization are distinct operations.

## 4. Gauss–Manin transport

In the chosen sign convention,

```text
nabla_lambda = partial_lambda + (x^2 y^2)/u.
```

Although this formula displays `u^-1`, the primary connection matrix is
regular.  The reason is intrinsic:

```text
x^2 y^2 = (y^2/3) partial_x(x^3+y^4).
```

The deformation tangent is zero in the leading Jacobian algebra.  By
contrast, for

```text
x^4+y^4+lambda*x^2y^2
```

the tangent survives, a simple `u^-1` pole appears, and the discriminant is
`lambda^2-4`.  Thus regularity is evidence about this deformation, not an
artifact of notation or constant Milnor rank.

The exact formal connection matrix `A(lambda,u)` satisfies

```text
partial_lambda K = A(u)^T K + K A(-u).
```

The fundamental gauge

```text
partial_lambda G=-A G,    G(0)=Id
```

has no negative `u` powers and transports the pairing:

```text
G(u)^T K(lambda,u) G(-u)=K(0,u).
```

This is a literal cohomological trivialization on the formal disk.  It is not
yet a convergent global coordinate right-equivalence.

## 5. The non-diagonal join adapter

Let `H=G^(-1)` and let `F_join` be Theory 24's phase-decorated Fourier map to
the six character cycles of `K_(3,4)`.  Then

```text
F_lambda = F_join H
```

is a literal formal chain quasi-isomorphism.  It specializes at `lambda=0`
to the diagonal map and satisfies

```text
K_lambda = H(u)^T K_join H(-u),
H M_lambda = M_join H
```

in `Q[[lambda,u]][C3 x C4]`.  The character group is retained rather than
replaced by untracked scalar roots of unity.

The strictness is typed.  The carrier includes:

- the diagonal basepoint;
- the formal path in the `lambda` disk;
- the `C3 x C4` phase torsor;
- orientation and suspension conventions;
- the raw/flat frame adapter;
- pairing and monodromy decorations.

Erasing those fields erases the theorem's canonicality.

## 6. Orthogonal controls

The non-diagonal `D4` germ supplies an independent route.  Over
`Q(c,s)/(c^3-2,s^2-3)`,

```text
U=(x+y/s)/c,
V=(x-y/s)/c,
x^3+xy^2=U^3+V^3.
```

The induced top-form map is invertible, preserves the four-dimensional
residue carrier, and composes with the `K_(3,3)` Fourier adapter.  Its residue
normalizations include

```text
Res(y^2)=-1/2,
Res(x^2)=1/6,
Res(Hess f)=4=mu(D4).
```

Nine explicit rapid-decay product rays give a symbolic Gamma/character
period matrix.  This validates the architecture by a route independent of
the primary HPL gauge.  It does not prove that every non-diagonal germ is
algebraically diagonalizable, and the Laplace comparison to finite Milnor
cycles remains a theorem arrow.

The curved exterior matrix factorization also deforms literally:

```text
delta_lambda^2=f_lambda Id,
{delta_lambda,partial_q delta_lambda}=partial_q(f_lambda) Id.
```

These derivative homotopies link factorization to the same Jacobian tangent
that controls the regular Gauss–Manin connection.  Ordinary antisymmetric HKR
cycles reach the six top forms, but curved-bar and Connes corrections are
still absent; ordinary HKR is not renamed periodic MF/HKR.

## 7. Object per dimension and higher coherence

The campaign strengthens the object-per-dimension line in a concrete way.
Form degree supplies the Koszul and de Rham incidences; formal order supplies
a filtration; flat/raw frame supplies a transport direction; character
cycles supply a topological realization direction.  These are not merely
labels on one vector space: their maps anticommute, retract, transport, or
intertwine by explicit equations.

The resulting parameter/frame/decoration cube has six literal faces and a
semantic filler.  It is a genuine local coherence object, but it is not
declared to fill one of the five old tesseract facets until its oriented
boundary is identified with a required old boundary.

This gives a precise bridge among the previously separate lines:

```text
poly/Koszul incidence
       -> HPL and higher residue
       -> Gauss-Manin frame transport
       -> Fourier/join topology
       -> factorization and derived comparison.
```

EML and ETP remain adjacent interfaces rather than ingredients silently used
in this proof.  EML can refine elementary-function cells feeding such
carriers, and external proof cells can register the new adapters, but neither
is identified with the formal Brieskorn complex.

## 8. Scope and remaining frontier

The Work-383--394 rubric closes at `106/113`.  The seven unawarded points are
localized:

```text
2  global coordinate naturality,
3  curved periodic MF/HKR chain realization,
2  primary analytic thimble realization.
```

Seven broader boundaries remain live: curved periodic HKR, primary analytic
thimbles, the rapid-decay-to-finite-cycle comparison, global coordinate
trivialization, five old coherence facets, positive characteristic, and
nonisolated/ICIS carriers.

The general theorem remains layered:

1. literal strict enriched transport for the primary formal family;
2. literal algebraic/period transport for the `D4` control;
3. coefficientwise higher-residue construction for guarded Fermat
   perturbation families;
4. Theory 24's theorem-certified derived span for general isolated
   characteristic-zero hypersurface germs.

No one layer is frozen as the ontology of all computations.

## 9. Classical inputs

The coefficientwise identification uses H. Kim and T. Kim,
[Higher residue pairings and an explicit local-cohomology formula](https://arxiv.org/abs/2304.11678).
The retained categorical pairing layer uses D. Shklyarov,
[Matrix factorizations and higher residue pairings](https://arxiv.org/abs/1306.4878),
together with Theory 24's separately typed comparison theorems.  These papers
certify their stated general arrows; they are not cited as if they contained
the literal local matrices built here.

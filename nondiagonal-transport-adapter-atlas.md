# Non-Diagonal Transport Adapter Atlas

Status: operational companion to `theory-25.md`. Date: 2026-08-29.

## Master route

```text
Koszul forms at f_0
  --strong contraction (i,p,h)--> Jacobian top forms
  --HPL p(1+A h)^(-1)----------> formal Brieskorn frame at f_lambda
  --Gauss-Manin H=G^(-1)--------> flat diagonal frame
  --phase Fourier map-----------> H_1(K_(3,4))
  --classical theorem-----------> analytic vanishing cycles.
```

The first four arrows are literal on their declared formal or chain carriers.
The final arrow is theorem-certified.  Do not erase this evidence-mode split.

## Carrier card

Every use of the primary adapter records:

```text
potential         x^3+y^4+lambda*x^2y^2
coefficient ring  Q[[lambda,u]]
basepoint         lambda=0
Jacobian frame    {1,y,y^2,x,xy,xy^2} dx dy
target            phase-decorated H_1(K_(3,4))
phase torsor      C3 x C4
formal path       basepoint-to-lambda in the formal disk
pairing           full higher-residue series
monodromy         Q[[lambda,u]][C3 x C4]
orientation       ordered x,y and oriented bipartite edges
evidence          literal formal map
analytic leg      external theorem certificate
```

## E6 coefficient recipe

To observe through `(lambda^L,u^U)`:

1. reduce polynomial top forms by the Fermat Koszul contraction;
2. iterate `A h` only through total order needed by `(L,U)`;
3. compute `p_A=p sum_n(-A h)^n`;
4. expand `1/f_x` and `1/f_y` only through `lambda^L`;
5. apply the two finite Phi recursions only through `u^U`;
6. select the `x^-1 y^-1` Čech residue;
7. build the connection from `p_A((x^2y^2)/u)`;
8. solve `G'=-A G`, invert coefficientwise to `H`;
9. multiply the six fixed Fourier character cycles by `H`;
10. check inverse, horizontality, pairing, boundary, and group-ring monodromy.

This is demand-driven formal observation.  It never requires an infinite
matrix to be materialized.

## Generic inverse-partial schema

For `f=x^a+y^b+lambda*x^r y^s`, use

```text
[lambda^n] 1/f_x
 = (1/a)(-r/a)^n x^(-(a-1)+n(r-a)) y^(ns),

[lambda^n] 1/f_y
 = (1/b)(-s/b)^n x^(nr) y^(-(b-1)+n(s-b)).
```

Before applying it, route through these guards:

| Guard | Accepted use | Forbidden inference |
|---|---|---|
| `r/a+s/b>1` | formal semiquasihomogeneous chart | global analytic triviality |
| `r/a+s/b=1` | chart away from declared discriminant | constant type at discriminant |
| `r/a+s/b<1` | formal coefficients where isolated | inherited Milnor type |
| bad characteristic | fork to wild/Cartier carrier | divide by vanished exponents |
| nonisolated leading part | derived/infinite carrier | finite Jacobian matrix |

## D4 orthogonal route

```text
x^3+xy^2
  --U=(x+y/s)/c, V=(x-y/s)/c-->
U^3+V^3
  --C3 x C3 Fourier------------>
H_1(K_(3,3)).
```

Keep the coefficient extension `c^3=2`, `s^2=3`, the top-form determinant,
the phase torsor, and branches of the rapid-decay rays.  The symbolic period
entries are

```text
(1/9) Gamma((i+1)/3) Gamma((j+1)/3)
      t^((i+j+2)/3) zeta_3^(r(i+1)+s(j+1)).
```

The ray-to-finite-cycle comparison is an external Laplace/vanishing theorem.

## Factorization route

The literal exterior factorization uses

```text
f_lambda = x(x^2+lambda*x*y^2)+y(y^3)
```

and satisfies

```text
delta^2=f_lambda Id,
{delta,partial_q delta}=partial_q f_lambda Id.
```

Use these equations to transport Jacobian action and deformation homotopies.
Do not treat ordinary antisymmetric Hochschild words as the completed curved
periodic HKR map.  Reopening requires curved bar chains and the Connes term.

## Coherence card

The primary cube has axes:

```text
lambda=0 / lambda,
raw / flat frame,
chain / pairing-and-monodromy decoration.
```

Its six faces are literal.  An old higher-coherence facet may be attached only
after an interface check proves equality of the complete oriented boundary;
matching prose labels are insufficient.

## Evidence modes

| Mode | Meaning |
|---|---|
| literal formula | source-level rational or symbolic map is present |
| coefficientwise theorem | every requested formal coefficient has a finite constructor |
| theorem-certified arrow | a named theorem supplies the comparison under stated hypotheses |
| symbolic period | exact Gamma/character expression, not numerical quadrature |
| guarded boundary | route remains open with an explicit reopening datum |
| refuted shortcut | a tempting implication has a counterexample or missing structure |

## Current boundary ledger

| Boundary | Reopening datum |
|---|---|
| global E6 coordinate change | integrate the infinitesimal field with convergence control |
| primary analytic thimbles | choose a morsification and explicit vanishing paths |
| rapid-decay to finite cycles | materialize the Laplace comparison |
| curved periodic HKR | construct curved bar/Connes-corrected cycles |
| old five facets | match a complete oriented semantic boundary |
| positive characteristic | provide Cartier/crystalline or l-adic carrier |
| nonisolated/ICIS | use a derived critical or complete-intersection carrier |

The campaign score is `106/113`; its three partial criteria are coordinate
naturality, curved periodic MF/HKR, and primary analytic thimbles.  The score
is a coverage audit, not a choice of ontology.

> **Freeze evidence, not ontology.**

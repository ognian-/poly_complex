# Theory321 — the missing collision fibre as an actual flat limit

This continues the actual elliptic fourfold and sections of Theory320, over
characteristic zero, not an arbitrary Hodge-class constructor. Put τ=t−4,
u=x₁−2, v=x₁+2, A=(x₂−2)(y₃−2)(y₄−4),
B=(x₂²−5)(y₃−3)(y₄−5). The two local section equations are

    ((uv−τ)A, uB).

At τ=0 their naive zero scheme contains the divisor u=0. That is not the
codimension-two specialization of the regular fibres. The missing operation
is schematic closure from τ≠0, equivalently saturation by τ.

## A monic flat-closure calculation

Near u=0, v is a unit and w=uv is an étale coordinate. The equations become
I=((w−τ)a,wb). Here a and b are products of disjoint local coordinates, up to
invertible factors; rescaling them removes the units. This assertion is actual
geometry: the three factors of A and three of B occur in different elliptic
coordinates, and the A and B level sets in any one coordinate are disjoint.
All their specified levels are unramified. The coordinate x₁ is unramified at
x₁=2 because y₁²=6. Thus these are normal-crossing charts, not a formal
assumption that the functions A,B are independent everywhere.

For any relatively prime squarefree coordinate monomials a,b,

    I:τ^∞ = J=((w−τ)a, wb, ab).

Indeed b((w−τ)a)−a(wb)=−τab, so J is contained in the saturation.
Over Q[τ], with w preceding the other variables, these three monic generators
have leading monomials wa,wb,ab. Their S-polynomials reduce to zero: the only
nontrivial one is −τab (coprimality of a,b is used here). Consequently the
standard monomials form a free Q[τ]-basis of the quotient. In particular it has
no τ-torsion, which proves the reverse inclusion and flatness. The calculation
persists under étale localization and faithfully flat completion.

The central fibre is the squarefree monomial ideal (wa,wb,ab). Its components
are w=a_i=0, w=b_j=0, and a_i=b_j=0, each with multiplicity one. This argument
also covers triple intersections of divisor factors. Away from u=0 the
original section pair is a relative regular intersection near t=4; there is
no additional saturation correction there. These local descriptions therefore
give the global flat closure of the actual family near t=4.

## The geometric cycle and its excess information

Write D₊={x₁=2}, D₋={x₁=−2}; each has divisor class 2h₁. The special cycle is

    Z₄^flat = (D₊+D₋)·B + A·D₊ + A·B.

All displayed intersections are proper. The terms over D₊ are the two ways
the moving and fixed equations meet as their common factor appears; merely
discarding the common divisor would lose them. Its six h_i h_j coefficients
are (20,18,18,18,18,18), exactly the class of the regular fibres. Subtracting
9h² again gives c₂(N)=2h₁h₂. This is a genuine algebraic specialization and a
native Work2 repair of this named family. It is not equality between the naive
nonpure scheme and the flat special fibre, and does not construct a new
non-divisor Hodge class.

## Checks and limits

The finite checker enumerates all assignments of up to three transverse
coordinates to A or B, including empty products. It verifies the saturation
identity, the monic Gröbner criterion, and reduced central monomial support.
The universal calculation with independent a,b is independently checked by
elimination with 1−zτ in Sage. The latter is one algebraic model, not an
independent proof of all étale chart assertions. Omitting ab leaves τ-torsion;
using the naive special fibre introduces a divisor. Both are hostile controls.

Authority: written algebraic/geometric proof with exact finite and elimination
companions. Baseline source: theory320-joint.md, its actual elliptic equations
and section divisors. No analytic Jacobian inverse is inferred at collision.

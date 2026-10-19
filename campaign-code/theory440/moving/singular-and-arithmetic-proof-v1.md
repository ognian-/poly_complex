# Simple-boundary eigenclasses and source arithmetic

These are additional receiver-local candidate results for root review. They
do not provide a regular target model, a specialized algebraic cycle or
descent of an individual divisor. The smooth exceptional-vanishing result
and the existing moving denominator 128 are separate inputs and conclusions.

## 1. The selected local singular sector is nonzero

At `s=±2`, `t²!=4`, the inherited target has four isolated singularities.
On the chart `x0=1`, set `u=x1⁴+s/2`, `a=x2`, `b=x3`, `c=x4`, `d=x5`.
The nearby equation is exactly

    u²-a⁸+b⁸+c⁸+t b⁴c⁴-d⁸ = epsilon,
    epsilon=(s²-4)/4.                                  (1)

At `epsilon=0` the polynomial is weighted homogeneous of degree eight
with weights `(4,1,1,1,1)`. Its local Jacobian algebra is

    C[a,d]/(a⁷,d⁷) tensor
    C[b,c]/(8b⁷+4t b³c⁴, 8c⁷+4t b⁴c³).

The binary factor has length 49 for `t²!=4`, hence the total length is 2401.
This length is inherited; the new calculation is the actual `e` character
and monodromy decomposition, including the differential volume.

The original group `G={(B,D,Q,H):2(Q+H)-B-D=0 mod8}` acts by phases
`(Q,B,D,H)` on `(a,b,c,d)`. A Jacobian monomial with exponents
`(r,j,k,l)` represents a differential with character
`(r+1,j+1,k+1,l+1)` on these four coordinates. The volume shift is essential.
Impose the actual G average and the original `rho_q²` minus condition.
At `t=0` exactly four monomials remain:

| `(r,j,k,l)` | Monodromy eigenvalue |
|---|---|
| `(1,6,6,1)` | `-i` |
| `(5,4,4,5)` | `i` |
| `(1,2,2,1)` | `-i` |
| `(5,0,0,5)` | `i` |

The monomial list is the exhaustive action of the actual 512-element
group, rather than a selected set inferred from the expected answer.
Omitting the differential volume gives the wrong rank three at `t=0`.
The adapter also reconstructs standard Jacobian monomial bases at changed
valid values `t=1` and `t=3/2`; each has exactly the same four-dimensional
selected sector and monodromy multiplicities. At `t=±2` the binary Jacobian
ideal has dimension one and the isolated formula is rejected.

For all `t²!=4`, the graded Jacobian quotient is a vector bundle with
constant Hilbert series over the connected smooth transverse parameter
space. The finite G action and weighted monodromy commute. Therefore their
character multiplicities are constant, which extends the calculation beyond
the three checked values. At each of the four singularities the selected
local Milnor cohomology has rank four, giving total local rank 16.

The source mechanism is Dimca, *On the Milnor fibrations of weighted
homogeneous polynomials* (1990), Theorem A and Example 1.11: the isolated
Jacobian algebra with the differential weight shift computes Milnor
cohomology. Geometric monodromy is the weighted coordinate rotation.
Here its eigenvalue on a basis form is

    zeta8^(4+(r+1)+(j+1)+(k+1)+(l+1)).                    (2)

Thus the selected monodromy has exact order four, with two copies of each
of `i` and `-i` per singularity. Its square is `-I`; its fourth power is
`I`. The actual native branch has `ord(epsilon)=4` at a simple zero of
`ell²-3`, by the inherited parameter formula. Its pullback therefore kills
this local selected monodromy. An order-two ramification would not suffice.

This is a concrete singular-geometry constraint and a useful input to the
next regular-model construction. It does not compute a global marked
specialization map, claim that the 16 local classes are already a specified
global basis, or identify a limiting algebraic cycle. Trivial local
monodromy alone does not construct a regular or semistable model. In
particular one cannot copy the smooth exceptional-vanishing proof onto
the singular target: its local selected vanishing sector is nonzero.

## 2. The source coefficient arithmetic keeps both quadratic characters

The actual resolution uses the complete finite center schemes, so it and
the correspondence `Gamma` are defined over the original parameter field.
The two order-four symmetry tests may be performed after adjoining `i`.
Galois conjugation sends each symmetry to itself or its inverse; their
`-1` eigenspaces are unchanged. The resulting zero exceptional cohomology
statement is therefore compatible with descent of the original marked
classes. This says nothing yet about Chow descent of their representatives.

For the new actual integral divisor classes `F_j=16D_j` on the fixed Fermat
surface, direct phase permutation `L_ab -> L_(ka,kb)` gives

    F0 -> F0,
    F1 -> chi_(-4)(k) F1,     k in {1,3,5,7}.

These are equalities of divisor **classes**. The retained actual target
classes `v1,v2` have inherited arithmetic characters `chi_2,chi_(-2)`.
For `n_j=-pi_*(Gamma*delta cup F_j)` in the integral-multiple construction,
the four possible coefficient-class characters are consequently

| Target | `n0` | `n1` |
|---|---|---|
| `8v1` | `chi_2` | `chi_(-2)` |
| `8v2` | `chi_(-2)` | `chi_2` |

The exact arithmetic probe checks the source permutations against the full
line Gram image and the inherited target action. A coefficient may vanish;
no nonvanishing is assumed here. This identifies the actual field-sensitive
operands of the new source construction and prevents a false inference
that eliminating exceptional coefficients also eliminates the two
quadratic characters. An invariant Betti/divisor class still needs a
line-bundle or cycle descent argument over the desired field. The existing
retained quadratic fields and integral Chow descent residuals remain.

Primary singular source: [Dimca, 1990](https://www.numdam.org/article/CM_1990__76_1-2_19_0.pdf),
pinned in `sources/source-pins-v1.json`. No source result or computational
receipt promotes itself. `automatic_promotions = 0`.

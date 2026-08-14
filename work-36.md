# Work log — the restricted binary geometric-`S4` pentagon scheme

This is the corrected record for `experiments/exp51_pentagon_variety.py`.
The experiment studies one deliberately small coordinate ansatz:

- edge labels are binary, `{0,1}`;
- a tetrahedron weight is constant on geometric vertex-permutation orbits of
  the six edges, leaving 11 coordinates `c0,…,c10`;
- the `2↔3` contraction is an unweighted sum over the one interior edge; and
- no branching, quantum dimensions, pivotal normalization, bubble/unit
  equations, admissibility data, or gauge quotient are included.

Accordingly, this is not the moduli problem of spherical `6j` symbols or
fusion categories.  Its exact result is a finite, nonreduced polynomial
scheme inside the restricted 11-coordinate tensor ansatz.

## 1. Exact scheme computation

For the nine boundary edges of a bipyramid, the unweighted `2↔3` identity
produces 74 distinct cubic polynomials.  They generate

`I ⊂ Q[c0,…,c10]`.

Sage/Singular gives the following exact data:

- `dim(R/I) = 0`;
- `length(R/I) = 113`;
- `length(R/rad(I)) = 20`;
- the primary decomposition has 20 zero-dimensional components; and
- their local lengths are
  `42^1, 15^2, 5^5, 2^4, 1^8`.

Thus the scheme is nonradical.  Only eight primary components have local
length one; the other twelve are nonreduced thickenings.  The phrase “20
points” refers only to the reduced geometric support.  It must not be used as
the length of the solution scheme.

The length check is consistent:

`42 + 2·15 + 5·5 + 4·2 + 8·1 = 113`.

This corrects the earlier inference that a zero-dimensional primary
decomposition into 20 factors made every factor maximal or the ideal
radical.  Zero-dimensional primary factors can, and here do, carry
nilpotent structure.

## 2. The 20 reduced support points

Enumeration over `QQbar` finds 20 distinct support points, all with rational
coordinates.  Their coordinate-value buckets are:

| reduced-support bucket | count | allowed coordinate values |
|---|---:|---|
| binary | 9 | `{0,1}` |
| half-integral sign family | 4 | `{−1/2,+1/2}` |
| signed integral | 7 | `{-1,0,1}` |

The nine binary points reproduce the earlier exhaustive `{0,1}` search.  The
four half-integral points form a `(Z/2)^2` sign orbit around the constant
`1/2` tuple: the signs of `(c2,c5)` and `(c4,c7)` flip together.  These are
four isolated support points, not a continuous family.

The trivial flat-connection tuple

`(1,0,0,0,0,1,0,0,1,0,0)`

is one of the support points.  There is also a different signed tuple on the
same support `{0,5,8}`, with `c5=-1`.  Equality of supports does not identify
that signed tuple with a group-cohomology associator.

Color complementation `0↔1` acts on the 20-point support with 13 orbits: six
fixed points and seven two-element orbits.  This is a symmetry of the
restricted coordinate solution set.

Rationality is likewise only a statement about this reduced support.  It
does not rule irrational normalized tetrahedral symbols out of a larger
state-sum or categorical moduli problem.

## 3. What the `1↔4` calculation records

For each reduced support point `p`, exp51 evaluates the bare one-tetrahedron
and four-tetrahedron contractions over the 64 boundary edge labellings and
collects

`R(p) = { Z1 / Z4_bare : Z4_bare != 0 }`.

Fifteen support points have a singleton recorded ratio set, with candidate
normalization constants `nu=1` or `nu=2`; five do not.  In particular, the
trivial flat-connection tuple and all four half-integral tuples have recorded
ratio `1/2`, hence candidate `nu=2` in this ansatz.

This is a coordinate-level scalar-normalization diagnostic.  It is not by
itself a classification of Turaev–Viro theories or spherical categories.
The experiment omits the categorical data listed at the start of this log,
and the ratio collector discards boundary cases with `Z4_bare=0` rather than
separately proving the required simultaneous vanishing.  The historical
shorthand “15 full-Pachner invariants” was therefore too strong.

## 4. Raw branching-dependent associator diagnostic

The experiment also evaluates the ordered cocycle representative

`omega(g01,g12,g23)=(-1)^(g01 g12 g23)`

as a raw six-edge table.  This table splits geometric orbit 8 and therefore
is not a literal 11-coordinate point in the geometric-`S4`-constant ansatz.
The trivial representative is orbit-constant and gives support `{0,5,8}`.

That comparison concerns raw coordinate representatives.  It is not a
categorical exclusion: branching conventions, gauge, pivotal normalization,
and normalized tetrahedral symbols have not been constructed.  The same
warning applies to raw Fibonacci and Yang–Lee `F` tables.  Their absence as
literal coordinate tuples among these 20 support points is not a no-go
theorem for their state sums.

## 5. Check inventory

The corrected exp51 inventory has 28 checks:

```text
§A  ideal and scheme structure                                      6 checks
    74 cubic generators; dimension 0; Groebner regression;
    20 primary components; length 113 versus reduced length 20;
    local lengths 42^1, 15^2, 5^5, 2^4, 1^8

§B  reduced support over QQbar                                      4 checks
    20 support points; rational coordinates; nine binary points;
    all 74 equations re-evaluated

§C  coordinate buckets                                             5 checks
    9 + 4 + 7; flat-connection tuple; constant 1/2 tuple;
    four-element sign orbit; signed tuple on support {0,5,8}

§D  color-complement symmetry                                      3 checks

§E  scalar 1↔4 ratio diagnostic                                    4 checks

§F  raw ordered-cocycle orbit diagnostic                           3 checks

§G  scope guards                                                   3 checks
```

## 6. Reproduction

Use Environment A:

```bash
conda run -n apoly python experiments/exp51_pentagon_variety.py
```

The load-bearing reproducible outputs are the scheme length `113`, reduced
length and support size `20`, the local-length multiset, and the `9+4+7`
support partition.  Timings are informational and machine-dependent.

## 7. Corrected conclusion

The 74 equations completely determine the binary, unweighted,
geometric-`S4`-constant pentagon scheme: it is zero-dimensional,
nonreduced of length 113, and supported at 20 rational points.  This is an
elegant finite classification of one restricted tensor ansatz, including its
infinitesimal multiplicities.  It is not a classification of rank-2 fusion
categories, normalized spherical `6j` symbols, or all subdivision-invariant
state sums.

The natural next questions are therefore scheme-theoretic and functorial:
identify the tangent/nilpotent directions of the twelve nonreduced local
factors; impose a complete normalized `1↔4` equation without discarding zero
denominators; and only then compare with convention-fixed spherical data.

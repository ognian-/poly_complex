# Theory203 independent cross-review B: cyclic algebra lane

## Verdict

The three modules rebuild cleanly and are internally consistent about the
cyclic-shift direction, pullback variance, and resultant sign.  I found no
placeholder, `sorry`, `admit`, `native_decide`, custom axiom, unsafe
declaration, or vacuous proposition.

The principal audit conclusion is a **scope clarification, not a bug**:

- the implemented representation is an ordinary polynomial representation
  `R[X] -> Matrix (ZMod N) (ZMod N) R`;
- the shift is bundled as a unit, making a future Laurent representation
  possible, but no Laurent-polynomial homomorphism or negative-exponent
  theorem is present;
- the resultant comparison is proved only for the linear polynomial
  `X - C a`, conditional on the general cyclic characteristic-polynomial
  identity; and
- that characteristic-polynomial identity is proved natively only for the
  concrete `N = 3`, `R = Z` hostile control.

Thus the modules are sound at their declared finite algebraic boundary.  They
must not yet be cited as a general Laurent determinant/resultant theorem or a
finite-cover approximation theorem.

## Files reviewed

- `env-lean/EnvLean/CyclicLaurentRepresentation.lean`
- `env-lean/EnvLean/CyclicCoverNaturality.lean`
- `env-lean/EnvLean/CyclicResultant.lean`

No module was edited during this review.

## Independent build and proof-authority audit

With the pinned Lean 4.33.0 toolchain, the command

```text
lake build EnvLean.CyclicLaurentRepresentation \
  EnvLean.CyclicCoverNaturality EnvLean.CyclicResultant
```

completed successfully (`3102 jobs`).

A source scan over all three files found none of:

```text
sorry  admit  axiom  opaque  native_decide  unsafe
Prop := True  TODO  FIXME  placeholder
```

The one finite matrix equality in `cyclicShift_charpoly_three` uses ordinary
kernel `decide`, not `native_decide`.  The remaining concrete calculations use
`compute_degree`, `norm_num`, and `ring`, all of which elaborate proof terms
checked by the kernel.

I ran `#print axioms` on every theorem in the three modules.  Each reported
only some subset of Mathlib's standard foundations

```text
propext, Classical.choice, Quot.sound
```

and no project-specific or custom axiom.

## Exact shift orientation

The convention is coherent but worth spelling out because two opposite
descriptions coexist naturally.

1. `cyclicPerm N` is translation by `+1` on `ZMod N`.
2. `cyclicShift R N` is defined using the permutation matrix of the inverse
   permutation.
3. The proved pointwise formula is

   ```text
   Matrix.mulVec (cyclicShift R N) v = fun i => v (i - 1).
   ```

Consequently, on coordinate functions the matrix acts by pullback along
translation by `-1`.  Equivalently, on delta-function basis vectors it sends
the basis vector at `j` to the basis vector at `j + 1`.  This is the expected
duality between a forward action on basis/chains and the inverse pullback on
functions.

`cyclicShiftUnit` is built from `cyclicPerm N`, but
`coe_cyclicShiftUnit` proves by definitional equality that its underlying
matrix is exactly the above `cyclicShift`.  There is therefore no hidden
inverse mismatch between the unit and matrix definitions.

What is not yet proved includes `cyclicShift ^ N = 1`, a formula for the
inverse action, and Laurent negative powers.  Those facts are plausible next
lemmas, not existing exports.

## Exact cover variance

For `h : M | N`, the quotient has the direction

```text
cyclicQuotient h : ZMod N ->+* ZMod M.
```

The corresponding function map is contravariant pullback:

```text
cyclicInflate R h : (ZMod M -> R) ->ₗ[R] (ZMod N -> R),
cyclicInflate R h v = v ∘ cyclicQuotient h.
```

The naturality theorem therefore says

```text
shift_N (inflate v) = inflate (shift_M v),
```

where each shift uses the same predecessor convention `i |-> i - 1` on
coordinate functions.  Its proof uses the exact identity
`q(i - 1) = q(i) - 1`, so the orientation is not inferred from cardinalities.

The tower law has the correct contravariant order.  For `L | M | N`,

```text
inflate_(L,N) = inflate_(M,N) ∘ inflate_(L,M).
```

The `2 | 6 | 12` theorem is a nontrivial regression instance of this law.

Important limits of the naturality result:

- it is an intertwining equality after `Matrix.mulVec` on inflated vectors;
- it is not a matrix conjugacy or equality between the two differently sized
  cyclic matrices;
- no pushforward, averaging, adjoint, normalization, or isometry is defined;
- injectivity/surjectivity of inflation is not part of the exported theorem;
  and
- no determinant comparison between cover levels follows merely from this
  intertwiner.

## Ring and finiteness hypotheses

The representation and cover modules assume only a commutative ring `R`.
They do not require a field, integral domain, characteristic zero, or analytic
norm.  `NeZero N` (and analogously `M`, `L`) keeps the cyclic index finite and
excludes the `ZMod 0` integer case.

The resultant module additionally assumes `Nontrivial R`; its general matrix
identity has a finite decidable index type.  These are algebraic determinant
and resultant statements, so zero divisors remain allowed.  No analytic or
spectral conclusion is encoded by the hypotheses.

## Resultant order and parity sign

The general matrix theorem is precisely

```text
det (A - a I)
  = resultant (charpoly A) (X - a) (card ι) 1.
```

The order is significant.  Since `charpoly A` is normalized as
`det (X I - A)`, evaluating it at `a` gives `det (a I - A)`.  Passing to
`det (A - a I)` contributes the dimension parity, and Mathlib's ordered
resultant with `X - a` in the second slot carries exactly that sign.  The
proof explicitly invokes `Matrix.det_neg`; the sign is not hidden in an
absolute value.

After assuming

```text
(cyclicShift R N).charpoly = X ^ N - 1,
```

the cyclic specialization is

```text
det ((X - a)(cyclicShift))
  = resultant (X^N - 1) (X - a) N 1.
```

Reversing the resultant arguments gives

```text
resultant (X - a) (X^N - 1) 1 N
  = (-1)^N * det ((X - a)(cyclicShift)).
```

This is the expected `(-1)^(1*N)` commutation factor.  The odd hostile control
fixes the convention unambiguously:

```text
N = 3, a = 2:
det (shift - 2 I)                         = -7,
resultant (X^3 - 1) (X - 2) 3 1          = -7,
resultant (X - 2) (X^3 - 1) 1 3          =  7.
```

Thus swapping the two resultant arguments or replacing `shift - a I` by
`a I - shift` without a parity correction would be an error.  In
characteristic two the sign naturally collapses, but the theorem remains
valid.

The explicit natural-number arguments to `resultant` are also part of the
statement.  The review found no theorem suppressing these degree bounds or
automatically replacing them with actual polynomial degrees.

## What the polynomial representation actually proves

`cyclicPolynomialRep` is a genuine ring homomorphism from `R[X]` to square
matrices.  The modules prove:

- constants map to scalar matrices;
- `X` maps to the cyclic shift;
- addition and multiplication are preserved;
- determinant is multiplicative after polynomial factorization; and
- polynomial actions commute with inflation along every finite cyclic cover.

These are uniform in the nonzero cover degree and are stronger than a finite
numerical receipt.

However, determinant multiplicativity for arbitrary `p*q` must not be
confused with a general resultant formula.  There is no theorem of the form

```text
det (p(cyclicShift_N)) = resultant (X^N - 1) p ...
```

for an arbitrary polynomial `p`, nor a reversed-order theorem carrying the
general `(-1)^(N * degree p)` factor.  The only determinant/resultant bridge
present is the linear client `p = X - a`.

Moreover, the uniform characteristic-polynomial identity

```text
charpoly (cyclicShift R N) = X^N - 1
```

is an explicit hypothesis of the general cyclic linear theorem.  The module
constructs it only for `R = Z`, `N = 3`.  The theorem is therefore not yet a
self-contained all-`N` cyclic resultant theorem.

## Laurent boundary

Despite the filename and the import of Mathlib's Laurent-polynomial module,
no declaration in the reviewed files has a Laurent-polynomial domain.  The
implemented object is deliberately **Laurent-ready** because
`cyclicShiftUnit` supplies an invertible target for the Laurent generator.
The following remain unconstructed:

1. a ring homomorphism from `R[T,T^-1]` to cyclic matrices;
2. evaluation of negative powers and an explicit inverse-shift formula;
3. Laurent naturality along cyclic covers;
4. clearing-denominator compatibility for determinants/resultants;
5. a general Laurent resultant formula; and
6. any Mahler-measure, Fuglede--Kadison determinant, or cover-limit theorem.

This boundary is already described honestly in the module header.  Downstream
summaries should preserve the adjective “Laurent-ready” until at least items
1--3 are implemented.

## Recommended next proof obligations

The most economical successor sequence is:

1. prove `cyclicShiftUnit ^ N = 1` and expose the inverse/predecessor action;
2. construct the Laurent-polynomial evaluation homomorphism using the shift
   unit and prove its coefficient/generator/negative-power lemmas;
3. extend `cyclicInflate_polynomial_intertwines` to that Laurent map;
4. prove the characteristic polynomial `X^N - 1` uniformly over a nontrivial
   commutative ring;
5. prove the arbitrary-polynomial determinant/resultant identity with actual
   degree and order conventions explicit; and
6. only then attach the existing unit-circle zero guards and source-scoped
   analytic approximation theorem.

Useful hostile controls should include both an odd and even cover, a Laurent
monomial with negative exponent, a polynomial of degree strictly below its
declared resultant bound, and a cyclotomic factor producing a determinant
zero.  These would test exactly the conventions which the current linear
`N = 3` control cannot exercise.

## Final assessment

The lane is green and appropriately scoped.  Its strongest present result is
a functorial ordinary-polynomial action on finite cyclic covers together with
an orientation-correct linear resultant client.  Its most important missing
step is not another numerical cover: it is the general algebraic bridge from
the Laurent-ready unit to a true Laurent representation and from the linear
resultant identity to arbitrary polynomials.  The analytic `L^2`/Mahler
frontier should remain guarded until that algebraic layer is complete.

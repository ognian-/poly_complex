# Independent CM11 geometric and integral audit

Advisory packet for root adjudication; `automatic_promotions = 0`. Initial
repository baseline: `ac9f74d830d5bdab2bfb977a7e221548c8739b08`. The exact
input digests, independent implementation, and completed reconstruction are
in [the receipt](independent-cm11-review-v1.json) and
[the matrix-model script](independent_cm11_review_v1.py). This review owns no
atlas or grammar promotion. No Lean verification of the geometric statements
is claimed.

The quotient endomorphism, maximal endomorphism order, and full geometric NS
marking pass this independent reconstruction, with the source, orientation,
and scope qualifications below. The integral invariant theta-degree
obstruction also passes, but its strongest proof is substantially simpler
than the proposed dependency chain: an elementary orbit sum of actual
divisors already proves it. This is a historical reopening of an inherited
operand, not a consequence that depends on the new order enlargement.

## A short actual-divisor proof of the universal obstruction

Write `A = Jac(y² = x¹¹ − 1)` over `F3`, let `Theta` be its canonical
principal polarization class, and choose the deck automorphism `zeta` over
`F243`. Let `gamma` denote arithmetic Galois conjugation, so
`gamma(zeta) = zeta³`. Form the actual signed divisor class

    B = 2 Theta − (1 + zeta⁵)^*Theta.

Under the principal polarization identification its endomorphism is

    u_B = 2 − (1 + zeta⁻⁵)(1 + zeta⁵)
        = −(zeta⁵ + zeta⁻⁵).

The residues `±5·3^j`, for `0 <= j < 5`, run through all ten nonzero
residues modulo 11. Therefore

    sum_j u_(gamma^j B) = −sum_(a=1)^10 zeta^a = 1.

The integral injection `NS(Abar) -> End(Abar)` implies

    B + gamma(B) + ... + gamma⁴(B) = Theta in NS(Abar).

For every integral functional `c` on these actual divisor classes that is
fixed by `gamma`, this identity gives

    c(Theta) = 5 c(B).

Every actual integral one-cycle defines such an integral functional by
intersection, and an invariant numerical class gives an invariant
functional. This includes signed cycles and arbitrary nonhomomorphic
curves when their numerical functional is invariant. The Abel curve is
defined over `F3` using infinity as basepoint and has theta degree 5, so the
degree ideal is exactly `5Z`.

This proof needs neither the new `h`, the full old order, a complete NS
basis, maximality, nor the hypothesis that all integral dual functionals are
algebraic. It uses actual signed divisors and their NS classes. It asserts
no equality of the displayed divisors in Pic or Chow. Pic-zero errors are
irrelevant to intersection degrees.

The independent matrix calculation verifies the orbit identity. In the
retained original 25 coordinates, `B` is `(1,1,1,1,1,0,...,0)`. The old
Theory388 divisor lattice also has an integral preimage of theta under the
five-term norm map. Independently, its invariant integral dual has degree
vector `(5,0,0,0,0)` in one exact kernel basis. These are two additional
checks of the same obstruction, not independent mathematical families.

The obstruction persists over `F_(3^n)` whenever `5` does not divide `n`,
because the same five-element Galois action is generated. Over `F243` that
action becomes trivial. There is then an actual integral signed cycle of
degree one,

    5[C] − (1 + zeta + pi)_*[C],

because the second term has theta degree 24. Its functional is not
`F3`-invariant. The exact computation checks this counterexample to any
unqualified geometric or field-independent degree-divisibility claim.
Neither termwise difference nor its degree is an effectivity claim.

For rational invariant cycles, `[C]/5` has degree one. Any rational
invariant functional of degree one whose multiple by an integer `m` is
integral must have `5 | m`; `[C]/5` achieves denominator 5. This concerns
theta-degree normalization. A separately prescribed entire functional may
have additional realization or denominator requirements.

## The actual kernel quotient

The curve is smooth of genus five: in characteristic three its affine
partial derivatives cannot vanish simultaneously on `y² = x¹¹ − 1`, and
the usual odd-degree hyperelliptic completion has one smooth point at
infinity. Put `P = (0,i)` with `i² = −1`. At `P`, `x` is a uniformizer
and

    (y − i)(y + i) = x¹¹

with `y+i` a unit. At infinity, `y` has pole order 11. Thus
`div(y−i) = 11(P−infinity)`. The class `D = P−infinity` is nonzero:
otherwise a function with one simple pole would identify a genus-five
curve birationally with `P1`. Its exact order is 11.

The deck automorphism fixes `P` and infinity, so `D` belongs to
`ker(1−zeta)`. Its quotient curve is the `y`-line. The action on the
ten-dimensional rational Tate module has characteristic polynomial
`Phi_11`, hence `deg(1−zeta) = Phi_11(1) = 11`. One may equivalently use
the faithful cyclotomic degree-ten action and the absence of invariant
cohomology. Since 11 is prime to the characteristic, this kernel is finite
etale of rank 11. Its eleven geometric points are exactly the group
generated by `D`. Equality here is equality of finite group schemes after
base change, not just inclusion of a selected point.

The Frobenius morphism `pi` sends `P` to `(0,−i)`. Since
`div(x) = P + (0,−i) − 2 infinity`, one has `pi D = −D`. Consequently
`pi+1` kills the entire kernel scheme. The quotient universal property
gives the unique homomorphism

    h (1−zeta) = pi+1.

Uniqueness descends `h` to `F243`, where both morphisms in the
factorization are defined; the kernel points may be checked in a larger
field. In fact the computed `h` is not defined over `F3`.

Composition order matters. In a left cyclotomic coefficient basis,

    h = (pi+1)(1−zeta)^−1
      = (1−zeta)^−1 + (1−zeta³)^−1 pi.

The independent matrix calculation rejects the opposite quotient order.
It also verifies `deg(pi+1)=220` and `deg(h)=20`, consistent with the
degree-eleven quotient. The separability is harmless: `pi+1` has identity
differential and both quotient factors have degree prime to three.

## The actual algebra and its orientation

The inherited point counts are a necessary input to this changed full-End
claim. I recomputed the five inexpensive counts directly, obtaining
`4,10,28,82,364`. Newton identities and the functional equation give

    char_pi(X) = X¹⁰ + 24 X⁵ + 243.

There is a genuine orientation choice in writing
`pi⁵ = alpha = −12 + 3g(zeta)`, with `g(zeta)² = −11`. It must not be
silently identified with a previously unprovided crystalline or
characteristic-zero root marking. Here is an intrinsic justification that
does not rely on a Jacobi-sum variance convention.

The cyclotomic action has degree ten on a Tate module of dimension ten,
so its centralizer has dimension ten. The faithful rational Tate
representation implies that its centralizer within `End^0(Abar)` is
exactly `Q(zeta)`. As `3⁵ = 1 mod 11`, `pi⁵` commutes with `zeta` and
therefore belongs to this field. Commutation with `pi` puts it in the
fixed quadratic field `K0 = Q(sqrt(-11))`. Its quadratic equation is
`T²+24T+243=0`. Replacing the actual deck generator by a nonsquare power
exchanges `g` and `−g` while retaining the relation
`pi zeta = zeta³ pi`. Thus an actual generator can be chosen with the
displayed plus sign. This is an explicit normalization choice.

The algebra generated by the actual automorphisms and Frobenius is the
cyclic central simple algebra

    D = (Q(zeta)/K0, sigma, alpha), sigma(zeta)=zeta³,

of `K0`-degree five and rational dimension 50. Its abstract unital map
to the actual endomorphisms is injective because the cyclic algebra is
simple. The local calculation below also shows it is a division algebra.

There is no possible extra geometric endomorphism algebra after further
finite extension. On the Tate module `pi⁵` has eigenvalues `alpha` and
`bar(alpha)`, each of multiplicity five. Their valuations at either
chosen prime above three differ (`1` versus `4`), so their ratio is not
a root of unity. Every geometric endomorphism is defined over a finite
extension and commutes with some power of `pi⁵`; the two eigenvalues of
that power remain distinct. The centralizer dimension is therefore
`5²+5²=50`. The actual dimension-50 cyclic subalgebra attains this
upper bound. This argument needs faithful Tate realization, not an
unmentioned integral Tate-surjectivity theorem.

## Independent order and maximality reconstruction

The review implementation imports none of the campaign's multiplication
or adjunction code. It realizes the cyclic algebra by matrices over
`E=Q(zeta)`: `a` acts diagonally by
`a,sigma(a),...,sigma⁴(a)`, and `pi` is the cyclic shift with wrap
coefficient `alpha`. Ordinary matrix products satisfy
`pi a = sigma(a) pi`. The first matrix row reads off the five left
coefficients. Rosati is reconstructed from its antiautomorphism property,
`zeta^dagger=zeta^−1`, and `pi^dagger=3 pi^−1`.

Starting from the 90 old actual monomials and adjoining `h,h^dagger`,
exact integral lattice closure gives successive indices
`11⁴,11³,11²,11,1`. The resulting rank-50 lattice equals the supplied
order up to a unimodular basis change; its old-order index is `11¹⁰`.
It contains one, is stable under adjunction and right multiplication by
the generating set, and is generated by actual endomorphisms. This
proves multiplication closure, not merely a finite numerical rank test.
It contains the center's integer ring, explicitly
`(1+g)/2 = 1 + sum_(a square mod11) zeta^a`.

In the matrix realization the absolute reduced trace is
`Tr_(E/Q)(matrix_trace)/5`. This equals the supplied trace of the
coefficient of `pi⁰`. Its exact order Gram determinant is
`3⁴⁰ 11²⁵`. The ordinary regular trace would multiply every Gram entry
by five and its determinant by `5⁵⁰`; the hostile normalization check
rejects that substitution.

The local calculation is independent of the observed discriminant.
The center has discriminant `−11`. Three splits in it, and `E/K0` is
unramified of degree five at both primes over three. The two valuations
of `alpha` are 1 and 4; hence both cyclic local invariants have
denominator five. The local Schur indices are five. At the prime over
11, `alpha` is a unit congruent to `−1`. Hensel's lemma applied to
`X⁵−alpha` at `X=−1` gives a fifth root in the local base field, since
the derivative is a unit modulo 11. This already makes `alpha` a norm
and splits the algebra there. All remaining finite places are unramified
with unit parameter, so the cyclic algebra splits there; the imaginary
center has no real place.

Nebe–Steel, Definition 3.1 and Theorem 3.3/Corollary 3.4, identify the
reduced-trace discriminant and its local exponent `s(s−t)`. **Lemma
3.11, on PDF page 5, is additionally needed** for the absolute center
factor. In this application each division place contributes `3²⁰`,
and the center contributes `11²⁵`. Thus a maximal order has absolute
discriminant `3⁴⁰ 11²⁵`, equal to the independently computed result.
The contained actual order is therefore maximal, and the dimension-50
ambient argument identifies it with `End(Abar)`.

## Integral NS and the dual lattice

For a principal polarization the integral map
`NS(Abar) -> End(Abar)^dagger` is injective. We use no general theorem
claiming integral surjectivity. For each integral basis element `e_i`
of the full order, the divisor `e_i^*Theta` is actual, as are the signed
polarizations obtained from `(e_i+e_j)^*Theta`. Their operators are
`e_i^dagger e_i` and `e_i^dagger e_j + e_j^dagger e_i`.

I reconstructed these **pullback** norms directly, using the opposite
norm orientation from the primary script's curve pushforwards. Their
1275 generators give exactly the integral kernel lattice of
`dagger−1`, not just the rational fixed space. The determinant/index
comparison is one. Hence the actual-divisor lower bound and integral
symmetric-endomorphism upper bound coincide. The full geometric NS
marking follows at all primes, including 3 and 11. Its Rosati Gram
determinant is `3²⁰ 11¹⁰`, and its enlargement over the prior recipe
has index `11⁶`.

The reconstructed Galois action is `u -> pi u pi^−1`. This is the
arithmetic action on endomorphisms and divisor classes. It is **not**
the degree-scaled isogeny pullback `u -> pi^dagger u pi`. The row
convention consequently sends functionals by `F^(-transpose)`. I
reconstructed that action and its exact integral fixed kernel; the dual
fixed rank is five and its theta-degree ideal is `5Z`. The all-norm
curve-functional lattice has index `3²⁰ 11¹⁰` in the full dual, which
is prime to five. This gives the second, index-based proof of the same
degree obstruction. The old actual divisor dual gives `5Z` as well.

These calculations do not identify the whole dual with actual curve
functionals. Such an identification is unnecessary for the obstruction.
They also do not identify numerical relations with rational equivalence.

## Source verification, acceptance, and successors

The actual pinned PDFs were read. Their hashes agree with the source
manifest. The online primary Nebe–Steel PDF was also checked at
`https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/divalg.pdf`.
Milne's pinned *Abelian Varieties*, version 2.0 (March 2008), supplies
the applicable facts at:

- Proposition 8.4, printed pages 35–36 / PDF pages 41–42: Pic-zero
  kernel characterization.
- Remark 8.11(f) and Remark 8.12, printed page 39 / PDF page 45:
  quotient universal property, prime-to-characteristic etaleness, and
  the separable-isogeny quotient.
- Theorem 10.15 and Corollary 10.18, printed pages 49–50 / PDF pages
  55–56: faithful Tate realization and the integral NS injection.
- Proposition 14.2, printed pages 61–62 / PDF pages 67–68: the rational
  Rosati identification, which is not misused as integral surjectivity.

The new geometric order and full NS result may be admitted by the root
with an independently reconstructed computational authority plus the
receiver-local geometric proof and source-scoped maximality theorem.
This is stronger than the historical finite recipe result. It is not a
formal theorem checked in Lean. Preserve the older receipt's pending
authority and explicit nonclaims as historical evidence; a new
adjudication should supersede them without retrospectively rewriting
them.

The integral `F3`-invariant theta-degree-one search can be closed as
mathematically impossible in this receiver. The elementary orbit-divisor
proof should be the primary closure certificate, while both full-dual
and prime-to-five index arguments remain useful alternate paths.
Outside-order and nonhomomorphic curves remain relevant for other
functionals, effective cones, numerical-to-Chow questions, and prescribed
correspondences. They cannot repair this particular invariant integral
degree-one target. Retain the CM15/CM19 rational weight-one maps, global
Hodge targets, Chow comparison, and all characteristic-zero/crystalline
marking commitments as separate unresolved parents.

The short proof also supplies a portable written sufficient condition:
if a principally polarized abelian variety has a polarization-preserving
automorphism `zeta` of odd prime order `ell`, satisfies
`Phi_ell(zeta)=0`, and arithmetic Galois acts transitively on the
`(ell−1)/2` inverse pairs of its nontrivial powers, the corresponding
orbit of `2Theta−(1+zeta)^*Theta` sums to theta. Every invariant integral
curve functional then has theta degree divisible by `(ell−1)/2`.
Actual realization of these hypotheses is required in each new receiver;
this observation provides no CM15 or CM19 comparison by itself.

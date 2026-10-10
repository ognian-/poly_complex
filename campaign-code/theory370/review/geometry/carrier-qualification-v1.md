# Append-only carrier qualification for the CM15 exceptional targets

This corrects the carrier description identified by root in the publication
serializer. It changes neither the target vector nor any cycle producer.
The frozen v1 review, proofs and receipts remain preserved.
`automatic_promotions=0`; authoritative corrections are owned by root.

The carrier of `tau15` is the **full genus-seven Jacobian**
`A15=Jac(C15)`, `C15:y²=x15−1`. “Primitive integral” describes the
coordinate vector: its integral coefficients have gcd1 after dividing
the trace by15. It does not say that the vector belongs to the
dimension-four primitive CM factor `X15`.

The original fourteen integral H1 coordinates and all1001 exterior
four-subsets are coordinates of this full Jacobian. In contrast the
primitive factor has rational H1 dimension8 and exterior-four dimension70.
The native integral marking does not identify the Jacobian's integral
lattice with a product lattice under an unspecified isogeny.

Rationally, the actual deck action gives the cyclotomic decomposition

    H1(A15,Q)=H1(J3,Q) ⊕ H1(J5,Q) ⊕ H1(X15,Q),
    dimensions 2,4,8; abelian dimensions 1,2,4.

Here `J3` and `J5` denote the lower factors of the actual minus-curve
Jacobian. Quotient maps are `(x,y)->(x^5,y)` and `(x,y)->(x^3,y)`;
the geometric primitive complement is the order15 part. One may use
the corresponding isogeny with all comparison maps retained. The
decomposition is not an asserted polarized integral product equality.
In the split eigenspace notation the factor is determined by the
character order `15/gcd(a,15)`:

| Factor | Eigenlabels |
|---|---|
| J3, order3 | 5,10 |
| J5, order5 | 3,6,9,12 |
| X15, order15 | 1,2,4,7,8,11,13,14 |

The original ordered wedge is

    e1_X15 ∧ e7_X15 ∧ e10_J3 ∧ e12_J5.

Every Galois-unit conjugate preserves these character orders.
Consequently the entire eight-support trace and `tau15` are in the
single rational multigrading

    H1(J3) ⊗ H1(J5) ⊗ H2(X15),
    degrees (J3,J5,X15)=(1,1,2).

Its original slot order is `(X15,X15,J3,J5)`. Moving to the displayed
factor order requires permutation `(2,3,0,1)` of zero-based slots,
with four inversions and therefore sign+1. Within the two primitive
slots the original conjugate order remains retained; sorting numerical
labels without its exterior permutation sign would change the class.
Pullback to the primitive-factor inclusion kills the lower-factor
degree-one slots. Thus this is not a nonzero exceptional H4 target
on `X15` alone. No integral primitivity after an arbitrary isogeny
pullback is inferred.

The separate four-support orbit with representative `(1,6,11,12)`
also belongs to the **full J15 setting**. Its original slots are
`(X15,J5,X15,J5)`, and all conjugates have multigrading `(0,2,2)`:

    H2(J5) ⊗ H2(X15), with no J3 degree.

Moving to `(J5,J5,X15,X15)` uses zero-based permutation `(1,3,0,2)`,
with three inversions and sign−1. Multiplier11 fixes its support and
swaps the primitive labels1 and11, giving the previously recorded
orientation-reversing stabilizer and zero unweighted trace. A weighted
trace is still a pending distinct descent question. This orbit is
not a target on the primitive factor alone; restriction to that factor
also kills its positive lower J5 degree.

The product-surface/Poincare comparison retains its separate guard.
For the actual canonical principal polarization
`lambda:A15→A15^vee`, define the **ordered** comparison map

    j_lambda=(lambda,lambda,lambda,lambda):
             A15→(A15^vee)^4.

Equivalently apply `lambda^4` to the ordered four-factor product and
then the diagonal pullback. On the ordered H1 tensor summand this is
the ordered cup product of the four `lambda*` images. The actual
polarization, normalized Poincare convention, dual-label variance
and physical Betti coefficients must be retained and evaluated when
claiming equality to `tau15`. This qualification does not assert that
an unspecified dual identification already gives those coefficients.
Pullback along the declared map preserves products of divisor
classes, so the product-of-curves producer separator remains valid
on the full `A15` after this comparison. Passing instead through an
isogeny decomposition requires its actual factor maps and degree/
normalization; it cannot silently replace the receiver by `X15`.

The JSON companion checks only the finite component/order and support
bookkeeping against the already frozen exact receipts. There was no
replay of the full coefficient computation, Hensel trees or source
corpus. No cycle, period, common level or algebraic producer changed.

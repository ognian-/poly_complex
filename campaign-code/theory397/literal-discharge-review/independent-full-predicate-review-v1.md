# Independent review of the literal CM11 completion predicate

**Recommendation: ACCEPT-EXACT-LITERAL-BINDINGS.** This recommendation applies
to binding indices 195 and 1209, both with facet
`369-frontier-CM11-good-prime-saturated-stabilizer`. It does not close either
parent. The review is independent of the historical primary constructors;
it is advisory, with automatic promotions zero.

The original question and completion predicate are identical:

> Construct actual good reduction/Frobenius/prime and rational cycle-weight certificates, separately from cubic/KS target correspondence.

The complete original source guard is in Theory369's
`geometry/coverage-addendum/additional-source-guard-v1.json`, not a later
cross-line association. Its source definitions require the reduced Lefschetz
torus and its **integral even character lattice**, a common faithful good
realization prime, and rational cycle classes with the exact reduced
Frobenius stabilizer. Neither a new CM15 donor nor a prescribed Kuga–Satake
correspondence is part of this narrow predicate.

## Independent arithmetic reconstruction

`reconstruct_cm11_v1.py` uses Python integers and `Fraction` arithmetic,
without Sage or any imported campaign constructor. It starts with the two
literal Frobenius elements from Theory379. Independently it verifies:

- The ten distinct cyclotomic conjugates multiply to the recorded Weil
  polynomial, and their Jacobi-sum multiset for the actual minus curve is
  identical. A direct count of points over each prime field checks the trace.
- Each element times its complex conjugate is the prime. All nine
  nonidentity conjugates have different 22nd powers. Since the roots of
  unity of `Q(zeta_11)` are `mu_22`, every positive Frobenius power has full
  field `Q(zeta_11)`.
- Reduction at all ten distinct primitive eleventh roots in `F_p` gives
  the exact prime-ideal valuation matrix. Integrality and `pi bar(pi)=p`
  make these valuations exactly zero or one; no numerical or p-adic
  truncation is used. Their rows agree with Theory380 up to prime ordering.
- The augmented matrix `[M|-1]` has rank six. Its five conjugate-pair
  relations have an identity coordinate minor, so they generate its full
  integral kernel, not a sublattice of finite index.
- The normalized valuation matrix `V=2 M_first5-1` has rank five. Its
  restriction to the exact even lattice, with columns
  `e_1-e_5,...,e_4-e_5,2e_5`, also has rank five. This basis has determinant
  two in `Z^5`; that index is retained explicitly.

The geometric identification of the Jacobi sums with the curve Frobenius,
the ordinary Honda–Tate endomorphism theorem and exterior cohomology of
abelian varieties remain named mathematical imports. The independent
finite computations do not themselves prove those theorems. The exact
number-field orbit and ordinary slopes justify the already accepted
geometric endomorphism algebra `E=Q(zeta_11)` at both primes.

## All original clauses are met

**Actual good reduction.** Take `A_p=Jac(C_p)`,
`C_p:y^2=x^11-1`, at `p=23,67`. Both primes avoid 2 and 11. The polynomial
is squarefree; its smooth projective hyperelliptic model has genus five
and a rational point at infinity. These are reductions of the same
characteristic-zero curve, rather than an abstract torus with matching rank.

**Frobenius and reduced groups.** With the Jacobian principal polarization,
Rosati acts on `E` as complex conjugation. The centralizer in symplectic
similitudes is

`L={x in Res_(E/Q) G_m : x bar(x) is scalar}`,

and `L'=ker(nu)` has character lattice `Z^5` over a splitting field.
After extension to `F_(p^2)`, the normalized Frobenius coordinates are
`phi_i=pi_i^2/p`. If any character `phi^m` were a root of unity, all of its
prime-ideal valuations would vanish. The independently reconstructed
matrix gives `Vm=0`, hence `m=0`. Therefore the cyclic subgroup generated
by this actual normalized Frobenius is Zariski dense in `L'`, with no
disconnected residual. In source notation `P_0=L'`, `P=L`, and
`Pbar'=Lbar'`.

**Saturated even kernel, including finite signs.** The scalar `-1` acts
on a character `m` as `(-1)^(sum m_i)`, so

`X*(Lbar')={m in Z^5 : sum m_i is even}`.

Restriction from this lattice to `X*(Pbar')` is the identity. Its kernel
`R_ev` is exactly zero and is saturated. This is stronger than computing
a rational dimension: the argument has shown that no nonzero integral
character takes even a root-of-unity value on the actual Frobenius.
A nonunit minor of the valuation **image** does not create a finite
kernel of a different torus map. In particular the ambient lattice's
index two does not leave a `mu_2` stabilizer quotient here.

**Rational cycle classes.** Theory380 G1's all-power argument is valid.
Over a splitting field, write a basis of `H^1(A_p^n)` as `v_(a,j)`,
where `1<=a<=10` and `1<=j<=n`. A Tate exterior monomial uses equal
numbers of slots from `a` and `11-a`, by the full integral relation
calculation. Pair its slots across these two embeddings: the monomial is
a product of quadratic Tate classes. The Tate divisor theorem says that
these quadratic spaces are spanned, over the coefficient field, by
classes of rational algebraic divisors. Products of rational divisors
therefore span all the invariant spaces on every power. The assertion is
about the scalar extension of the span of `CH_Q` classes; it does not
claim that every splitting-field weight vector is itself a rational cycle.

There is an explicit nonempty rational finite cycle certificate for the
source's common-stabilizer formulation. Let `Theta_p` be the image of
`Sym^4 C_p` under `(P_1,...,P_4) -> [sum P_i-4 infinity]` in its Jacobian.
This is the principal theta divisor defined over `F_p`. Its class is
nonzero, since its top self-intersection is `5!`, and its twisted class
in `H^2(A_p,Q_l(1))` is fixed by all of `Lbar'`. Thus its stabilizer
inside `Lbar'` is exactly `Lbar'=Pbar'`. For the character-generator
formulation the required generator set of `R_ev=0` is empty. Either
formulation satisfies the source criterion; no nonexistent nonzero
kernel character needs a new exceptional cycle.

**Common faithful realization prime.** This can be checked directly,
without guessing membership in a subset selected by Clozel's existence
theorem. The complement of a balanced exterior monomial in the full
`10n`-element basis is again balanced. Its top wedge pairing is nonzero.
The complementary-monomial matrix is a signed permutation matrix, so
the pairing between complementary Tate spaces is nondegenerate after
splitting and hence before splitting. Every cycle over the algebraic
closure descends to some finite extension. Its class is Tate, and no
extension creates extra weights here. If such a rational cycle is
numerically zero, it pairs to zero with every rational cycle of
complementary codimension. Those cycle classes span the complementary
Tate space, by the preceding divisor proof. Nondegeneracy forces its
cohomology class to vanish. The converse follows from compatibility of
the cycle map and intersection numbers.

Consequently numerical and l-adic homological equivalence agree on every
power for every `l != p`. Choose the explicit common prime `l_0=3` for
the two reductions. The same argument on all products, followed by
idempotent summands and Tate twists, gives faithful realization of the
generated numerical-motive category. This is the operative good-prime
hypothesis of the source. It does not assert that an arbitrary fixed
positive-density subset from Clozel's theorem contains 3. The source's
definition and its reference were checked against Milne, Theorem 2.2,
[primary manuscript](https://www.jmilne.org/math/articles/tcav2.pdf).

## Disposition, falsifiers and surviving obligations

Both literal bindings are mathematically complete after this explicit
source-interface reconstruction. The narrower certificate was available
from the Theory379–380 mathematics but was not registered as complete.
It would be incorrect to keep it open solely because the two parent
programs still require other targets. Equally, the Theory397 torsion
translate cycles alone would not have sufficed; they vanish rationally.

This review also checked the independent public-review proof
`cm11-literal-discharge-proof-v1.md`; its complementary Tate-space argument
and rational-span distinction are correct. Agreement is supplementary:
the verdict rests on the derivation and the independent arithmetic above.

Reopen the certificate if the curve, Frobenius polynomial, endomorphism
identification, polarization/Rosati convention, coefficient prime, or
definition of the source groups changes. A changed reduction requires
new exact relation and good-prime checks. A normalized valuation rank
below five would invalidate the zero-kernel conclusion and require actual
cycle weights for its new relations. A rational Tate space not spanned
by complementary algebraic cycles would invalidate the direct faithful
realization argument.

No integral cycle-lattice saturation, integral finite-level Tate lifting,
specified characteristic-zero period marking, characteristic-3 crystalline
comparison, CM15 same-surface H1 maps, cubic target, or Kuga–Satake
correspondence follows. In particular Theory380's explicit mod-2 classes
that cannot lift modulo 4 remain valid. Both broad parents stay open.

# The p-adic coefficient gate review

Status: gate closed. Date: 2026-09-07.

## 1. A unit normal-form theorem

Let

\[
 R=(\mathbb Z/27)[\zeta]/(\zeta^2+\zeta+1),
 \qquad L=3R.
\]

For every unit `x`, define:

1. `j=dlog(x) in F_3`;
2. `epsilon(x) in {+1,-1}` from its residue in `F_3^times`; and
3. `ell=log(epsilon(x) zeta^{-j}x) in L`.

Works 1850 and 1855 imply, and exhaustive reconstruction verifies, the
unique factorization

\[
 \boxed{x=\zeta^j\epsilon\exp(\ell).}                   \tag{1856.1}
\]

It is a group isomorphism

\[
 R^\times\cong C_3\times C_2\times(L,+),                \tag{1856.2}
\]

with cardinalities `486=3*2*81`.  Multiplication becomes addition of the
`dlog` and logarithmic coordinates together with multiplication of signs.

The scalar `mu_3` fold forgets exactly `j`.  Therefore

\[
 R^\times/\mu_3\cong C_2\times L                       \tag{1856.3}
\]

as a fully reconstructive unit chart.  This is the first place in the
campaign where several previously lossy adapters jointly recover every
representative.

## 2. Norm and trace in normal coordinates

Cyclotomic angle and sign have quadratic norm one.  Equation (1850.3)
becomes

\[
 \operatorname{Nm}(x)
 =\exp_{\mathbb Z/27}(\operatorname{Tr}(\ell)).          \tag{1856.4}
\]

Thus norm is the additive trace of the thick logarithmic coordinate followed
by base exponentiation.  It forgets the `C_3` transport, the sign, and the
kernel of trace on `L`; factorization specifies those losses exactly.

## 3. A stratified coefficient atlas

The entire 729-element ring is now covered by complementary charts:

- the 486-unit locus has the exact normal form (1856.1);
- its 162 `mu_3` quotient orbits have the exact coordinates
  `(epsilon,ell)`;
- the nonunit locus carries the six-step ramification flag and the 60
  nontrivial trace-monodromy fibres; and
- the finite `can-phi` fibre records twist-dependent constant torsion.

No one observer covers every stratum.  The atlas succeeds by changing typed
coordinates at the unit boundary, not by forcing a total formula.

## 4. Lineage gains

- **Fold and Work2:** `j` is both the forgotten orbit coordinate and its
  parented cyclic transport.
- **EML:** typed `log` and `exp` provide the thick coordinate and its inverse.
- **Factorization:** (1856.1) is a canonical three-factor decomposition.
- **ETP:** multiplication transports componentwise through the three typed
  factors, furnishing exact proof constructors.
- **Object-per-dimension:** angular, sign, thickness, valuation, tower, and
  cohomological degrees remain independent.
- **Poly:** all operations are finite polynomial/ring calculations before
  the guarded analytic and spectral ports.

## 5. Boundary

This theorem is specific to the finite cyclotomic ring at modulus 27.  It
does not classify units in the infinite cyclotomic tower, prove the Coleman
isomorphism, identify `A_inf`, or supply perfectoid/condensed descent.  Its
value is an exact local chart and a sharp list of what changes at completion.

> **Freeze evidence, not ontology.**

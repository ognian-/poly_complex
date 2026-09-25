# Theory267 solid packet — independent skeptical reconstruction

Reviewer: the Theory267 AC lane, independent of the solid construction.
This is an advisory review, not automatic promotion or a formal proof.
Baseline `adbdfe6c2d8649c8313ca526bf6851d23c9f1c9c`;
`automatic_promotions=0`. No solid-author files or corpus mirrors were changed.

Reviewed completely: `theory267-solid.md`, its source-review Markdown/JSON,
the native solid checker and tests. The necessary Theory266 compactness,
reduction and idempotence proofs were reread as inputs to this new theorem,
not as an unrelated historical replay. The entire 163-line mirrored
`general_solid.tex` was independently read, with digest
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.

Verdict: no blocking mathematical error found. The all-object theorem,
single-polynomial classification, E-local/complete separation, and
noncompact positive example have valid receiver-local derivations under
their explicitly pinned foundations. The following are the decisive checks.

## All-object argument and the derived tail

`K_a=B/t^a` is a finite cofiber of copies of the unit, so it is dualizable.
That, not mere compactness, permits `K_a tensor -` to pass through an
unbounded limit. In a strict two-term free model for `K_n`, once `n>=a`,
tensoring with the actual quotient algebra `K_a` makes the differential
literally zero. The degree-zero summand has identity bonds, while the
shifted summand has multiplication-by-t bonds. The unit map lands in the
degree-zero summand. On the latter tail's product the shift satisfies
`S^a=0`, hence `1-S` has the finite inverse `sum_{j<a}S^j`. The whole derived
tail vanishes, including any lim-one contribution. This proves the
unit-compatible reduction equivalence for arbitrary solid M; no hidden
amplitude or Mittag–Leffler assumption is required.

The inherited algebra E is compact by its uniformly two-term free/Roos
model. Its idempotence only invokes the source's uniformly right-bounded
product lemma for the degree-zero quotient tower. An idempotent algebra
defines an actual reflective localization; its local objects are closed
under arbitrary limits by their mapping-space characterization. Thus the
argument that all `Q_n M`, and therefore their limit, are E-local does not
silently extrapolate the bounded source tensor lemma.

The comparison theta exists by this reflection, and tensoring theta with
every `K_a` gives the already checked reduction equivalences. Taking its
cofiber therefore gives an E-local object killed by `Q_1`, equivalently an
object on which t is invertible. Stability gives the same statement for
the fiber. The obstruction need not be zero: `E[1/t]` is the supplied
counterexample. No circular identification of E-locality with derived
completion is used.

## Gamma and the object-level positive statements

The external derived Hom from B preserves all limits and finite exact
constructions. The source makes B compact, so it also preserves filtered
colimits. These facts justify both `Gamma Lambda = ordinary derived
completion Gamma` and the filtered localization computation
`Gamma(E tensor B[1/q])=Z[[t]][1/q]`. The quotient towers of ordinary
sections are genuinely surjective, so their displayed degree-zero limits
have no hidden derived tail.

The proof never requires Gamma to be conservative. Its negative uses are
valid because a non-equivalence after any functor disproves an equivalence
before that functor. The positive `q(0)=+/-1` case instead constructs
compatible geometric inverses on each quotient and hence on E itself,
then uses the localization universal property. Thus a positive ordinary
sections calculation is not incorrectly promoted to a solid equivalence.

## Polynomial coefficient classification

For nonzero constant term c, the equivalence of inverting q and c modulo
`t^n` is correct in both directions: `q=c+tr` and `c=q-tr` yield finite
geometric inverses. It is compatible with reduction bonds. The map of
sections is the canonical injection from `Z[[t]][1/q]` into
`Z[1/c][[t]]`, since the first ring is a localization of a domain and q
becomes a unit in the second.

For a prime p dividing c, put `a=v_p(c)`. Expanding `q^-e` shows that only
terms `k<=j` enter degree j; each has p-denominator exponent at most
`a(e+k)<=a(e+j)`. Multiplication by any integral formal numerator is a
finite convolution in each coefficient, so this bound applies beyond the
native checker's polynomial-numerator tests. It is only necessary, not an
exact membership criterion. For the hostile coefficients `p^(-j^2)`, the
choice `j=a+e+1` works uniformly because

```
(a+e+1)^2 - a(e+a+e+1) = e^2+2e+a+1 > 0.
```

The hostile series belongs to `Z[1/c][[t]]` since p divides c. This proves
failure for every `|c|>1`, not merely for powers checked by code. If c=0,
write `q=t^r u`; inverting q makes t invertible, so completion vanishes
while the localization of the nonzero formal-series domain remains
nonzero. These cover all nonzero integral polynomials. Negative constants
and constant polynomials introduce no missing case.

## Noncompact positive localization and infinite coefficients

For `q=1+t^2`, irreducibility in `Z[t]` persists in
`B=Z[t,(1+t)^-1]`: q does not divide any power of `1+t`. Thus q is a
nonunit prime of B. If `B[1/q]` were compact as a solid object, the pinned
compact-coefficient lemma applied to the uniformly degree-zero family B
would make tensoring commute with its solid product. Applying Gamma and
using its independently justified filtered-colimit property gives
`(product B)[1/q] -> product B[1/q]`. The array `(q^-i)_i` has no global
q-denominator: for any proposed power N, its coordinate i>N would force
`q^{N-i}` into B. This contradicts q being a nonunit. This is a correct
noncompactness proof and is compatible with the positive completion
comparison because compactness was only sufficient, never necessary.

The infinite primitive linear polynomials `1+(m+1)t` are pairwise
nonassociate primes even after localizing `1+t`. Finite sets of fractions
use only finitely many such factors, so the complete specified inverse
family is not contained in any finite-type B-subalgebra. The proof stays
in the original solid-B receiver: it does not apply finite-type-base source
theorems to a new solid-C category. Extension from C to perfect C-complexes
uses finite exact constructions/retracts. Objectwise natural equivalences
of supplied diagrams may be limited, but no claim interchanges E-tensor
with an outer inverse limit of noncompact coefficient complexes.

## Independent checks and retained boundaries

All ten solid tests passed. A separate scratch reconstruction, importing
none of the solid checker, expanded `q^e` first and solved its coefficient
convolution recurrence for numerator `5-2t+7t^3`. It verified **444 exact
rational coefficients** at precision 37 for
`q=(18,-7,0,1),(-25,3,2),(1,11,-3),(-1,0,4)` and `e=0,1,5` against the
integral divisibility bound. This is a finite independent arithmetic check,
not a substitute for the all-index derivation above.

No new mathematical restriction or correction is requested. Retain the
existing boundaries: source-conditional foundations; no Gamma conservativity;
no arbitrary compact-equals-dualizable assertion; no unrestricted tensor-limit
exchange; no outer-tower theorem for noncompact coefficients; no native
evaluator of the solid category; no formal verification; no hard perfectoid
benchmark discharge. The native checker rejects zero polynomial numerators
in its finite helper because it reuses the nonzero-polynomial parser; this
is an implementation-domain restriction, not a restriction of the proved
coefficient inequality (the zero numerator trivially satisfies it).

# Finite horizontal-divisor specialization checker

This is a separately callable, pure Python exact checker for bounded two-term
finite free complexes over `R = Z[xi_1,...,xi_s]`. It adapts the minor-divisibility
mechanism of paper 2610.05892 to a polynomial receiver. It does not identify this
receiver with an A_inf complex, geometric Nygaard cohomology, or a tower.
Root adjudication and any atlas admission remain separate.

From the repository root:

```sh
python3 campaign-code/theory378/integral-history/finite-specialization/checker_v1.py campaign-code/theory378/integral-history/finite-specialization/coupled-p3-s2.json
python3 campaign-code/theory378/integral-history/finite-specialization/test_v1.py
```

Input schema `FiniteHorizontalSpecializationInput-v1` has exactly `schema`,
`prime`, `variables`, `matrix`. The matrix has size 1 through 3; there are 1 through
4 variables. Every entry is a list of up to eight sparse terms, each with integer
`coefficient` and a `powers` list. Empty list means zero. Coefficients have absolute
value at most 10^9, exponents are nonnegative, and each term has total degree at
most 16. The declared prime must be an actual prime between 2 and 997. Booleans
are rejected as integers. Input files are at most 65536 bytes. Duplicate powers
are combined exactly. The determinant must be a single monomial with coefficient
+1 or -1. This stronger support guard is deliberate: the only units of R are
+1 and -1. A coefficient coprime to the declared p is still not a global unit.

The program specializes every xi_j to p, emits every exact polynomial minor,
its horizontal and vertical valuation, the Smith valuation profiles, and all
cumulative determinantal lower bounds. Zero minors have valuation `null` (infinity).
Accepted output exits zero; guarded rejections exit two. No atlas is read or
modified, no source is downloaded, and automatic_promotions is zero.

Three actual positive invocations and four hostile invocations are frozen by
`tests-receipt-v1.json`. Validation reconstructs integer determinantal divisors
using a separate recursive integer determinant algorithm and gcds. It does not
reuse the sparse polynomial determinant engine.

The two off-diagonal couplings give a genuinely new size-three example: at
p=3,s=2 the diagonal receiver and coupled receiver both have horizontal length
9 at each branch and vertical total 18, but vertical Smith profiles respectively
(4,6,8) and (3,4,11). The changed p=5,s=3 receiver gives (4,5,18).
See `proof-v1.md` for the derivation and authority limits.

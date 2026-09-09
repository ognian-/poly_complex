# A finite Eisenstein coefficient tower

Status: finite laboratory at Work 2373. Date: 2026-09-09.

Let `O=Z_2[pi]/(pi^2-2)` and inspect `O/pi^n` for `1 <= n <= 8`.  Exact pair
arithmetic gives `2^n` elements and two lifts across every adjacent quotient.
At level four, exhaustive ring checks verify associativity and distributivity,
and the digit model records

```text
1+1 = pi^2,    pi+pi = pi^3,    pi^2+pi^2 = 0 mod pi^4.
```

This is a concrete Eisenstein quotient tower and a useful ramified-carry
laboratory.  It is not promoted to a construction of a general ramified Witt
functor.

Evidence: [certificate](evidence/Finite-Eisenstein-coefficient-tower-v1.json).

# Theory 257 — independent Lucas name-binding audit

This is a parent-requested purposive binding audit, **not a random calibration
record and not an error-rate estimate**. No historical source was edited.

Inspected pins:

- `apoly/theory193_recursive_lucas.py`:
  `51d8e703683b894693c32b1ae2726490d00f3b157b6e4801d04210ecfa9c0650`
- `apoly/theory257_named_lucas.py`:
  `283b3388e2fb12d4f6eedc46451bf47b75056e27180cb8828a2846a617be1ec7`
- `theory192-lucas-n-plus-one-certificates.json`:
  `a75db9515b8053ae36b46a3d791fd38097361349d1da44157886f0177fadea33`

The packet for N=3 has P=-8, Q=-7, D=92 and factorization 2² of N+1.
The historical `recursive_verify(9, {9: packet_for_3})` returns **True**, even
with a fresh empty cache. `arithmetic_checks` uses the packet's N=3 while the
outer recursion never verifies that its requested node 9 equals the packet N.
The extra recurrence calls for the requested 9 are charged as cost, not used
as the acceptance gates. Therefore this is a genuine requested-root binding
defect, not a failure of the Lucas N+1 theorem. Separately,
`recursive_verify(9, {}, cache={9: True})` trusts the supplied cache.

The new `verify_named` wrapper establishes integer N/P/Q/D fields, equality of
each requested node with its packet N, typed positive exponents and descending
factor dependencies, full reachable closure, a copied normalized family and a
fresh private cache. The historical arithmetic product, discriminant, Jacobi,
terminal and proper-gcd gates then operate on the intended integer.

Fresh independent tests confirmed:

- All 167 original honest roots remain accepted, as does terminal 2.
- Requested 9 with the N=3 packet is rejected for identity mismatch.
- Missing child, Boolean root/N/prime, floating P/exponent, non-descending
  factor, wrong discriminant and wrong exponent all reject.
- Invalid node budget rejects; no outside cache can be supplied through this
  wrapper's interface.

No correctness defect was found in this bounded wrapper inspection. The node
budget is not a bit-operation bound: very large input integers/exponents can
still be costly, and factor/parameter acquisition and asymptotic complexity
remain outside the accepted certificate claim. Unreachable extra packets need
not be accepted or interpreted to validate the named root.

Inspection and tests were complete at **2026-09-24 17:47:41 UTC**. They ran
inside the shared 17:44:31–17:47:41 follow-up interval, alongside remaining
source-family routing; no exclusive stopwatch time was measured. This audit
does not increase the 64-record random calibration count.

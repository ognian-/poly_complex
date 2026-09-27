# Theory289 — certified finite cocycle-twisted square-zero receivers

The search lane now has a genuinely noncentral square-zero receiver family:
explicit finite Q-algebra, bimodule and normalized2-cocycle tables produce
B=A⊕_f M only after full exact guard checks. It does not automatically quotient
invalid relations or identify finite Q data with the concurrent native H ring.

The main new distinction is exact: algebra splitting is delta(h)=-f and has
either a rational section or a dual linear obstruction certificate; the
regular B-module sequence is nevertheless nonsplit whenever M≠0, including
when the algebra does split. Both constituents erase ideal actions which the
middle regular module detects at its unit. Unequal left/right actions survive.

`apoly/theory289_search.py::check_square_zero_extension` is pure, strict,
deterministic and bounded. It checks algebra/unit, every bimodule law,
normalization and cocycle closure, full extension associativity, square-zero
products, both regular-action variance laws and unit separation. Input
dimensions are each1..4, rational pairs are reduced with |numerator|≤128 and
1≤denominator≤32. It returns full finite tables, exact matrices, source-bound
digests, primal/dual section evidence, observer residual and native-input debt.

Evidence is in `theory289-search-proof.md`, the pre-probe design MD/JSON,
the full39-call experiment JSON and its explanation, and the fresh source
packet `theory289-search-source.md`. The21 tests in the two
`apoly/test_theory289_search*.py` files pass. The old central-dual service
was not changed; the common finite epsilon action agrees exactly.

The post-blind source lane read Markarian's regular-projective ingredient
and Šivic's commuting-matrix/cyclic-vector construction with precise pins.
An orthogonal exact hostile shows that cyclic noncommuting representations
cannot replace regular ones: E12,E21 with cyclic e1 has Xv=0 but XYv=v.
That extra guard, not the paper's whole Hilbert-scheme theorem, is retained.

All4 standing benchmark clients and their15 actual native obligations stay
open. No authoritative manifest, native-service registry, search default or
atlas/grammar file was mutated by this lane; main integration is required.
The strongest successor is a reviewed native quotient/representation which
supplies these tables and preserves the target cocycle or commutator.
`automatic_promotions = 0`.

Run the checker tests with:

    /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/test_theory289_search.py
    /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/test_theory289_search_source.py

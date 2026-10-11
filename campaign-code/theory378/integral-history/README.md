# Theory378 integral/history advisory package

Two paper mechanisms now have reusable exact finite implementations. They are
separately callable checkers/constructors, pending root adjudication; they are not
registered native Source ports.

```sh
python3 campaign-code/theory378/integral-history/finite_cochain_v1.py correct --input campaign-code/theory378/integral-history/native-correction-input-v1.json
python3 campaign-code/theory378/integral-history/finite_cochain_v1.py correct --input campaign-code/theory378/integral-history/native-correction-changed-input-v1.json
python3 campaign-code/theory378/integral-history/finite_cochain_v1.py exterior --input campaign-code/theory378/integral-history/exterior-input-v1.json
python3 campaign-code/theory378/integral-history/finite-specialization/checker_v1.py campaign-code/theory378/integral-history/finite-specialization/coupled-p3-s2.json
```

`FiniteCochainCorrectionInput-v1` requires exactly schema, delta_previous,
delta_next, f, integral_filling, g, h, g_norm_bound. Matrices have rows, cols,
entries, with entries `[row,column,integer]`, no duplicates, dimensions at most
2048, at most40000 entries. Cochains have the matching dense length. Rational
entries are integers or strings accepted by Python Fraction, with numerator and
denominator at most256 bits. Booleans are rejected. Inputs are at most4MB.
The checker supplies a corrected integral cochain only after checking the chain
identity, an actual integer coboundary witness, the cocycle, the bounded lift,
and integrality of the corrected result. Its bound is an instance bound; no
uniform lifting volume is inferred.

`FiniteExteriorKernelInput-v1` requires exactly schema, variables, target_rank,
generators. There are1..4 variables,1..4 target components, and1..4 generators.
Each generator contains target_rank lists of2^variables rational coefficients,
in increasing bitmask order. The presentation uses left multiplication over Q,
including all square relations and anticommutative signs. Output gives its full
Q-linear kernel basis. It is not a minimal Gröbner basis or an integral saturated
resolution. The generic tests include changed valid inputs, a wrong-sign
control, square controls, a boolean rejection, and the integral-valued-only
coboundary hostile. Guard rejection exits2.

Source versions and exact passage pins are in the prospective question freeze
and `source-reread-v1.json.gz`; the specialization subdirectory has its own pins.
The mathematical mechanism, independent receiver proof and authority limitations
are in `proofs-v1.md` and the specialization proof. Its two-term finite free
complex may be equipped with the canonical stupid decreasing filtration
F^p C^i=C^i for i>=p and zero otherwise; this supplies a literal finite filtered
perfect receiver but makes no Nygaard identification or Frobenius/tower claim.

`history_matrix_v1.py` is an exact research module with raw_encode/raw_decode,
endpoint checking and a separate faithful free-graph representation. Its run
records actual finite native paths and hostile controls; these APIs are not yet
an admitted public search service. `native_rank23_v1.py` records actual maps,
complete addressed matrices and Laurent attachment tests. The Work2 scripts use
the existing Sage wrapper and output complete exact primal/dual/primitive
witnesses. No numerical proposal alone certifies a result.

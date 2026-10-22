# Marked K3/Kummer comparison package

Read [manuscript-v3.md](manuscript-v3.md) for the standalone paper and
[FEEDBACK-RESPONSE.md](FEEDBACK-RESPONSE.md) for the revision crosswalk.
The paper centers the actual marked integral extension and the arithmetic
nonisomorphism. Hoshi–Miyake's resolvent and Cardona–Quer's family and quotient
moduli are explicitly credited. No novelty certification or submission is
part of this package.

The [reproduction guide](REPRODUCIBILITY.md) distinguishes exact arithmetic
from the written geometric arguments. All code and data required by these
checks are inside this directory; Python or SageMath itself is an external
software prerequisite. No repository checkout layout is needed.

Quick start with Python 3.10 or later, from this directory:

```sh
python3 prior_art_check_v1.py --input requests/positive.json
python3 prior_art_check_v1.py --input requests/changed.json
python3 validate_prior_art_v1.py
python3 polarization_theta_adapter_v1.py
```

The new service returns JSON and exit code 0 for accepted arithmetic
comparisons, or JSON and exit code 2 for guard rejection. It accepts changed
exact rational parameters, checks the specified points and smooth models,
matches the selected Cardona–Quer branch, and compares every coefficient of
the Hoshi–Miyake substitution with the actual K3 sextic. This is a separately
callable arithmetic checker, not a geometric construction or a promotion
mechanism. `automatic_promotions = 0` in every receipt.

The [source pins](source-pins-v1.json), [literature matrix](LITERATURE-MATRIX.md),
[claims](CLAIMS.md), [service contract](service-candidate-v1.json), and
[frozen validation](validation-output-v1.json) provide the review trail.

The code in `reproduce_v1.py` and `polarization_theta_adapter_v1.py` is copied
unchanged from the preceding package; [provenance-v1.json](provenance-v1.json)
records exact digests and authorship lineage. Re-execution here checks the
new portable packaging and supplies the previously omitted supplement. It
does not create new independent mathematical evidence.

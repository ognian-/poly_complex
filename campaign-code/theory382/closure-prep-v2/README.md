# Theory382 decimal effort and versioned input closure

Root uses `finish_campaign_v1.py` in this versioned directory with the same
`validate`, `prepare-closure` and `observe-clean` stages. The old helper remains
frozen. Current root inputs follow the reviewed seven-role version map in
`../publication-prep-v2/input_versions_v1.py`; predecessor381 refs stay v1.

The fraction consistency gate reads JSON decimal effort values exactly through
`Fraction(str(numerator)) / Fraction(str(denominator))`. Thus 11.0/35.5 is
22/71. All effort, native, continuity, review, size and clean-Git predicates
otherwise remain unchanged. The five-campaign goal stays active.

This directory supplies engineering only. No closure stage, commit, push or
goal completion occurs from preparing or reviewing these helpers.

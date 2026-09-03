# Work 982 — the reflection grammar survives an authority attack

Status: complete. Date: 2026-09-03.

The adversarial harness is
[apoly/grammar_authority_attacks.py](apoly/grammar_authority_attacks.py), with
frozen cases in
[evidence/grammar-authority-attacks-v1.json](evidence/grammar-authority-attacks-v1.json).

## Result

Every production is tested with a complete positive packet, every required
field removed in turn, and attempted promotion to every higher authority
level. Additional attacks target an integral pseudoinverse, a product chart
without overlap data, Reynolds averaging when the characteristic divides the
group order, and a false relation inferred from a shared word.

The useful distinction survives: a singular Gram packet with an explicit
quotient residual remains visible, as does bad-characteristic group action
with an explicit Tate residual. The corresponding unguarded shortcuts are
rejected. Thus the grammar can point directly at the next mathematics without
assuming its answer.

No attack produces a false promotion. Search remains a visibility aid; the
following Works must earn every theorem independently.

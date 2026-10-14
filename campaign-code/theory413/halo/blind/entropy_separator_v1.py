"""Exact finite checks for a written TV/entropy guard separator."""
from fractions import Fraction
import json

rows = []
for n in [2, 3, 4, 8, 16]:
    support = 2 ** (n*n)
    head = 1-Fraction(1,n)
    atom = Fraction(1,n*support)
    tail = support*atom
    total_variation = (abs(head-1)+tail)/2
    tail_entropy_lower_bound_bits = tail*(n*n)
    assert head+tail == 1
    assert total_variation == Fraction(1,n)
    assert tail_entropy_lower_bound_bits == n
    rows.append(dict(n=n, tail_support_size=str(support), head=str(head),
        tail_atom=str(atom), total_mass=str(head+tail),
        total_variation=str(total_variation),
        entropy_lower_bound_bits=str(tail_entropy_lower_bound_bits)))
print(json.dumps(dict(schema="Theory413BlindEntropySeparatorChecks-v1",
    authority="Exact rational finite examples; the universal entropy inequality is a separate written proof.",
    rows=rows, automatic_promotions=0, native_checker_calls=0,
    original_Gamma_entropy_claim=False), indent=2, sort_keys=True))

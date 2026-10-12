"""New endpoint-local quasi-basis test on the actual Conduche prefix carrier."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
source = R / 'campaign-code/theory392/integral-history/phase-prefix-relative-gauge-v1.json'
raw = source.read_bytes()
x = json.loads(raw)
rows = []
for block in x['endpoint_blocks']:
    grades = {i: b['grade'] for b in block['grade_blocks'] for i in b['prefix_indices']}
    ids = sorted(grades)
    representatives = [b['prefix_indices'][0] for b in block['grade_blocks']]
    basis = [(i, j) for i in ids for j in representatives]
    checked = 0
    for a in ids:
        for b in ids:
            # u=E_ij, v=E_ji. Multiplication of matrix units leaves precisely
            # the indicated terms in sum u E(v x) and sum E(x u) v.
            left = sum(i == a and grades[j] == grades[b] for i, j in basis)
            right = sum(i == b and grades[a] == grades[j] for i, j in basis)
            if (left, right) != (1, 1):
                raise ValueError((block['endpoint'], a, b, left, right))
            checked += 1
    index = Counter(i for i, j in basis)
    if set(index.values()) != {5}:
        raise ValueError('Different endpoint index')
    rows.append(dict(endpoint=block['endpoint'], matrix_size=len(ids),
                     grade_count=len(representatives), quasi_basis_pairs=len(basis),
                     matrix_units_checked_both_sides=checked, index='5 I'))
out = dict(schema='Theory392ActualPhaseGaugeQuasiBasis-v1',
           input=dict(path=str(source.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest()),
           rows=rows, endpoints=len(rows), prefix_dimension=sum(r['matrix_size'] for r in rows),
           quasi_basis_pairs=sum(r['quasi_basis_pairs'] for r in rows),
           matrix_units_checked_both_sides=sum(r['matrix_units_checked_both_sides'] for r in rows),
           state='The inherited positive PF state is retained exactly; this calculation does not replace it by a trace.',
           index='Central Watatani index 5 times the unit of the finite endpoint direct-sum algebra.',
           non_claims=['No subfactor Jones-index interpretation.', 'No Cuntz relation or infinite prefix algebra identification.',
                       'No metric, cup or native recorder adapter.'],
           authority='Exact finite check plus the explicit matrix-unit quasi-basis proof.', automatic_promotions=0)
(D / 'experiments/phase-gauge-index-v1.json').write_text(json.dumps(out, indent=2, sort_keys=True)+'\n')
print(json.dumps({k: out[k] for k in ['endpoints', 'prefix_dimension', 'quasi_basis_pairs', 'matrix_units_checked_both_sides', 'index']}))

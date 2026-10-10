"""Independent full-conjugate check of the new bounded CM19 support census."""
from pathlib import Path
from hashlib import sha256
import itertools, json

R = Path(__file__).resolve().parents[3]
P = R / 'campaign-code/theory374/geometry/primitive-CM19-polarization-Hodge-supports-v1.json'
raw = P.read_bytes()
d = json.loads(raw)
signs = d['odd_type_signs']
assert len(signs) == 18 and all(signs[i + 9] == -signs[i] for i in range(9))
counts, exceptionals = {}, []
for degree in (2, 4, 6):
    balanced = [s for s in itertools.combinations(range(18), degree)
                if all(sum(signs[(k + i) % 18] for k in s) == 0 for i in range(18))]
    ordinary = [s for s in balanced if all((k + 9) % 18 in s for k in s)]
    counts[str(degree)] = dict(balanced=len(balanced), ordinary=len(ordinary),
                              exceptional=len(balanced) - len(ordinary))
    expected = d['H4_H6_supports'][str(degree)]
    assert len(balanced) == expected['all_count']
    assert len(ordinary) == expected['ordinary_count']
    if degree == 6:
        exceptionals = [s for s in balanced if s not in ordinary]
orbit = sorted({tuple(sorted((k + j) % 18 for k in exceptionals[0])) for j in range(18)})
assert set(orbit) == set(exceptionals) and len(orbit) == 6
stabilizer = [j for j in range(18)
              if tuple(sorted((k + j) % 18 for k in exceptionals[0])) == exceptionals[0]]
assert stabilizer == [0, 6, 12]
assert all(all((k + 6) % 18 in s for k in s) for s in exceptionals)
out = dict(schema='Theory374RootIndependentCM19SupportCensus-v1', status='PASS',
           source=dict(path=str(P.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest()),
           method='All18 conjugate weights directly; no selected-row reduction and no Sage dependency.',
           exact_counts=counts, exceptional_index_supports=[list(s) for s in exceptionals],
           exceptional_Galois_orbit_sizes=[6], representative_stabilizer=stabilizer,
           new_prospective_question='Construct the rational exceptional descent basis and test the unique degree6 CM subfield/weight3 alternating-norm tensor route. The supports are unions of two cosets of the order3 subgroup; no algebraic cycle or prescribed target correspondence is inferred.',
           authority='Exact finite support check and prospective receiver question; classical Hodge-group and realization imports remain separate.',
           native_ports=0, automatic_promotions=0)
O = R / 'campaign-code/theory374/root/cm19-independent-support-receipt-v1.json'
b = (json.dumps(out, sort_keys=True, indent=2) + '\n').encode()
if O.exists():
    assert O.read_bytes() == b
else:
    O.write_bytes(b)
print(json.dumps(dict(status='PASS', counts=counts, orbit_sizes=[6], stabilizer=stabilizer)))

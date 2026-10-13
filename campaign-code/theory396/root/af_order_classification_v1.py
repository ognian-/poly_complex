"""Exact changed-order comparison on the admitted labelled PF six-copy factors.

This research probe uses the actual395 path decomposition as an input. It does
not reconstruct it from dimensions or claim an original geometric realization.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
ACTUAL = 'campaign-code/theory395/continuity-review/intermediate-af-repair-v1.json'
ACTUAL_SHA = '7f79423e1e46405302ffd228a5d456087583801a11ca5ca95d4d75f474c93063'


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def endpoint_labels(d, order):
    assert d in (1, 2, 3, 6)
    assert sorted(order) == list(range(6))
    return tuple(i // (6 // d) for i in order)


def sparse_add(dest, source, scalar=Q(1)):
    for unit, value in source.items():
        dest[unit] = dest.get(unit, Q(0)) + scalar * value
        if not dest[unit]:
            del dest[unit]
    return dest


def ea(x, labels):
    return {(i, j): v for (i, j), v in x.items() if labels[i] == labels[j]}


def er(x):
    y = {}
    for (i, j), value in x.items():
        a, k = divmod(i, 3)
        b, ell = divmod(j, 3)
        if k == ell:
            sparse_add(y, {(3*a+r, 3*b+r): value / 3 for r in range(3)})
    return y


def defect(labels, i, j):
    unit = {(i, j): Q(1)}
    return sparse_add(ea(er(unit), labels), er(ea(unit, labels)), Q(-1))


def proposed_criterion(labels):
    return len({labels[k] == labels[k+3] for k in range(3)}) == 1


def partition(labels):
    return tuple(sorted(tuple(i for i, c in enumerate(labels) if c == label)
                        for label in set(labels)))


def main():
    actual_pin = pin(ACTUAL)
    assert actual_pin['sha256'] == ACTUAL_SHA
    actual = json.loads((ROOT / ACTUAL).read_bytes())
    components = actual['all_nine_actual_components']
    types = Counter(len(row['vertex_indices']) for row in components)
    assert types == {1: 1, 2: 2, 3: 2, 6: 4}
    assert sum(row['intermediate_matrix_size']**2 for row in components) == 419004
    for row in components:
        d = len(row['vertex_indices'])
        assert row['endpoint_multiplicities'] == [6//d]*d
        assert len(row['actual_path_copy_indices']) == 6
        assert row['intermediate_to_next_copies'] == 6

    rows = []
    exact_unit_comparisons = 0
    for d in (1, 2, 3, 6):
        counts = Counter()
        parts = set()
        commuting_parts = set()
        ranks = Counter()
        order_bits = []
        for order in permutations(range(6)):
            labels = endpoint_labels(d, order)
            differences = [defect(labels, i, j) for i in range(6) for j in range(6)]
            exact_unit_comparisons += 36
            commutes = not any(differences)
            assert commutes == proposed_criterion(labels)
            key = partition(labels)
            parts.add(key)
            counts['commuting' if commutes else 'noncommuting'] += 1
            order_bits.append(int(commutes))
            if commutes:
                commuting_parts.add(key)
                same = labels[0] == labels[3]
                intersection = 4 if same else 2
                ea_rank = 36//d
                joint = (intersection-1, ea_rank-intersection,
                         4-intersection, 36-ea_rank-4+intersection)
                assert sum(joint) == 35 and min(joint) >= 0
                ranks[joint] += 1
        assert counts['commuting'] == {1:720, 2:288, 3:432, 6:720}[d]
        assert len(parts) == {1:1, 2:10, 3:15, 6:1}[d]
        assert len(commuting_parts) == {1:1, 2:4, 3:9, 6:1}[d]
        rows.append(dict(endpoint_count=d, block_size=6//d,
                         labelled_order_counts=dict(counts),
                         endpoint_partitions=len(parts),
                         commuting_endpoint_partitions=len(commuting_parts),
                         joint_detail_dimensions=[dict(dimensions=list(k), labelled_orders=v)
                                                  for k, v in sorted(ranks.items())],
                         lexicographic_permutation_commutation_bits=''.join(map(str, order_bits))))

    hostile_order = (0, 3, 2, 1, 4, 5)
    hostile = defect(endpoint_labels(3, hostile_order), 0, 3)
    assert hostile == {(1, 4): Q(-1, 3), (2, 5): Q(-1, 3)}
    new_order = (0, 2, 4, 1, 3, 5)
    new_labels = endpoint_labels(3, new_order)
    assert partition(new_labels) == ((0, 3), (1, 4), (2, 5))
    assert all(not defect(new_labels, i, j) for i in range(6) for j in range(6))
    commuting_tuples = 720**5 * 288**2 * 432**2
    all_tuples = 720**9
    assert Q(commuting_tuples, all_tuples) == Q(36, 625)
    output = dict(schema='Theory396ActualAFOrderClassification-v1',
                  status='EXACT-RESEARCH-PROBE-PASS', automatic_promotions=0,
                  question=pin('campaign-code/theory396/root/af-order-question-v1.json'),
                  implementation=pin(str(Path(__file__).relative_to(ROOT))),
                  actual_path_input=actual_pin,
                  actual_component_type_counts={str(k):v for k,v in sorted(types.items())},
                  input_reconstruction_replayed=False,
                  exact_matrix_unit_comparisons=exact_unit_comparisons,
                  rows=rows,
                  criterion='The three endpoint-equality indicators for(0,3),(1,4),(2,5) are identical.',
                  independent_nine_component_order_tuples=dict(total=all_tuples,
                      commuting=commuting_tuples, fraction='36/625',
                      scope='One chosen six-copy refinement in each of the actual nine components.'),
                  new_commuting_d3_order=list(new_order),
                  new_d3_joint_detail_dimensions=[3,8,0,24],
                  hostile_order=list(hostile_order),
                  hostile_E03_commutator={str(k):str(v) for k,v in hostile.items()},
                  current_guards=['Actual395 labelled factorization and equal PF copy weights are required inputs.',
                      'Nontracial density remains in the B_n factor; the six-copy tail is uniform.',
                      'All-stage strong commutation requires this criterion at every chosen refinement.',
                      'Counts classify permutations of the declared six copies, not arbitrary unitary changes.',
                      'No original geometric/physical or graph-Cstar realization, native admission or parent closure.'])
    target = OUT / 'af-order-classification-v1.json'
    raw = (json.dumps(output, sort_keys=True, indent=2)+'\n').encode()
    if target.exists():
        assert target.read_bytes() == raw
    else:
        target.write_bytes(raw)
    print(json.dumps(dict(status=output['status'], comparisons=exact_unit_comparisons,
                         counts=[r['labelled_order_counts'] for r in rows],
                         new_joint_class=output['new_d3_joint_detail_dimensions'],
                         automatic_promotions=0)))


if __name__ == '__main__':
    main()

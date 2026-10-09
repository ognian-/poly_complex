"""Meaningful exact receiver and boundary controls for root constructions."""
import copy
import json
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import theory361_clock_cells as clock
import theory361_crossed_carrier as crossed

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'campaign-code/theory361'


def pin(name):
    raw = (ROOT / name).read_bytes()
    return dict(path=name, sha256=sha256(raw).hexdigest(), bytes=len(raw))


def rejects(module, changes):
    packet = copy.deepcopy(module.fixture())
    packet.update(changes)
    try:
        module.construct(packet)
    except (ValueError, TypeError):
        return True
    raise AssertionError('hostile was accepted: '+str(changes))


receipt = json.loads((OUT / 'root-clock-cell-receipt.json').read_text())
lo, hi = map(Q, receipt['probability_interval'])
assert Q(1, 10) < lo < hi < Q(97, 100)
assert receipt['law_atoms_supplied'] is False
assert receipt['infinite_first_moment_retained'] is True
assert all(0 <= Q(x['laplace_probability_moment_interval'][0]) <= Q(x['laplace_probability_moment_interval'][1]) <= 1
           for x in receipt['moments'])
clock_controls = [dict(time=0), dict(time=True), dict(clock='stable surrogate'),
                  dict(transformed_cell=['0', '1']), dict(transformed_cell=['3/4', '1/4']),
                  dict(laplace_rate='0'), dict(high_moment=True), dict(high_moment=101),
                  dict(atomic_law_substitution=True), dict(automatic_promotions=False),
                  dict(near_zero='0'), dict(quadrature_cells=8)]
assert all(rejects(clock, change) for change in clock_controls)
crossed_controls = [dict(branches=[0]), dict(branches=[False, 1, 2]),
                    dict(state='flat normalized measure'), dict(selector='smooth global section'),
                    dict(geometric_domain='all constant matrices'), dict(automatic_promotions=False),
                    dict(epsilon='1'), dict(clock='scalar refresh'), dict(source_card_cast=True)]
assert all(rejects(crossed, change) for change in crossed_controls)

# Derive the constant-matrix seam subspace independently by graph
# components, rather than restating the constructor's dimension assertion.
vertices = crossed.GROUP
parent = {g: g for g in vertices}


def find(g):
    while parent[g] != g:
        parent[g] = parent[parent[g]]
        g = parent[g]
    return g


for g in vertices:
    for j in range(3):
        h = crossed.add(g, tuple(int(j == k) for k in range(4)))
        parent[find(g)] = find(h)
component_count = len({find(g) for g in vertices})
assert component_count == 3
assert component_count*81 == 243

# The fixed-algebra hostile is an actual non-scalar regular unitary. It
# commutes with every other regular group permutation and has tracezero.
shift = (1, 0, 0, 0)
permutation = [vertices.index(crossed.add(g, shift)) for g in vertices]
assert sum(i == j for i, j in enumerate(permutation)) == 0
assert any(i != j for i, j in enumerate(permutation))
for s in vertices:
    assert all(crossed.add(crossed.add(g, s), shift) == crossed.add(crossed.add(g, shift), s)
               for g in vertices)

result = dict(schema='Theory361RootExactControls-v1', automatic_promotions=0,
              informative_actual_law_cell=[str(lo), str(hi)],
              clock_rejections=len(clock_controls), crossed_rejections=len(crossed_controls),
              independently_reconstructed_cube_components=component_count,
              independent_constant_matrix_domain_dimension=component_count*81,
              nonscalar_tracezero_fixed_unitary=True,
              mathematically_deeper_claims_formally_verified=False,
              necessary_new_construction_inputs=[pin('theory359-metric-moment.md'),
                pin('apoly/theory358_thorin.py'), pin('apoly/theory360_complex_support.py')],
              written_proofs=[pin('campaign-code/theory361/root-crossed-carrier-proof.md'),
                             pin('campaign-code/theory361/root-clock-cells-proof.md')])
(OUT / 'root-exact-controls.json').write_text(json.dumps(result, indent=2)+'\n')
print('Root exact controls pass:', len(clock_controls)+len(crossed_controls))

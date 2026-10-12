"""Blind finite guard audit; independent Fraction arithmetic, no atlas promotion."""
from fractions import Fraction as F
from pathlib import Path
import json

OUT = Path(__file__).resolve().parent


def mat(rows):
    return [[F(x) for x in row] for row in rows]


def mul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def neg(a):
    return [[-x for x in row] for row in a]


def enc(a):
    return [[str(x) for x in row] for row in a]


proposal = json.loads((OUT / 'proposal-freeze-v1.json').read_text())
receiver = proposal['exact_planned_receiver']
D, d, p, i, h, G = [mat(receiver[k]) for k in ['D', 'd', 'p', 'i', 'h', 'G']]
identity = mat([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
zero3 = mat([[0, 0, 0]] * 3)
checks = {
    'D_squared_zero': mul(D, D) == zero3,
    'd_squared_zero': mul(d, d) == [[0]],
    'p_i_identity': mul(p, i) == [[1]],
    'p_D_d_p': mul(p, D) == mul(d, p),
    'D_i_i_d': mul(D, i) == mul(i, d),
    'homotopy': add(mul(D, h), mul(h, D)) == add(identity, neg(mul(i, p))),
    'p_h_zero': mul(p, h) == [[0, 0, 0]],
}
minors = [G[0][0], G[0][0] * G[1][1] - G[0][1] ** 2,
          (G[0][0] * G[1][1] - G[0][1] ** 2) * G[2][2]]
checks['symmetric_positive_definite'] = G == list(map(list, zip(*G))) and all(x > 0 for x in minors)
# Every graded section is T(y)=(1-y,y,0)^t. Its norm is 1+2y+2y^2.
# Completing the square gives 1/2+2(y+1/2)^2, uniquely minimized at y=-1/2.
T = mat([['3/2'], ['-1/2'], ['0']])
checks['optimal_chain_section'] = mul(p, T) == [[1]] and mul(D, T) == mul(T, d)
norm = mul(mul(list(map(list, zip(*T))), G), T)[0][0]
checks['norm_half'] = norm == F(1, 2)
checks['mass_one'] = T[0][0] + T[1][0] == 1
checks['negative_state_weight_witness'] = T[1][0] == F(-1, 2)
assert all(checks.values()), checks
input_doc = {'schema': 'ChainSectionOptimizationInput-v1',
             'degrees': receiver['degrees'], 'small_degrees': receiver['small_degrees'],
             **{out: receiver[src] for out, src in {
                 'boundary': 'D', 'small_boundary': 'd', 'projection': 'p',
                 'inclusion': 'i', 'homotopy': 'h', 'metric': 'G'}.items()}}
(OUT / 'positivity-input-v1.json').write_text(json.dumps(input_doc, indent=2) + '\n')
output = {'schema': 'BlindFinitePositivityProbe-v1', 'checks': checks,
          'principal_minors': list(map(str, minors)), 'unique_optimum': enc(T),
          'quadratic_identity': 'T(y)^t G T(y) = 1/2 + 2*(y+1/2)^2',
          'unconstrained_minimum': str(norm), 'quotient_metric': '1/2',
          'weighted_trace_optimum': '1', 'positive_cone_y_interval': ['0', '1'],
          'positive_cone_minimizer_y': '0', 'positive_cone_norm': '1',
          'positive_cone_weighted_trace_optimum': '2',
          'positive_feasible_section': enc(i),
          'conclusion': 'This exact optimizer is mass preserving but is not positive on the declared two-atom C0 state cone.',
          'authority': 'independent exact finite calculation; advisory pending root review',
          'automatic_promotions': 0, 'original_benchmark_map_constructed': False}
(OUT / 'positivity-independent-output-v1.json').write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps(output, sort_keys=True))

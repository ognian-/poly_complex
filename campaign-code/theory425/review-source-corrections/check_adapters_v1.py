"""Fresh source-adapter review, with writes confined to this directory."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import ast
import gzip
import importlib.util
import json
import sys
from sympy import Matrix
from sympy.matrices.exceptions import NonInvertibleMatrixError

sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
R = ROOT / 'campaign-code/theory425/root'


def pin(p):
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),
                bytes=len(b), sha256=sha256(b).hexdigest())


def encode(xs):
    return [[x.numerator, x.denominator] for x in xs]


def dual(M, xs):
    out = [Q(0)] * M['shape'][1]
    for i, j, n in M['entries']:
        out[j] += n * xs[i]
    return out


inputs = [R / n for n in ['integral_cochain_correction_v1.py',
          'integral-cochain-correction-output-v1.json', 'gram_quotient_adapter_v1.py',
          'gram-quotient-adapter-output-v1.json', 'ns-old-loop-coordinates-output-v1.json',
          'ns-old-loop-saturation-output-v1.json']]
before = [pin(p) for p in inputs]
source1 = ROOT.parent / 'poly-assist/sources/arxiv/2610.02987/source/chainext.tex'
source2 = ROOT.parent / 'poly-assist/sources/arxiv/2610.01731/source/HodgeStd-padic.tex'
assert sha256(source1.read_bytes()).hexdigest() == '19320b5a9e407e208de3645e6a211013f408842d79842106e50854df749850d4'
assert sha256(source2.read_bytes()).hexdigest() == 'd702e389ce394a0dad7433f2e88480957a4f9e917203e5ab9bbb9fceb96ddb8d'

spec = importlib.util.spec_from_file_location('root_correction_review', inputs[0])
correction = importlib.util.module_from_spec(spec)
spec.loader.exec_module(correction)  # run_tests is guarded, so no root writes.
mp = ROOT / 'campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz'
m = json.loads(gzip.decompress(mp.read_bytes()))
d3, d4 = m['d3'], m['d4']
u, v = [Q(0)] * 2310, [Q(0)] * 2310
active_rows = sorted({i for i, j, n in d3['entries']})
for i, q in zip(active_rows[11:16], [Q(1, 2), Q(-3, 2), Q(7, 11), Q(-5, 13), Q(9, 17)]):
    v[i] = q
for i, q in zip(active_rows[37:39], [Q(4, 19), Q(-7, 23)]):
    u[i] = q
g, dv = dual(d3, u), dual(d3, v)
assert any(g) and not any(dual(d4, g))
z = [Q(0)] * 1206
z[d4['entries'][0][0]] = 3
f = [a + b - c for a, b, c in zip(z, g, dv)]
request = dict(schema='Theory425IntegralCochainCorrectionRequest-v1',
               receiver='original-signed22-dual-d3-d4', f=encode(f), g=encode(g),
               primitive=encode(v))
response = correction.evaluate(request)
h = [q - (q + Q(1, 2)).__floor__() for q in v]
expected = [a - b + c for a, b, c in zip(f, g, dual(d3, h))]
assert all(x.denominator == 1 for x in expected)
assert response['integral_filler'] == [int(x) for x in expected]
target = dual(d4, f)
assert any(target) and all(x.denominator == 1 for x in target)
assert response['coboundary'] == encode(target) == encode(dual(d4, expected))
sums = [0] * d3['shape'][1]
for i, j, n in d3['entries']:
    sums[j] += abs(n)
norm = max(sums)
error = max(abs(x - y) for x, y in zip(expected, f))
bound = max(map(abs, g)) + Q(norm, 2)
assert norm == 72 and response['boundary_l1_operator_norm'] == norm
assert response['correction_norm'] == encode([error])[0]
assert response['certified_bound'] == encode([bound])[0] and error <= bound
bad = json.loads(json.dumps(request))
i = active_rows[0]
bad['primitive'][i] = encode([Q(*bad['primitive'][i]) + Q(1, 101)])[0]
try:
    correction.evaluate(bad)
except ValueError as e:
    primitive_rejection = str(e)
else:
    raise AssertionError('A bad coefficient primitive was admitted')
assert 'primitive does not match' in primitive_rejection

# Evaluate only the producer's setup and function definition. Its trailing
# tests/output writer are intentionally not executed because root owns them.
tree = ast.parse(inputs[2].read_text(), filename=str(inputs[2]))
prefix = []
for node in tree.body:
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'checks' for t in node.targets):
        break
    prefix.append(node)
ns = {'__file__': str(inputs[2]), '__name__': 'review_gram_setup'}
exec(compile(ast.Module(body=prefix, type_ignores=[]), str(inputs[2]), 'exec'), ns)
c = json.loads(inputs[4].read_text())
s = json.loads(inputs[5].read_text())
U, J, G = Matrix(s['saturated_basis']), Matrix(s['saturated_pairing']), Matrix(c['gram'])
T = Matrix(json.loads(inputs[3].read_text())['basis_change_to_retained_u_v_radical'])
N = T * U
assert abs(T.det()) == 1 and J.rank() == 2
Qgram = Matrix([[0, -1], [1, 0]])
expected_pairing = Matrix.zeros(6)
expected_pairing[:2, :2] = Qgram
assert T * J * T.T == expected_pairing
chosen = Matrix([[4, -7, 2, -3, 5, 11]])
w = chosen * T
got = ns['evaluate']([int(x) for x in w])
pair = w * J * T[:2, :].T
quotient = pair * Qgram.inv()
assert quotient == chosen[:, :2]
assert got['quotient_coordinates'] == [4, -7]
assert got['retained_radical_coordinates'] == [2, -3, 5, 11]
assert got['integral98'] == [int(x) for x in w * U]
assert Matrix([got['integral98']]) == quotient * N[:2, :] + chosen[:, 2:] * N[2:, :]
try:
    G.inv()
except NonInvertibleMatrixError:
    full_six_rejected = True
else:
    raise AssertionError('Degenerate full-six Gram inverted')
assert G.rank() == 2
assert before == [pin(p) for p in inputs]
out = dict(schema='Theory425IndependentSourceCorrectionAdaptersReview-v1',
           status='PASS-SCOPE-QUALIFIED', automatic_promotions=0,
           unchanged_producer_files=before,
           source_pins=[pin(source1), pin(source2)],
           source_lines=[[956, 1029], [1721, 1749]],
           correction=dict(changed_request=request, changed_response=response,
                           independent_operator_norm=norm,
                           independent_error=str(error), independent_bound=str(bound),
                           nonzero_supplied_cocycle=True, nonzero_integral_coboundary=True,
                           bad_primitive_rejection=primitive_rejection,
                           proof='Center the supplied primitive modZ; integrality checks delta[h]=[g]-[f]. The supplied cocycle and d4^T d3^T=0 preserve delta f. Column l1 norm72 is the dual infinity operator norm; bound is norm(g)+36, not global lifting volume.'),
           gram=dict(changed_saturation_coordinates=[int(x) for x in w],
                     changed_response=got, quotient_pairings=[int(x) for x in pair],
                     independent_gram_inverse_coordinates=[int(x) for x in quotient],
                     unimodular_basis_determinant=int(T.det()),
                     full_six_rank=2, full_six_inverse_rejected=full_six_rejected,
                     retained_radical_rank=4,
                     proof='Gram inversion recovers only the nondegenerate two-dimensional quotient; the unimodular basis retains four independent radical coordinates, reconstructing the exact98-vector.'),
           qualifications=[
               'The signed22 service consumes a lifting cocycle and primitive certificate; it does not decide existence of an integral preimage from an integral-valued target alone.',
               'The source bound involving an optimal global lifting volume is not computed or asserted by this adapter.',
               'The Gram source has a rational algebraic-cycle spanning basis and perfect symmetric pairing; C49 supplies an alternating integral quotient instead. Only the elementary inversion ingredient transfers.',
               'No algebraic-cycle production, Hodge theorem, native composition or public service registration follows from these probes.'
           ])
(OUT / 'independent-adapter-checks-v1.json').write_text(json.dumps(out, sort_keys=True, indent=2) + '\n')
print(json.dumps(dict(status=out['status'], correction_error=str(error), correction_bound=str(bound),
                      gram_quotient=got['quotient_coordinates'], radical=got['retained_radical_coordinates'],
                      producer_files_unchanged=True)))

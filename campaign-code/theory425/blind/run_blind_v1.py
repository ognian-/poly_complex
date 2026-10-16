"""Fresh finite blind controls and published written-backend queries only.

All outputs are advisory. No source reads, atlas mutation or promotion.
"""
from datetime import datetime, timezone
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def now():
    return datetime.now(timezone.utc).isoformat()


def pin(path):
    path = Path(path)
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def write(name, value):
    path = OUT / name
    if path.exists():
        raise ValueError('Append-only output already exists: ' + name)
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n')
    return path


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def sub(a, b):
    return [[x-y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def det(a):
    a = [[F(x) for x in row] for row in a]
    ans = F(1)
    for j in range(len(a)):
        p = next((i for i in range(j, len(a)) if a[i][j]), None)
        if p is None:
            return F(0)
        if p != j:
            a[j], a[p] = a[p], a[j]
            ans *= -1
        pivot = a[j][j]
        ans *= pivot
        a[j] = [v/pivot for v in a[j]]
        for i in range(j+1, len(a)):
            scale = a[i][j]
            a[i] = [x-scale*y for x, y in zip(a[i], a[j])]
    return ans


def pmul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def peval(a, x):
    return sum(F(c)*x**i for i, c in enumerate(a))


def gaussian_mul(z, w):
    return [z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]]


def gaussian_sum(*zs):
    return [sum(z[i] for z in zs) for i in range(2)]


def exact_probes():
    # A rational input (a,b) lies in ker[1,i] iff a=b=0.
    kernel_vector = [[0, -1], [1, 0]]
    kernel = gaussian_sum(gaussian_mul([1, 0], kernel_vector[0]),
                          gaussian_mul([0, 1], kernel_vector[1]))
    conjugate = [[0, 1], [1, 0]]
    conjugate_image = gaussian_sum(gaussian_mul([1, 0], conjugate[0]),
                                   gaussian_mul([0, 1], conjugate[1]))
    assert kernel == [0, 0] and conjugate_image == [0, 2]
    rational_constraints = [[1, 0], [0, 1]]
    assert det(rational_constraints) == 1 and 1*(-2)+2*1 == 0
    hodge = dict(
        guard=dict(coefficient='Q inside Q(i); Gaussian rationals encoded [real,imaginary]',
                   receiver='Two-dimensional coefficient descent toy receiver only',
                   domain='No smooth projective variety, Chow group or genuine period map supplied',
                   authority='exact finite computational separator; no Hodge gate discharged'),
        linear_form=[[1, 0], [0, 1]], extension_kernel_vector=kernel_vector,
        extension_kernel_image=kernel, conjugate_kernel_vector=conjugate,
        conjugate_image=conjugate_image, rational_constraint_matrix=rational_constraints,
        rational_constraint_determinant=1, rational_kernel_dimension=0,
        extension_kernel_dimension=1,
        positive_rational_control=dict(linear_form=[1, 2], kernel_vector=[-2, 1], image=0),
        conclusion='A nonzero extension-coefficient kernel vector does not produce a nonzero rational kernel vector.',
        falsifier='A nonzero rational pair (a,b) satisfying a+i*b=0 would contradict the exact coefficient equations.',
        passed=True)

    # Polynomial entries use ascending coefficients, and the same marked Q^2 carrier.
    off = [0, 0, 0, 0, 0, 1]
    t = F(1, 2)
    response = [[F(1), t**5], [t**5, 1+t*t]]
    diagonal = [[F(1), F(0)], [F(0), 1+t*t]]
    assert all(c == 0 for c in off[:5]) and off[5] == 1
    assert det(response) == F(1279, 1024) and det(diagonal) == F(5, 4)
    assert response[0][0] > 0 and det(response) > 0 and response != diagonal
    kahler = dict(
        guard=dict(coefficient='Q[t], with rational t=1/2 positive-control evaluation',
                   carrier='Same marked free rank2 module for both matrices',
                   grading='Fourth-order entrywise jets; no claim about all Taylor orders',
                   receiver='Finite polynomial response model; no native categorical geometric arrow'),
        response_polynomials=[[[1], off], [off, [1, 0, 1]]],
        comparator_polynomials=[[[1], [0]], [[0], [1, 0, 1]]],
        equal_diagonal_polynomials=True, equal_jets_through_order=4,
        first_off_diagonal_difference_order=5,
        determinant_difference=[0]*10+[-1],
        positive_control=dict(t='1/2', response=[[str(x) for x in row] for row in response],
                              determinant='1279/1024', comparator_determinant='5/4',
                              both_positive_definite=True),
        conclusion='Equal diagonal responses and fourth-order jets do not fix the fifth-order mixed response, even with positive matrices on the same finite carrier.',
        falsifier='A universal fourth-jet-to-full-response rule must reject this literal pair or add a degree/uniqueness hypothesis.',
        passed=True)

    boundary = [[-1, 0, 1], [1, -1, 0], [0, 1, -1]]
    action = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
    f0 = [[1, 0, 0], [0, 0, 1], [0, 1, 0]]
    f1 = [[0, 0, -1], [0, -1, 0], [-1, 0, 0]]
    identity = [[int(i == j) for j in range(3)] for i in range(3)]
    zero = [[0]*3 for _ in range(3)]
    chain_defect = sub(mm(boundary, f1), mm(f0, boundary))
    equivariance_defect = sub(mm(f0, action), mm(action, f0))
    assert chain_defect == zero and equivariance_defect != zero
    assert mm([[1, 1, 1]], f0) == [[1, 1, 1]]
    assert mm(boundary, action) == mm(action, boundary)
    assert mm(mm(action, action), action) == identity
    assert sub(mm(identity, action), mm(action, identity)) == zero
    lie = dict(
        guard=dict(coefficient='Z', receiver='Oriented triangle chain complex with specified C3 rotation',
                   domain='Finite C3 action; no lattice, building, measurable boundary or rigidity hypotheses',
                   orientation='Edges e01,e12,e20; reflection fixes v0 and exchanges v1,v2',
                   variance='Maps must commute with the fixed action, not a conjugated action'),
        boundary=boundary, action=action, vertex_map=f0, edge_map=f1,
        chain_defect=chain_defect, augmentation_preserved=True,
        action_preserves_boundary=True, action_order=3,
        equivariance_defect=equivariance_defect,
        positive_identity_control=dict(chain_defect=zero, equivariance_defect=zero),
        conclusion='An augmentation-preserving chain map can fail equivariance for the fixed action.',
        falsifier='Any promotion from chain compatibility to EquivariantChainMap must account for this nonzero commutator.',
        passed=True)

    roots = list(range(5))
    vandermonde = [[a**j for j in range(5)] for a in roots]
    vd = det(vandermonde)
    denominator = [1]
    for a in roots:
        denominator = pmul(denominator, [-a, 1])
    quotients = []
    for a in roots:
        quotient = [1]
        for b in roots:
            if b != a:
                quotient = pmul(quotient, [-b, 1])
        assert pmul(quotient, [-a, 1]) == denominator
        quotients.append(quotient)
    assert vd == 288 and len(denominator)-1 == 5
    assert all(peval(denominator, F(a)) == 0 for a in roots)
    condensed = dict(
        guard=dict(coefficient='Q[t] with fraction field Q(t)',
                   receiver='Five finite coordinates; denominators nonzero polynomials',
                   bound='Common denominator degree <=4; positive control at degree5',
                   topology='No topology, completed tensor, solid category or perfectoid tower supplied',
                   authority='Exact bounded denominator obstruction only; no infinite-limit theorem'),
        fractions=[dict(numerator=[1], denominator=[-a, 1]) for a in roots],
        common_denominator_constraints=vandermonde, determinant=288,
        nonzero_degree_at_most4_common_denominator_exists=False,
        degree5_common_denominator=denominator, degree4_numerators=quotients,
        conclusion='Coordinatewise small denominators do not give a common denominator within degree4; the exact finite degree5 control succeeds.',
        falsifier='A nonzero polynomial of degree<=4 divisible by all five distinct linear factors would contradict this nonsingular Vandermonde matrix.',
        passed=True)
    return {'classical-hodge': hodge, 'categorical-kahler': kahler,
            'discrete-lie': lie, 'condensed-perfectoid': condensed}


def main():
    start = time.monotonic()
    freeze_path = OUT / 'input-freeze-v1.json'
    freeze = json.loads(freeze_path.read_text())
    for ref in freeze['inputs']:
        assert pin(ROOT / ref['path']) == ref
    probes = exact_probes()
    for query in freeze['queries']:
        client = query['client_id']
        write('probe-' + client + '-v1.json', dict(
            schema='Theory425BlindExactProbe-v1', client_id=client, created_utc=now(),
            implementation=pin(__file__), input_freeze=pin(freeze_path),
            exact_probe=probes[client], hard_gates_discharged=0, automatic_promotions=0))
        cmd = [sys.executable, '-B', 'apoly/reviewed_frontier_qualified.py', '--config',
               'theory424-search-current-v1.json', 'query', query['query'], '--limit', '4']
        before = now()
        result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=False)
        raw = OUT / ('query-' + client + '-stdout-v1.json')
        if raw.exists():
            raise ValueError('Refusing to rewrite query output')
        raw.write_text(result.stdout)
        err = OUT / ('query-' + client + '-stderr-v1.txt')
        err.write_text(result.stderr)
        if result.returncode:
            raise RuntimeError(result.stderr)
        payload = json.loads(result.stdout)
        assert payload['query'] == query['query'] and isinstance(payload['matches'], list)
        write('query-' + client + '-v1.json', dict(
            schema='Theory425BlindQueryReceipt-v1', client_id=client,
            created_utc=now(), started_utc=before, query=query['query'],
            command=cmd, returncode=result.returncode, limit=4,
            configuration=pin(ROOT / 'theory424-search-current-v1.json'),
            backend=pin(ROOT / 'apoly/reviewed_frontier_qualified.py'),
            input_freeze=pin(freeze_path), raw_stdout=pin(raw), stderr=pin(err),
            matches=payload['matches'], eligible_records=payload['eligible_records'],
            library_records=payload['library_records'], native_checker_calls=0,
            corpus_queries=0, automatic_promotions=0,
            qualification='Actual published written-backend query; ranking is advisory and does not bind the mathematical receiver.'))
        print(client, 'exact probe passed;', len(payload['matches']), 'displayed matches', flush=True)
    write('execution-summary-v1.json', dict(schema='Theory425BlindExecutionSummary-v1',
        created_utc=now(), elapsed_seconds=round(time.monotonic()-start, 3),
        all_four_ran=True, exact_probes_passed=4, query_calls=4,
        source_paper_reads=0, repeated_old_proof_credit=0, automatic_promotions=0))


if __name__ == '__main__':
    main()

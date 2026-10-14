"""Bounded source-free baseline probes; writes only its own blind directory."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import json
import os
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def pin(path):
    path = Path(path)
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def run(item):
    name, tail = item
    argv = ['./campaign-code/theory361/run-python.sh', 'apoly/current_atlas_search_389.py',
            '--config', str(OUT.relative_to(ROOT) / 'search-current-opening.json')] + tail
    start = time.monotonic()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    p = subprocess.run(argv, cwd=ROOT, env=env, capture_output=True, timeout=90)
    (OUT / (name + '-stdout.json')).write_bytes(p.stdout)
    (OUT / (name + '-stderr.txt')).write_bytes(p.stderr)
    receipt = dict(name=name, argv=argv, exit_code=p.returncode,
                   elapsed_seconds=round(time.monotonic()-start, 6),
                   stdout=pin(OUT / (name + '-stdout.json')),
                   stderr=pin(OUT / (name + '-stderr.txt')),
                   automatic_promotions=0, native_checker_calls=0)
    write(name + '-command.json', receipt)
    return receipt


plan = json.loads((OUT / 'question-freeze-v1.json').read_text())
jobs = [('reviewed-' + client, ['query', q, '--reviewed-only', '--limit', '3'])
        for client, q in plan['queries'].items()]
for client, sorts in plan['grammar_output_sorts'].items():
    jobs += [('type-' + s, ['grammar', '--output-sort', s, '--limit', '4']) for s in sorts]
with ThreadPoolExecutor(max_workers=4) as pool:
    receipts = list(pool.map(run, jobs))
write('execution-receipts-v1.json', receipts)
assert all(r['exit_code'] == 0 for r in receipts), 'Preserved failed command; inspect before freeze'

# Elementary guard controls are reconstructed here, not imported from a source.
# They test illicit inference schemas, not the full benchmark conjectures.
controls = {}
integer_matrix = [[2, 0], [0, 1]]
controls['classical-hodge'] = dict(
    receiver='Integral comparison Z^2 -> Z^2; rational comparison Q^2 -> Q^2',
    matrix=integer_matrix, determinant=2, rational_inverse=[['1/2', 0], [0, 1]],
    cokernel='Z/2', missing_integral_preimage=['1/2', 0],
    derivation='The first image coordinate is even; (1,0) has no integral preimage although the map is a Q-isomorphism.',
    relevance='Coefficient guards on integral local cycle claims remain necessary; this does not obstruct Q-cycle construction.',
    automatic_promotions=0)
a = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
b = [[Fraction(1), Fraction(1, 2)], [Fraction(1, 2), Fraction(1)]]
assert a[0][0] == b[0][0] and a[1][1] == b[1][1]
assert b[0][0]*b[1][1]-b[0][1]*b[1][0] == Fraction(3, 4)
controls['categorical-kahler'] = dict(
    receiver='Symmetric positive definite response matrices over Q, and polynomial jets at 0',
    matrices=[[[str(x) for x in row] for row in m] for m in [a, b]],
    determinants=['1', '3/4'], diagonals_equal=True, off_diagonals_equal=False,
    jet_control={'f':'0', 'g':'x^5', 'jet_order':4, 'same_jet_at_zero':True, 'values_at_one':[0, 1]},
    derivation='Both leading principal minors are positive; equal diagonal and positive response do not determine off-diagonal entries. All derivatives of x^5 through order 4 vanish at 0, but x^5 is nonzero.',
    relevance='Neither positive diagonal data nor bounded response jets supplies a full nonlinear natural geometric comparison.',
    automatic_promotions=0)
# Q8 multiplication by signed basis {1,i,j,k}; quotient signs gives V4.
table = [[(1,0),(1,1),(1,2),(1,3)],[(1,1),(-1,0),(1,3),(-1,2)],
         [(1,2),(-1,3),(-1,0),(1,1)],[(1,3),(1,2),(-1,1),(-1,0)]]
def mul(x,y):
    z=table[x[1]][y[1]]
    return x[0]*y[0]*z[0],z[1]
elements=[(s,b) for s in [1,-1] for b in range(4)]
assert all(mul(mul(x,y),z)==mul(x,mul(y,z)) for x in elements for y in elements for z in elements)
assert all(mul(x,x)==(-1,0) for x in elements if x[1]!=0)
controls['discrete-lie'] = dict(
    receiver='Central extension 1 -> C2 -> Q8 -> V4 -> 1',
    associativity_checks=512, nonidentity_quotient_lifts=6,
    every_nonidentity_quotient_lift_squares_to='-1',
    section_exists=False,
    derivation='Every nonidentity element of V4 has order 2. Its two lifts in Q8 square to -1, so no lift can be the image under a group-homomorphic section. The quotient erases the central stabilizer.',
    relevance='Object or orbit truncation cannot supply a compatible action lift or erase the coefficient obstruction.',
    automatic_promotions=0)
controls['condensed-perfectoid'] = dict(
    receiver='Ordinary Z-modules: M=direct_sum_{i>=1} Z and N=product_{n>=1} Z',
    map='M tensor N -> product_{n>=1} M',
    target_element='(e_n)_{n>=1}', finite_truncation_support_sizes=list(range(1,9)),
    surjective=False,
    derivation='Every finite sum of pure tensors in the source has all output coordinates supported in one finite subset of the basis of M. The sequence (e_n) has no such common support. Every finite truncation is nevertheless in the image.',
    relevance='Finite-stage surjectivity does not justify infinite tensor/product exchange. The guard control concerns ordinary tensor; an asserted solid exchange requires its own topology and dualizability proof.',
    automatic_promotions=0)
write('hostile-controls-v1.json', controls)
write('execution-summary-v1.json', dict(commands=len(receipts), completed=len(receipts),
      successful=sum(r['exit_code']==0 for r in receipts), source_free_guard_controls=len(controls),
      completed_utc=datetime.now(timezone.utc).isoformat(), automatic_promotions=0,
      native_checker_calls=0, authority='exact local controls and bounded read-only declaration/reviewed retrieval'))
print(json.dumps({'commands':len(receipts),'controls':len(controls),'all_commands_passed':True}))

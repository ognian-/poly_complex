"""Independent draft plumbing review and rational Fourier reconstruction.

No activation: the service verification function is replaced only inside an
isolated in-memory envelope harness. Physical runtime verification is tested
separately and must continue to reject PENDING.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from itertools import product
from math import comb
from copy import deepcopy
from types import SimpleNamespace
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT), str(ROOT / 'apoly')]


def hash_file(p):
    return sha256((ROOT / p).read_bytes()).hexdigest()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, sort_keys=True, indent=2) + '\n')


drafts = ['apoly/theory358_services.py', 'apoly/theory358_interfaces.py',
          'apoly/theory358_live_search_current.py', 'apoly/theory358_search.py',
          'apoly/theory358_adjudication.py', 'theory358-analytic-adjudication.md']
inspected_pins = {p: hash_file(p) for p in drafts}
for p in drafts:
    name = 'integration-draft-snapshot-' + Path(p).name
    if (OUT / name).exists():
        raise RuntimeError('Review snapshot already exists')
    (OUT / name).write_bytes((ROOT / p).read_bytes())

import theory358_services as services
import theory358_interfaces as interfaces
import theory358_search as cli
import theory357_policy as inherited_policy

assert services.DEPENDENCY_SHA == 'PENDING'
try:
    services.verify()
    raise AssertionError('Draft unexpectedly active')
except ValueError as error:
    pending_reason = str(error)
    assert 'unreviewed dependency boundary' in pending_reason

bridge = inherited_policy.verify()  # Actual physical bytes, read-only.
old_paths = ['apoly/theory357_policy.py', 'apoly/theory357_services.py',
             'apoly/theory357_interfaces.py', 'apoly/theory357_live_search_current.py',
             'apoly/theory357_search.py', 'apoly/theory357_adjudication.py',
             'apoly/autonomous_runtime.py', 'apoly/theory356_services.py',
             'apoly/theory356_interfaces.py', 'apoly/__init__.py']
old_unchanged = {}
for p in old_paths:
    committed = subprocess.run(['git', 'show', 'HEAD:' + p], cwd=ROOT,
                               check=True, capture_output=True).stdout
    old_unchanged[p] = {'sha256': hash_file(p),
                        'equals_current_committed_bytes': committed == (ROOT / p).read_bytes()}
assert all(row['equals_current_committed_bytes'] for row in old_unchanged.values())

specs = {fn.__name__: dict(interface=name, input_sort=ins, output_sort=out)
         for name, ins, out, fn in interfaces.SPECS}
assert set(specs) == set(services.OUTPUTS) == set(services.MODULES)
assert all(specs[k]['output_sort'] == v for k, v in services.OUTPUTS.items())

# Check actual mathematical output schemas using pinned fresh trajectory bytes.
plan_path = 'campaign-code/theory358/trajectory/questions-and-actions-before-execution.json'
plan = json.loads((ROOT / plan_path).read_text())
trace = json.loads((ROOT / 'campaign-code/theory358/trajectory/native-checker-transcripts.json').read_text())
port_names = {'gamma': 'sparse', 'odd-inverse': 'odd'}
native_outputs = {}
for row in trace['calls']:
    if row['feedback']['checker_status'] == 'accepted-native-construction':
        ref = row['feedback']['output_ref']
        assert hash_file(ref['path']) == ref['sha256']
        family = port_names.get(row['action_ast']['port'], row['action_ast']['port'])
        native_outputs.setdefault(family, (json.loads((ROOT / ref['path']).read_text()), ref))
assert set(native_outputs) == set(specs)

real_verify, real_load = services.verify, services._load
envelope_results = []
try:
    services.verify = lambda: None  # Isolated representation test; never activation.
    for family, (out, ref) in sorted(native_outputs.items()):
        actual_sort = out.get('output_sort', out.get('analysis', {}).get('result', {}).get('output_sort'))
        assert actual_sort == specs[family]['output_sort']
        services._load = lambda name, value=out: SimpleNamespace(receive_packet=lambda packet: deepcopy(value))
        result = services._call(family, {})
        normalized = result['analysis']['result']
        assert normalized['output_sort'] == specs[family]['output_sort']
        assert type(normalized['automatic_promotions']) is int and normalized['automatic_promotions'] == 0
        probes = []
        for kind in ['wrong-sort', 'outer-bool-promotion', 'inner-bool-promotion']:
            bad = deepcopy(out)
            if 'output_sort' in bad:
                inner = bad
            else:
                inner = bad['analysis']['result']
            if kind == 'wrong-sort':
                inner['output_sort'] = 'GlobalAlgebraicCycleRealization'
            elif kind == 'outer-bool-promotion':
                bad['automatic_promotions'] = False
            else:
                inner['automatic_promotions'] = False
            services._load = lambda name, value=bad: SimpleNamespace(receive_packet=lambda packet: deepcopy(value))
            try:
                services._call(family, {})
                raise AssertionError('Mutated envelope accepted: ' + family + ' ' + kind)
            except ValueError as error:
                probes.append({'hostile': kind, 'rejected': True, 'reason': str(error)})
        envelope_results.append({'family': family, 'actual_native_output': ref,
            'actual_output_sort': actual_sort, 'normalization_preserves_scoped_fields': True,
            'hostiles': probes})
finally:
    services.verify, services._load = real_verify, real_load
assert services.DEPENDENCY_SHA == 'PENDING'

# Exercise actual CLI routing expressions without constructing a live atlas.
original_dispatch = cli.parent.parent.original_dispatch
attach = cli.parent.parent.parent.attach_declaration_cautions
old_cache_root = cli.managed_cache.DEFAULT_CACHE_ROOT
dispatch_calls = []
try:
    cli.parent.parent.original_dispatch = lambda args, cfg: {'actual_backend_passed': cfg['backend']}
    cli.parent.parent.parent.attach_declaration_cautions = lambda result, args, cfg: dict(result, annotation_backend=cfg['backend'])
    output = cli.dispatch(SimpleNamespace(command='info'), {'backend': 'theory358_live_search_current'})
    assert output == {'actual_backend_passed': 'theory358_live_search_current',
                      'annotation_backend': 'theory345_live_search_current'}
    assert str(cli.managed_cache.DEFAULT_CACHE_ROOT) == '/tmp/poly-complex-theory358/atlas-v2'
    dispatch_calls.append({'branch': 'current358', 'output': output,
                           'cache_root': str(cli.managed_cache.DEFAULT_CACHE_ROOT)})
finally:
    cli.parent.parent.original_dispatch = original_dispatch
    cli.parent.parent.parent.attach_declaration_cautions = attach
    cli.managed_cache.DEFAULT_CACHE_ROOT = old_cache_root
parser = cli.cli.parser()
args = parser.parse_args(['mechanisms', '--state', 'literal-state.json', '--round-id', 'review'])
assert args.command == 'mechanisms'

# Independent exact shells. No native constructor or rate producer imports.
group = tuple(product(range(3), repeat=4))
hamming = lambda g: sum(x != 0 for x in g)
counts = [comb(4, h) * 2**h for h in range(5)]


def polynomial(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def shell_raw(h):
    result = [1]
    for i in range(4):
        result = polynomial(result, [1, -1] if i < h else [1, 2])
    return result


raw = [[shell_raw(hamming(g))[s] for g in group] for s in range(5)]
index = {g: i for i, g in enumerate(group)}
products_checked = 0
for s, r in product(range(5), repeat=2):
    for a in group:
        value = sum(raw[s][index[g]] * raw[r][index[tuple((x-y) % 3 for x, y in zip(a, g))]] for g in group)
        expected = 81 * raw[s][index[a]] if s == r else 0
        assert value == expected
        products_checked += 1
assert all(sum(raw[s][i] for s in range(5)) == (81 if g == (0, 0, 0, 0) else 0)
           for i, g in enumerate(group))
kernel_l1 = [F(sum(abs(v) for v in row), 81) for row in raw]
assert all(x <= 81 for x in kernel_l1)

regularity = {'proof_review': 'PASS for0<beta<M on finite native group and arbitrary finite ancillary Schatten-p,1<=p<=infinity',
    'proof_without_Hilbert_orthogonality': True,
    'exact_shell_counts': counts, 'exact_projector_kernel_l1': [str(x) for x in kernel_l1],
    'max_nonfixed_projector_kernel_l1': str(max(kernel_l1[1:])),
    'exact_projector_product_checks': products_checked,
    'partition_identity_checks': 81,
    'constants': {
        'cD': 'sup_(y>0) y^(-beta)(1-exp(-y))^M >0 finite',
        'cA': '(M-beta)^(M-beta) exp(-(M-beta)) >0 finite',
        'D_upper': 'D(f)<=sum_s||P_s|| (cD/cA) A(f)',
        'A_upper': 'A(f)<=sum_s||P_s|| (cA/cD) D(f)',
        'coarse_common_equivalence_constant': '4 K max(cD/cA,cA/cD), K=max_s||P_s||',
        'sharper_native_projector_sum': str(sum(kernel_l1[1:]))},
    'new_endpoint_facet': {
        'beta_equals_M': 'For positive integer M and contraction T_t, D_M(f)=A_M(f)=||L^M(f-Ef)||p. Integral (I-T_t)^M=t^M int_[0,1]^M L^M T_(t sum u_i)du gives upper; strong continuity gives lower at t->0.',
        'beta_equals_0': 'Finite shell argument remains equivalent: cD=1, cA=M^M exp(-M). This is a separate limiting statement, not an excluded receiver.',
        'beta_greater_M': 'For nonfixed f, both quantities diverge at0 through t^(M-beta)L^M f; no finite norm equivalence asserted.',
        'beta_negative': 'Nonfixed D diverges at infinity, while A finite for the finite positive-rate receiver.'},
    'limits': ['No infinite diffuse uniform projector sum', 'No original Campanato/source-domain adapter',
               'No learned/training evidence', 'No finite Schatten-p entropy optimality',
               'p<1 excluded: triangle inequality fails', 'No unforced/Gamma-viscosity generator identification']}

assert all(hash_file(p) == h for p, h in inspected_pins.items()), 'Draft changed during inspection'
packet = {'schema': 'Theory358IndependentIntegrationDraftReview-v1',
    'draft_code_pins': inspected_pins, 'reviewed_activation': 'PENDING; not changed',
    'physical_pending_rejection': pending_reason, 'actual_declarations': specs,
    'isolated_envelope_harness': envelope_results,
    'envelope_harness_scope': 'Fresh service normalization/hostile checks over physically pinned prior fresh native outputs. Verification bypass is confined to this isolated in-memory representation test and restored; no active service claim.',
    'physical_inherited_bridge': bridge, 'old_code_unchanged': old_unchanged,
    'cli_dispatch_harness': dispatch_calls, 'mechanisms_parser': 'PASS',
    'current_config': {'backend': json.loads((ROOT / 'search-current.json').read_text())['backend'],
        'draft_current358_not_published': True},
    'source_property_review': '358 wrapper calls inherited source property, which verifies pins and manages eager cache/close; parent federation remains, current mechanism module changed to358. Native engine swapped before lazy source creation.',
    'issues_fixed_before_freeze': ['Exact family output mapping now checked', 'Strict beta strip no longer claimed to exclude endpoints'],
    'pending_activation_checks': ['Root frozen runtime manifest must pin ports, constructor/source proofs and reviewed unactivated service bytes',
        'Root358 manual registry must contain inherited27 immutable records with parent hash, as root confirmed',
        'Run actual activated CLI/native nine ports and current query/grammar/coordinates; no such activation performed here'],
    'regularity': regularity, 'automatic_promotions': 0,
    'conclusion': 'PASS corrected draft structure and finite regularity; activation/registry publication remain root obligations'}
save('integration-draft-review.json', packet)
save('integration-draft-regularity.json', regularity)
print(json.dumps({'conclusion': packet['conclusion'], 'native_ports': len(specs),
                  'isolated_hostile_envelopes': 27, 'projector_products': products_checked,
                  'projector_l1': list(map(str, kernel_l1)), 'automatic_promotions': 0}, indent=2))

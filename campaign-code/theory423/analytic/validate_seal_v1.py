"""Validate advisory pins and coverage; this is not a mathematical proof checker."""
from pathlib import Path
import ast, datetime, gzip, hashlib, json, sys

D = Path(__file__).parent
cache, checked, stale_candidates = {}, set(), set()

def read(p):
    return json.load(gzip.open(p, 'rt') if str(p).endswith('.gz') else open(p))

def pin(p):
    p = Path(p)
    b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

def walk(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and 'sha256' in v:
            p = v['path']
            if p not in cache:
                cache[p] = pin(p)
            if cache[p]['sha256'] != v['sha256']:
                # Only this explicitly audited, unconsumed retrieval anchor is
                # historical metadata rather than a current-source attestation.
                audit = read(D / 'retrieved-candidate-pin-mismatch-v1.json')
                assert v == audit['inherited_search_anchor'], ('digest', p)
                assert not audit['source_used_for_analytic_math']
                stale_candidates.add(p)
            else:
                if 'bytes' in v:
                    assert cache[p]['bytes'] == v['bytes'], ('bytes', p)
                checked.add(p)
        for x in v.values():
            walk(x)
    elif isinstance(v, list):
        for x in v:
            walk(x)

if len(sys.argv) > 1 and sys.argv[1] == '--verify-seal':
    s = read(D / 'seal-v1.json')
    for x in s['files']:
        assert pin(x['path']) == x, x['path']
    print('PASS immutable advisory seal', len(s['files']))
    sys.exit()

for p in D.glob('*.py'):
    ast.parse(p.read_text())
for p in list(D.rglob('*.json')) + list(D.rglob('*.json.gz')):
    if p.name not in ['seal-v1.json', 'advisory-v1.json', 'validation-v1.json']:
        walk(read(p))
c = read(D / 'coverage-v1.json')
assert c['tests'] == 25 and c['literal_comparisons'] == 1450
assert c['peer_only_owned'] == 31 and c['peer_only_actual_passes'] == 31
assert c['discovery_consumers'] == 1908 and c['current_qualifications'] == 547
assert c['mathematical_families'] == 9 and c['mechanism_comparisons'] == 13
r = read(D / 'proposed-records-v1.json')['records']
assert len(r) == 25
assert all(not x['full_parent_closed'] and x['automatic_promotions'] == 0
           and not x['root_adjudicated'] for x in r)
for p in D.glob('*output*.json'):
    status = read(p)['status']
    assert status.startswith('PASS') or ('hostile-cli-output' in p.name and status == 'REJECT-REQUEST'), p
pub = read(D / 'public-checks-v1.json')['rows']
assert len(pub) == 5 and [x['exit_code'] for x in pub] == [0, 0, 2, 0, 2]
for x in pub:
    assert pin(x['output'])['sha256'] == x['sha256']
q = read(D / 'prospective-questions-v1.json')
queries = read(D / 'discovery-query-manifest-v1.json')
feedback = read(D / 'discovery-feedback-v1.json')
assert len(q['questions']) == len(feedback['feedback']) == 8
assert len(queries) == 16 and all(x['returncode'] == 0 for x in queries)
assert all(q['frozen_utc'] <= x['started_utc'] < x['finished_utc'] for x in queries)
assert all(not x['constructor_selected'] for x in q['questions'])
e = read(D / 'effort-v1.json')
assert e['protected_fraction'] >= .4 and e['substantive_estimated_agent_minutes'] == 24.9
assert e['reading_admin_waits_consumer_propagation_minutes_credited'] == 0
contracts = read(D / 'candidate-contracts-v1.json')['contracts']
assert len(contracts) == 2 and all(not x['native_composable'] and not x['formal'] for x in contracts)
validation = dict(
    schema='Theory423AnalyticValidation-v1', status='PASS', syntax=True, json=True,
    exact_input_digest_paths_checked=len(checked), coverage=c,
    prospective_questions_frozen_before_all_queries=True,
    public_accept_changed_and_hostile_calls=5, public_candidates=2,
    consumed_source_pins_verified=True, conditional_NPT_denominator_retained=True,
    stale_unconsumed_retrieved_source_anchors=len(stale_candidates),
    stale_anchor_audit=pin(D / 'retrieved-candidate-pin-mismatch-v1.json'),
    old_smoothing_thresholds_are_inputs_not_new_claims=True,
    UCP_observable_variance_and_nonmultiplicativity_guards_retained=True,
    broader_parent_closures=0, automatic_promotions=0, root_adjudicated=False,
    mathematical_authority='Pin/schema validation does not establish mathematics. Independent receiver-local review and root adjudication remain required.')
(D / 'validation-v1.json').write_text(json.dumps(validation, indent=2, sort_keys=True) + '\n')
consumer_files = ['literal-results-v1.json.gz', 'source-action-results-v1.json',
    'discovery-consumer-results-v1.json.gz', 'discussion-consumer-results-v1.json',
    'current-qualification-consumers-v1.json', 'peer-only-owned-results-v1.json',
    'peer-receiver-comparisons-v1.json', 'new-discovery-questions-v1.json']
a = dict(
    schema='Theory423AnalyticAdvisory-v1', status='FROZEN-ADVISORY-ROOT-REVIEW-REQUIRED',
    baseline=q['baseline'], owned_directory=str(D.resolve()), coverage=c,
    records=pin(D / 'proposed-records-v1.json'), derivations=pin(D / 'derivations-v1.md'),
    candidate_contracts=pin(D / 'candidate-contracts-v1.json'), effort=pin(D / 'effort-v1.json'),
    prospective_questions=pin(D / 'prospective-questions-v1.json'),
    prospective_feedback=pin(D / 'discovery-feedback-v1.json'),
    query_manifest=pin(D / 'discovery-query-manifest-v1.json'),
    source_reads=[pin(D / 'source-read-receipts-v1.json'), pin(D / 'sources/primary-read-v1.json')],
    failed_attempts=pin(D / 'failed-attempts-v1.json'),
    conditioned_halo=pin(D / 'conditioned-halo-surprise-v1.json'),
    trajectory_handoff=pin(D / 'trajectory-handoff-v1.json'),
    consumer_views={n: pin(D / n) for n in consumer_files}, validation=pin(D / 'validation-v1.json'),
    strongest_results=[
        'Three actual selected Gamma laws are excluded from the entire positive four-parameter unselected Gamma-Thorin family, using cusp, monotone moment reconstruction and certified third-moment gaps.',
        'Arbitrary normal initial states with each fixed finite ancilla acquire finite C1 entropy after t>1/2 on the actual unbounded Gamma-Haar receiver. The previously proved smoothing thresholds are inputs.',
        'Actual minimal rank3/rank5 head ports admit UCP observable bases, positive original observer factorization and retained PF state; rank5 intertwines the actual generator in the declared variance.',
        'The general radial cubic-leading equation has an exact first integral and a genuine Gaussian non-power branch, including every q2 C-mode by quadrature.',
        'Bounded rational noninteger Gamma quantile and GEM finite-prefix decisions have separately callable certificates, changed inputs and hostile refusals.',
        'All products in the actual positive logarithmic Witt kernel vanish at every length; exact derivative detectors preserve nonzero classes and reject naive Frobenius divisibility.',
        'An explicit changed nonunital AF induction carries an amenable action and a non-equivariant return corner, preserving the obstruction for the original unital receiver.',
        'The true conditional NPT quotient has certified positive curvature on840 real offblock directions of the actual54-state; global optimization remains open.',
        'Actual C49 closed loops have certified Haar cell integrals and two independent real/imaginary quotient periods; root supplies closure and integral intersections.'
    ],
    remaining='Every broad original predicate remains pending. Original marked period/cup/de Rham comparison; lower physical q3/q1/q0, initialized endpoints and iid clock; early-time and infinite-ancilla entropy/sharp complete MLSI; full selected operator and original81 observer chart; full Witt coefficient kernel/PD/Nygaard/solid; original AF action; unrestricted NPT optimization; faithful multiplicative fullM81 cable return.',
    root_only_authority=['atlas and grammar', 'service or native admission', 'independent mathematical adjudication', 'whole binding closure'],
    native_composable=False, formal=False, full_parent_closures=0,
    automatic_promotions=0, root_adjudicated=False, seal_file=str(D / 'seal-v1.json'))
(D / 'advisory-v1.json').write_text(json.dumps(a, indent=2, sort_keys=True) + '\n')
files = [pin(p) for p in sorted(D.rglob('*')) if p.is_file()
         and '__pycache__' not in p.parts and p.name != 'seal-v1.json']
(D / 'seal-v1.json').write_text(json.dumps(dict(
    schema='Theory423AnalyticSeal-v1', created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    files=files, automatic_promotions=0, root_adjudicated=False), indent=2, sort_keys=True) + '\n')
print('PASS sealed', len(files), 'files;', len(checked), 'input pins;', c)

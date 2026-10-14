"""Read-only exact final Theory409 input check; no inferred mathematics."""
from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[3]
MANIFEST = 'campaign-code/theory410/publication-engineering/predecessor-input-pins-v1.json'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def pin(path):
    need(type(path) is str and path and not Path(path).is_absolute()
         and '..' not in Path(path).parts and str(Path(path)) == path,
         'Literal relative input required')
    target = R / path
    need(target.resolve() == target and not target.is_symlink(), 'Nonliteral input')
    raw = target.read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    return json.loads((R / path).read_bytes())


def checked(ref):
    need(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256'}, 'Exact input reference required')
    need(type(ref['bytes']) is int and pin(ref['path']) == ref, 'Changed input pin')
    return read(ref['path'])


def verify():
    frozen = read(MANIFEST)
    for path, ref in frozen['inputs'].items():
        need(pin(path) == ref, 'Changed final409 input: ' + path)
    cfg = read('theory409-search-current-v1.json')
    roles = read('campaign-code/theory409/root/input-versions-v1.json')
    need(roles['root_adjudicated'] is True and roles['automatic_promotions'] == 0, 'Root role authority required')
    for ref in roles['inputs'].values():
        checked(ref)
    selected = roles['inputs']['selected_records']
    need(selected == pin('campaign-code/theory409/root/selected-records-input-v2.json'),
         'Current selected v2 is required; historical v1 cannot substitute')
    decisions = read('campaign-code/theory409/root/publication-decisions-v2.json')
    need(decisions['root_adjudicated'] is True and decisions['adjudicated_by'] == 'root'
         and decisions['automatic_promotions'] == 0, 'Current decisions v2 authority required')
    continuity = read('campaign-code/theory409/review-continuity/advisory-packet-v2.json')
    need(continuity['root_selected'] == selected, 'Final continuity uses another selection')
    runtime = read('campaign-code/theory409/review-runtime/publication-role-map-v1.json')
    adoption = read('campaign-code/theory409/root/publication-evidence-adoption-v1.json')
    for role, ref in runtime['roles'].items():
        need(pin(ref['path']) == ref, 'Changed mixed runtime role: ' + role)
        if role in adoption['roles']:
            need(adoption['roles'][role] == ref, 'Root runtime adoption differs: ' + role)
    qref = cfg['reviewed_frontier']['current_receiver_qualifications']
    q = checked(qref)
    need(len(q['qualifications']) == len({x['record_id'] for x in q['qualifications']}) == 26,
         'Exact inherited 26 qualifications required')
    for row in q['qualifications']:
        need(row['native_execution'] is False and row['root_adjudicated'] is True
             and type(row['automatic_promotions']) is int and row['automatic_promotions'] == 0,
             'Qualification authority differs')
    registry = checked(cfg['checked_source_services']['manifest'])
    need(len(registry['services']) == cfg['checked_source_services']['services'] == 241,
         'Actual inherited service count differs')
    previous = read('atlas-deltas/theory408/checked-source-services-v1.json')['services']
    need(len(previous) == 237 and registry['services'][:237] == previous,
         'Existing 237 service prefix changed')
    publication = read('theory409-scoped-math-publication-v1.json')
    need((publication['cumulative_reviewed_records'], publication['cumulative_scoped'],
          publication['cumulative_pending']) == (2575, 2330, 245), 'Actual reviewed library differs')
    scope = read('planning/after-theory409/scope-v1.json')
    portfolio = checked(roles['inputs']['successor_portfolio'])
    need(scope['root_theory409_successor_test_portfolio'] == roles['inputs']['successor_portfolio']
         == scope['complete_current_inputs']['portfolio'], 'Complete current successor role differs')
    expected = dict(bindings=2299, completed_inputs=131, facets=562, parents=63,
                    historical_contexts=5353, active_contexts=5168, completed_contexts=185,
                    literal_source_actions=46, supplemental_sources=77, total_tests=89)
    need(all(type(portfolio['counts'].get(k)) is int and portfolio['counts'][k] == v
             for k, v in expected.items()), 'Actual final portfolio count differs')
    ledger_bytes = (R / 'discovery-frontier/commitments-v1.jsonl').stat().st_size
    need(ledger_bytes < 100_000_000, 'Current ledger exceeds strict decimal100MB limit')
    return dict(schema='Theory410PredecessorCheck-v1', status='PASS-READ-ONLY',
                repository_commit=frozen['repository_commit'], exact_inputs=pin(MANIFEST),
                configuration=pin('theory409-search-current-v1.json'), manual=pin('theory409-search-manual-v1.md'),
                qualifications=qref, qualification_count=26, services=241,
                reviewed_records=2575, counts=expected,
                successor_portfolio=roles['inputs']['successor_portfolio'],
                current_role_map=pin('campaign-code/theory409/root/input-versions-v1.json'),
                selected_records=selected, publication_decisions=pin('campaign-code/theory409/root/publication-decisions-v2.json'),
                continuity_advisory=pin('campaign-code/theory409/review-continuity/advisory-packet-v2.json'),
                runtime_role_map=pin('campaign-code/theory409/review-runtime/publication-role-map-v1.json'),
                ledger_bytes=ledger_bytes, remaining_decimal100MB_bytes=100_000_000-ledger_bytes,
                automatic_promotions=0, repository_writes=0,
                mathematical_execution_credit=0, source_execution_credit=0)


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2, sort_keys=True))

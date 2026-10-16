'Read-only exact final420 role check; all expected counts come from its capture.'
from pathlib import Path
from hashlib import sha256
import gzip
import json

R = next(p for p in Path(__file__).resolve().parents if (p/'apoly').is_dir() and (p/'AGENTS.md').is_file())
MANIFEST = 'campaign-code/theory421/publication-engineering/predecessor-input-pins-v1.json'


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
    raw = (R / path).read_bytes()
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)


def checked(ref):
    need(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256'}, 'Exact input reference required')
    need(type(ref['bytes']) is int and pin(ref['path']) == ref, 'Changed input pin')
    return read(ref['path'])


def verify():
    frozen = read(MANIFEST)
    # Historical aliases are validated through their byte-exact opening snapshots.
    # They intentionally move during the current campaign; their old bytes do not.
    aliases = {'research-frontier-current.json': 'campaign-code/theory421/publication-engineering/predecessor-current-pointer-snapshot-v1.json',
               'search-current.json': frozen['roles']['configuration']['path'],
               'search-manual.md': frozen['roles']['manual']['path']}
    for path, ref in frozen['inputs'].items():
        observed = pin(aliases.get(path, path))
        need(dict(observed, path=path) == ref, 'Changed final420 input: ' + path)
    role = frozen['roles']
    cfg = checked(role['configuration'])
    roles = checked(role['current_role_map'])
    need(roles['root_adjudicated'] is True and type(roles['automatic_promotions']) is int
         and roles['automatic_promotions'] == 0, 'Root role authority required')
    for ref in roles['inputs'].values():
        if ref is not None:checked(ref)
    need(roles['inputs']['selected_records'] == role['selected_records'], 'Exact current selection differs')
    decision = checked(role['publication_decisions'])
    need(decision['root_adjudicated'] is True and decision['adjudicated_by'] == 'root'
         and type(decision['automatic_promotions']) is int and decision['automatic_promotions'] == 0,
         'Current root decision authority required')
    continuity = checked(role['continuity_advisory'])
    need(continuity['root_selected'] == role['selected_records'], 'Exact operative continuity selection differs')
    runtime = checked(role['runtime_role_map'])
    adoption = checked(role['evidence_adoption'])
    need(adoption['runtime_role_map']==role['runtime_role_map'], 'Adopted authored runtime map differs')
    need(decision['binding_completion_admission']==role['binding_completion_admission'], 'Completion admission changed')
    need(role['binding_completion_admission'] is None and decision['new_whole_binding_closures']==0,'Actual420 exact zero-binding closure required')
    need(decision['new_native_rules']==decision['new_native_interfaces']==0 and decision.get('native_composition_admission') is None,'Actual420 exact zero native addition required')
    need('native_composition_admission' not in adoption and 'native_composition_admission' not in decision,'Actual420 zero-native admission key must remain absent')
    need(set(adoption['roles']) == set(runtime['roles']) | {'root_contracts'}, 'Actual current runtime advisory roles plus root contract required')
    for name, ref in runtime['roles'].items():
        need(adoption['roles'][name] == ref and pin(ref['path']) == ref, 'Runtime role differs: ' + name)
    for name, ref in adoption['roles'].items():
        need(pin(ref['path']) == ref, 'Changed adopted raw-role bytes: ' + name)
    qref = cfg['reviewed_frontier']['current_receiver_qualifications']
    quals = checked(qref)['qualifications']
    need(qref == role['qualifications'] and len(quals) == len({x['record_id'] for x in quals})
         == frozen['qualification_count'], 'Actual cumulative qualification count differs')
    for row in quals:
        need(row['native_execution'] is False and row['root_adjudicated'] is True
             and type(row['automatic_promotions']) is int and row['automatic_promotions'] == 0,
             'Qualification authority differs')
    registry = checked(role['checked_services'])
    need(len(registry['services']) == cfg['checked_source_services']['services'] == frozen['services'],
         'Actual service count differs')
    publication = checked(role['publication'])
    need({k: publication[k] for k in frozen['publication_counts']} == frozen['publication_counts'],
         'Actual written record counts differ')
    portfolio = checked(role['successor_portfolio'])
    scope = checked(role['complete_successor'])
    need(scope['complete_current_inputs']['portfolio'] == role['successor_portfolio']
         == roles['inputs']['successor_portfolio'], 'Complete successor portfolio differs')
    need(scope['root_theory420_successor_test_portfolio']==role['successor_portfolio'], 'Actual current420 successor portfolio differs')
    need(portfolio['counts'] == frozen['counts'], 'Actual complete portfolio counts differ')
    need(len(portfolio['tests']) == frozen['tests'], 'Actual successor test count differs')
    from predecessor_invariants_v1 import verify_native, reconstruct_counts, verify_helper_inventory, reconstruct_records, verify_coverage_qualification
    verify_native(cfg,frozen,checked,pin)
    need(verify_coverage_qualification(role,checked)==frozen['coverage_qualification'],'Coverage qualification changed')
    need(continuity['current_producer_precedence']==role['current_producer_precedence'],'Current producer precedence differs')
    need(scope['counts']==frozen['historical_scope_header_counts'],'Frozen historical scope header differs')
    need(reconstruct_counts(scope,portfolio,checked)==frozen['reconstructed_counts'], 'Reconstructed opening counts changed')
    verify_helper_inventory(checked,pin)
    need(reconstruct_records(cfg,checked)==frozen['publication_counts'], 'Actual cumulative record reconstruction differs')
    ledger = (R / 'discovery-frontier/commitments-v1.jsonl').read_bytes()
    prefix = frozen['ledger_prefix']
    need(len(ledger) < 100_000_000 and len(ledger) >= prefix['bytes'], 'Ledger strict cap/prefix length differs')
    need(sha256(ledger[:prefix['bytes']]).hexdigest() == prefix['sha256'], 'Closed420 ledger prefix changed')
    return dict(schema='Theory421PredecessorCheck-v1', status='PASS-READ-ONLY',
                repository_commit=frozen['repository_commit'], exact_inputs=pin(MANIFEST),
                configuration=role['configuration'], manual=role['manual'], qualifications=qref,
                qualification_count=len(quals), services=len(registry['services']),
                reviewed_records=publication['cumulative_reviewed_records'], counts=portfolio['counts'],
                successor_portfolio=role['successor_portfolio'], current_role_map=role['current_role_map'],
                selected_records=role['selected_records'], publication_decisions=role['publication_decisions'],
                continuity_advisory=role['continuity_advisory'], runtime_role_map=role['runtime_role_map'],
                ledger_bytes=len(ledger), remaining_decimal100MB_bytes=100_000_000-len(ledger),
                automatic_promotions=0, repository_writes=0,
                mathematical_execution_credit=0, source_execution_credit=0)


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2, sort_keys=True))

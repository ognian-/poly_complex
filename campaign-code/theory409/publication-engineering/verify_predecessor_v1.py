"""Read-only final408 input check; this creates no new mathematical authority."""
from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[3]
EXPECTED = {
    'theory408-search-current-v2.json': '769e22407d54f1d7415f8d8012dd4607e42863dbb0a2bbf42b8af075f3802a47',
    'theory408-search-manual-v2.md': '15b550405e23c9f985616208baf1e8224d6bb19ab3ce5ab7828d3aaaf207a73f',
    'campaign-code/theory408/root/reviewed-record-receiver-qualifications-v2.json': 'c3ac5f0d0d1c043a34a7f3991a4b06bfc47bc0c415fd7f7ddce2b17dc20b0be0',
    'campaign-code/theory408/root/current-qualification-extension-v1.json': '0155c018f4f0508e10096eadaae7bc184f7d8300c0bbc45f2852582c3508d570',
    'planning/after-theory408/scope-v1.json': '197e74d50b30d83941454053f5ae7f71e786d3829e73d0a94c23d3228a389d4d',
    'campaign-code/theory408/root/successor-test-portfolio-v1.json': '5457a2173ac1ce5efe50e332ec537a2e17fed176d995f79f653362ed94096d3c',
}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def pin(path):
    need(type(path) is str and path and not Path(path).is_absolute() and '..' not in Path(path).parts,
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
    for path, digest in EXPECTED.items():
        need(pin(path)['sha256'] == digest, 'Changed final408 input: ' + path)
    cfg = read('theory408-search-current-v2.json')
    ext = read('campaign-code/theory408/root/current-qualification-extension-v1.json')
    qref = cfg['reviewed_frontier']['current_receiver_qualifications']
    q = checked(qref)
    need(ext['current_qualifications'] == qref and ext['current_configuration'] == pin('theory408-search-current-v2.json')
         and ext['current_manual'] == pin('theory408-search-manual-v2.md'), 'Final extension routing differs')
    previous = checked(ext['previous_qualifications'])
    before = {r['record_id']: r for r in previous['qualifications']}
    after = {r['record_id']: r for r in q['qualifications']}
    need(len(q['qualifications']) == len(after) == len(before) == 26 and set(before) == set(after),
         'Final26 qualification identities differ')
    changed = {key for key in before if before[key] != after[key]}
    need(changed == set(ext['changed_record_ids']) and len(changed) == 8 and ext['added_record_ids'] == [],
         'Final408 amendment identity differs')
    for row in after.values():
        need(row['native_execution'] is False and row['root_adjudicated'] is True
             and type(row['automatic_promotions']) is int and row['automatic_promotions'] == 0,
             'Qualification authority differs')
        for ref in row['evidence']:
            need(pin(ref['path']) == ref, 'Qualification evidence differs')
    for key in ('admission', 'correction'):
        checked(ext[key])
    registry = checked(cfg['checked_source_services']['manifest'])
    need(len(registry['services']) == cfg['checked_source_services']['services'] == 237,
         'Actual checked-service count differs')
    need(cfg['checked_source_services'] == ext['services_unchanged']
         and cfg['runtime_revision'] == ext['native_runtime_unchanged'], 'Extension scope differs')
    scope = read('planning/after-theory408/scope-v1.json')
    portfolio = checked(scope['root_theory408_successor_test_portfolio'])
    need(scope['complete_current_inputs']['portfolio'] == scope['root_theory408_successor_test_portfolio'],
         'Complete current successor role differs')
    expected = dict(bindings=2299, completed_inputs=131, facets=562, parents=63,
                    historical_contexts=5353, active_contexts=5168, completed_contexts=185,
                    literal_source_actions=46, supplemental_sources=71, total_tests=89)
    need(all(type(portfolio['counts'].get(k)) is int and portfolio['counts'][k] == v for k, v in expected.items()),
         'Actual final portfolio count differs')
    return dict(schema='Theory409PredecessorCheck-v1', status='PASS-READ-ONLY',
                configuration=pin('theory408-search-current-v2.json'), manual=pin('theory408-search-manual-v2.md'),
                qualifications=qref, qualification_count=26, services=237, counts=expected,
                successor_portfolio=scope['root_theory408_successor_test_portfolio'],
                automatic_promotions=0, repository_writes=0)


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2, sort_keys=True))

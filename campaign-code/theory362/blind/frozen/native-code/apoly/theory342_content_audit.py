"""Audit actual v2 activation directly, keeping every v1 source pin distinct."""
import gzip
import json
from hashlib import sha256
from autonomous_sequence_validation import verify
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory342_services import DEPENDENCY_PATH, DEPENDENCY_SHA


def read(path):
    return json.loads((ROOT/path).read_text())


if __name__ == '__main__':
    verify(342)
    summary = read('theory342-validation.json')
    full = json.loads(gzip.decompress((ROOT/summary['full_capture']['path']).read_bytes()))
    spec, cfg = read('theory342-publication-spec.json'), read('theory342-current-config.json')
    responses = {r['name']:r['response']['result'] for r in full['CLI']}
    info = responses['info']
    assert info['backend_declared_current'] == cfg['data'] and info['default_execution'] is False
    grammar = responses['grammar']['matches']
    assert any(r['declaration']['output_sort'] == spec['components'][0]['output_sort'] for r in grammar)
    assert all(r['execution_binding_admitted_by_this_command'] is False for r in grammar)
    cid = 'coord-t342-'+spec['coordinates'][0]['slug']
    assert any(r['declaration']['id'] == cid and r['declaration']['values'] == spec['coordinates'][0]['values']
               for r in responses['coordinates']['matches'])
    assert responses['query']['global_coverage']['pins']['atlas_manifest_sha256'] == file_sha(ROOT/cfg['data']['atlas'])
    chart = responses['chart']
    assert chart['driver'] == 'common-atlas-search/v3' and chart['atlas_root'] == file_sha(ROOT/cfg['data']['atlas'])
    assert DEPENDENCY_PATH == 'theory342-runtime-dependencies-v2.json'
    assert file_sha(ROOT/DEPENDENCY_PATH) == DEPENDENCY_SHA
    deps = read(DEPENDENCY_PATH)
    raw = (ROOT/'apoly/theory342_services.py').read_bytes()
    assert raw.count(DEPENDENCY_SHA.encode()) == 1
    assert sha256(raw.replace(DEPENDENCY_SHA.encode(), b'PENDING')).hexdigest() == deps['reviewed_unactivated_service']['sha256']
    sourcepins = []

    def walk(value):
        if type(value) is dict:
            if type(value.get('path')) is str and type(value.get('sha256')) is str:
                path = value['path']
                assert file_sha(ROOT/path) == value['sha256'], path
                sourcepins.append(dict(path=path, sha256=value['sha256']))
            for item in value.values():
                walk(item)
        elif type(value) is list:
            for item in value:
                walk(item)

    for path in spec['corpus_packets']:
        walk(read(path))
    for row in summary['source_pins']:
        assert file_sha(ROOT/row['path']) == row['sha256'], row['path']
    input_audit = read('theory342-compact-input-audit.json')
    assert input_audit['status'] == 'passed'
    for row in input_audit['files_checked']:
        assert file_sha(ROOT/row['path']) == row['sha256'], row['path']
    result = dict(schema='Theory342ContentAudit-v2', status='passed',
                  executed_validation=dict(path='theory342-validation.json', sha256=file_sha(ROOT/'theory342-validation.json')),
                  checker=dict(path='apoly/theory342_content_audit.py', sha256=file_sha(ROOT/'apoly/theory342_content_audit.py')),
                  current_runtime=dict(path=DEPENDENCY_PATH, sha256=DEPENDENCY_SHA),
                  checks=['current info/no execution', 'new grammar/no admitted binding', 'exact coordinate',
                          'query/chart pinned atlas', 'actual v2 sole-digest activation', 'actual corpus source pins',
                          'separate compact review/source audit', 'all unchanged executed inputs including preserved v1'],
                  corpus_pins_rechecked=sourcepins, automatic_promotions=0)
    install('theory342-content-audit.json', json_data(result))
    print('PASS executed v2 content audit', len(sourcepins), flush=True)

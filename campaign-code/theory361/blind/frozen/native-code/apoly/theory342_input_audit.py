"""Audit the separately reviewed compact-input and current v2 dependencies."""
import json
from hashlib import sha256
from theory257_adjudication import ROOT, file_sha, install, json_data


if __name__ == '__main__':
    from theory342_services import DEPENDENCY_PATH, DEPENDENCY_SHA, verify
    assert DEPENDENCY_PATH == 'theory342-runtime-dependencies-v2.json'
    verify()
    review_path = 'theory342-compact-independent-review.json'
    review = json.loads((ROOT/review_path).read_text())
    files, inline = {}, []

    def check_file(path, expected):
        assert file_sha(ROOT/path) == expected, path
        files[path] = expected

    def walk(value):
        if type(value) is list:
            for item in value:
                walk(item)
        elif type(value) is dict:
            if type(value.get('file_sha256_pins')) is dict:
                for path, expected in value['file_sha256_pins'].items():
                    check_file(path, expected)
            if type(value.get('path')) is str and type(value.get('sha256')) is str:
                check_file(value['path'], value['sha256'])
            for field in ('command', 'script', 'output'):
                if type(value.get(field)) is str and type(value.get(field+'_sha256')) is str:
                    expected = value[field+'_sha256']
                    assert sha256(value[field].encode()).hexdigest() == expected, field
                    inline.append(dict(field=field, sha256=expected))
            for key, item in value.items():
                if key != 'file_sha256_pins':
                    walk(item)

    walk(review)
    assert 'apoly/theory342_compact.py' in files
    assert 'tests/test_theory342_compact.py' in files
    deps = json.loads((ROOT/DEPENDENCY_PATH).read_text())
    for row in deps['pins']:
        check_file(row['path'], row['sha256'])
    source_audit = 'theory342-evidence-source-audit-v3.json'
    source = json.loads((ROOT/source_audit).read_text())
    assert source['status'] == 'passed'
    for row in source['files_checked']:
        check_file(row['path'], row['sha256'])
    result = dict(schema='Theory342CompactInputAudit-v1', status='passed',
                  review=dict(path=review_path, sha256=file_sha(ROOT/review_path)),
                  current_runtime=dict(path=DEPENDENCY_PATH, sha256=DEPENDENCY_SHA),
                  original_source_audit=dict(path=source_audit, sha256=file_sha(ROOT/source_audit)),
                  files_checked=[dict(path=p, sha256=d) for p,d in sorted(files.items())],
                  inline_utf8_digests_verified=inline, old_native_source_and_certificates_unchanged=True,
                  registry_limits_unchanged=True, automatic_promotions=0,
                  authority='byte/value audit of separately read review; not theorem proof')
    install('theory342-compact-input-audit.json', json_data(result))
    print('PASS compact input/v2 source audit', len(files), len(inline), flush=True)

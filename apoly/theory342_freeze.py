"""Freeze the explicit lossless-input followup; preserve the failed v1 runtime."""
import json
from theory257_adjudication import ROOT, file_sha, install, json_data


def pin(path):
    return dict(path=path, sha256=file_sha(ROOT/path))


if __name__ == '__main__':
    service = 'apoly/theory342_services.py'
    text = (ROOT/service).read_text()
    assert text.count("DEPENDENCY_SHA='PENDING'") == 1
    assert "DEPENDENCY_PATH = 'theory342-runtime-dependencies-v2.json'" in text
    original = 'theory342-runtime-dependencies.json'
    first = json.loads((ROOT/original).read_text())
    for row in first['pins']:
        assert file_sha(ROOT/row['path']) == row['sha256'], row['path']
    install('theory342-search-manual-snapshot-v2.md', (ROOT/'search-manual.md').read_bytes())
    paths = {r['path'] for r in first['pins']}
    paths.update(('apoly/theory342_compact.py', 'tests/test_theory342_compact.py',
                  'tests/test_theory342_operational.py',
                  'theory342-compact-input.md', 'theory342-runtime-amendment.md',
                  'theory342-compact-independent-review.md', 'theory342-compact-independent-review.json',
                  'apoly/theory342_probe.py', 'apoly/theory342_validate.py',
                  'apoly/theory342_content_audit.py', 'apoly/theory342_freeze.py',
                  'apoly/theory342_input_audit.py'))
    manifest = dict(schema='Theory342RuntimeDependencies-v2', pins=[pin(p) for p in sorted(paths)],
                    inherited_pins='parent interface pin closure verified independently',
                    main_review=pin('theory342-main-integration.md'),
                    reviewed_unactivated_service=pin(service),
                    failed_v1_attempt=pin(original),
                    unchanged_publication=pin('theory342-publication-spec.json'),
                    input_amendment=pin('theory342-runtime-amendment.md'),
                    allowed_activation='sole literal PENDING digest replacement; no other source change',
                    actual_v2_manual_snapshot=pin('theory342-search-manual-snapshot-v2.md'),
                    preserved_v1_manual_snapshot=pin('theory342-search-manual-snapshot.md'),
                    registry_byte_limits_unchanged=True, native_mathematics_unchanged=True,
                    not_a_malicious_code_sandbox=True, automatic_promotions=0)
    path = 'theory342-runtime-dependencies-v2.json'
    install(path, json_data(manifest))
    print(file_sha(ROOT/path), flush=True)

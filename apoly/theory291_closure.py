"""Pin completed Theory291 evidence, without editing earlier manifests."""
import json
import re
import subprocess
from pathlib import Path
from theory257_adjudication import ROOT, install, json_data, file_sha


def build():
    validation = json.loads((ROOT / 'theory291-validation.json').read_text())
    publication = json.loads((ROOT / 'theory291-publication.json').read_text())
    assert validation['automatic_promotions'] == 0
    assert validation['global_benchmark_discharge'] == 0
    assert len(validation['commands']) == 10
    assert validation['atlas_counts'] == publication['global_counts']
    assert validation['configuration_snapshot_matches']
    assert validation['manual_snapshot_matches']
    phase_commit = subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    files = subprocess.check_output(
        ['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'],
        cwd=ROOT).decode().split('\0')

    def selected(p):
        if p == 'theory291-closure.json':
            return False
        if p in {'search-current.json', 'search-manual.md',
                 'global-relation-complex-roadmap.md'}:
            return True
        if any(tag in p for tag in ('theory291', 'Theory291', 't291-')):
            return True
        match = re.fullmatch(r'work-(\d+)\.md', p)
        return bool(match and 39503 <= int(match[1]) <= 39547)

    pins = [{'path': p, 'sha256': file_sha(ROOT / p)}
            for p in sorted(set(files)) if selected(p) and (ROOT / p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md', p['path'])) for p in pins) == 45
    assert sum(p['path'].startswith('evidence/Theory291-') for p in pins) == 45
    for path in ('theory291.md', 'theory291-successor-seed.md',
                 'theory291-validation.json', 'theory291-review-root.json'):
        assert any(p['path'] == path for p in pins), path
    payload = {
        'schema': 'Theory291Closure-v1',
        'baseline_commit': 'ea4475e799e78a4e906df8e032092e1474295438',
        'planning_commit': 'd8577d1bb7a1e75462650aa5a9fe2471c10f05be',
        'validated_publication_commit': phase_commit,
        'work_range': [39503, 39547],
        'evidence_pins': pins,
        'authority': 'main-reviewed scoped results, not automatic promotion',
        'recurring_lanes': {
            'blind_four_client_halo': 'ran before conditioned corpus intake',
            'read_only_corpus_observatory': 'ran; source scopes retained',
            'orthogonal_reopening': 'ran; literal Work2 and ordinary higher layers',
            'independent_reviews': 'four cross-review packets plus main adjudication',
            'trajectory_policy': 'grouped export and readiness evaluation ran',
            'learned_training': 'intentional no-op: independent holdouts/readiness absent',
            'categorical_Kahler': 'compact unchanged receipt',
            'selective_Lean': 'three reusable kernels passed'
        },
        'unchanged_boundaries': [
            'all 15 broad standing benchmark obligations remain open',
            'general Hodge and AC conjectures not solved',
            'ordinary native algebra is not a solid or completed comparison',
            'new algebraic plane is not the old nearby plane W',
            'no automatic atlas-record-to-port binding or bulk-review coverage increment'
        ],
        'automatic_promotions': 0,
        'successor': 'theory291-successor-seed.md',
        'closure_commit': 'commit containing this file; not self-hashed'
    }
    install('theory291-closure.json', json_data(payload))
    print(json.dumps({'pinned_files': len(pins), 'work_records': 45,
                      'validated_publication_commit': phase_commit}))


if __name__ == '__main__':
    build()

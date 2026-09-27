"""Pin completed Theory292 evidence, without editing earlier manifests."""
import json
import re
import subprocess
from pathlib import Path
from theory257_adjudication import ROOT, install, json_data, file_sha


def build():
    validation = json.loads((ROOT / 'theory292-validation.json').read_text())
    publication = json.loads((ROOT / 'theory292-publication.json').read_text())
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
        if p == 'theory292-closure.json':
            return False
        if p in {'search-current.json', 'search-manual.md',
                 'global-relation-complex-roadmap.md'}:
            return True
        if any(tag in p for tag in ('theory292', 'Theory292', 't292-')):
            return True
        match = re.fullmatch(r'work-(\d+)\.md', p)
        return bool(match and 39548 <= int(match[1]) <= 39590)

    pins = [{'path': p, 'sha256': file_sha(ROOT / p)}
            for p in sorted(set(files)) if selected(p) and (ROOT / p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md', p['path'])) for p in pins) == 43
    assert sum(p['path'].startswith('evidence/Theory292-') for p in pins) == 43
    for path in ('theory292.md', 'theory292-successor-seed.md',
                 'theory292-validation.json', 'theory292-review-root.json'):
        assert any(p['path'] == path for p in pins), path
    payload = {
        'schema': 'Theory292Closure-v1',
        'baseline_commit': '396544ed7a16d16c1f3ea611f6314e70f5ce98fa',
        'planning_commit': '925948a9cd06346fbed8bca73676f479030f973b',
        'validated_publication_commit': phase_commit,
        'work_range': [39548, 39590],
        'evidence_pins': pins,
        'authority': 'main-reviewed scoped results, not automatic promotion',
        'recurring_lanes': {
            'blind_four_client_halo': 'ran before conditioned corpus intake',
            'read_only_corpus_observatory': 'ran; source scopes retained',
            'orthogonal_reopening': 'ran; full-bar source challenge exposes nonzero fourth-map residual',
            'independent_reviews': 'four cross-review packets plus main adjudication',
            'trajectory_policy': 'grouped export and readiness evaluation ran',
            'learned_training': 'intentional no-op: independent holdouts/readiness absent',
            'categorical_Kahler': 'compact unchanged receipt',
            'selective_Lean': 'three reusable kernels passed'
        },
        'unchanged_boundaries': [
            'all 15 broad standing benchmark obligations remain open',
            'general Hodge and AC conjectures not solved',
            'ordinary native completion is not a solid comparison or whole-algebra faithfulness',
            'new algebraic plane is not the old nearby plane W',
            'no automatic atlas-record-to-port binding or bulk-review coverage increment'
        ],
        'automatic_promotions': 0,
        'successor': 'theory292-successor-seed.md',
        'closure_commit': 'commit containing this file; not self-hashed'
    }
    install('theory292-closure.json', json_data(payload))
    print(json.dumps({'pinned_files': len(pins), 'work_records': 43,
                      'validated_publication_commit': phase_commit}))


if __name__ == '__main__':
    build()

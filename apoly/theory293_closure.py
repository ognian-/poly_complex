"""Pin completed Theory293 evidence, without editing earlier manifests."""
import json
import re
import subprocess
from pathlib import Path
from theory257_adjudication import ROOT, install, json_data, file_sha


def build():
    validation = json.loads((ROOT / 'theory293-validation.json').read_text())
    publication = json.loads((ROOT / 'theory293-publication.json').read_text())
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
        if p == 'theory293-closure.json':
            return False
        if p in {'search-current.json', 'search-manual.md',
                 'global-relation-complex-roadmap.md'}:
            return True
        if any(tag in p for tag in ('theory293', 'Theory293', 't293-')):
            return True
        match = re.fullmatch(r'work-(\d+)\.md', p)
        return bool(match and 39591 <= int(match[1]) <= 39628)

    pins = [{'path': p, 'sha256': file_sha(ROOT / p)}
            for p in sorted(set(files)) if selected(p) and (ROOT / p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md', p['path'])) for p in pins) == 38
    assert sum(p['path'].startswith('evidence/Theory293-') for p in pins) == 38
    for path in ('theory293.md', 'theory293-successor-seed.md',
                 'theory293-validation.json', 'theory293-review-root.json'):
        assert any(p['path'] == path for p in pins), path
    payload = {
        'schema': 'Theory293Closure-v1',
        'baseline_commit': '1b1ef28e29de58fc6d965c86274361dd31107352',
        'planning_commit': '6728b6db7f9fb69aa387112836f15f913ca21a6b',
        'validated_publication_commit': phase_commit,
        'work_range': [39591, 39628],
        'evidence_pins': pins,
        'authority': 'main-reviewed scoped results, not automatic promotion',
        'recurring_lanes': {
            'blind_four_client_halo': 'ran before conditioned corpus intake',
            'read_only_corpus_observatory': 'ran; source scopes retained',
            'orthogonal_reopening': 'ran; commented-out source separator, actual circulation and higher coherence',
            'independent_reviews': 'five independent review packets plus main adjudication',
            'trajectory_policy': 'grouped export and readiness evaluation ran',
            'learned_training': 'intentional no-op: independent holdouts/readiness absent',
            'categorical_Kahler': 'compact unchanged receipt',
            'selective_Lean': 'three reusable kernels passed'
        },
        'unchanged_boundaries': [
            'all 15 broad standing benchmark obligations remain open',
            'general Hodge and AC conjectures not solved',
            'ordinary native completion is not a solid comparison or whole-algebra faithfulness',
            'special T0 rank4 e-sector is not full/all-fibre Hodge or the old W/E11 map',
            'no automatic atlas-record-to-port binding or bulk-review coverage increment'
        ],
        'automatic_promotions': 0,
        'successor': 'theory293-successor-seed.md',
        'closure_commit': 'commit containing this file; not self-hashed'
    }
    install('theory293-closure.json', json_data(payload))
    print(json.dumps({'pinned_files': len(pins), 'work_records': 38,
                      'validated_publication_commit': phase_commit}))


if __name__ == '__main__':
    build()


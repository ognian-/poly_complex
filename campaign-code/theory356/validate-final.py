"""Campaign-local final audit; do not replay old campaigns as a trust ritual."""
import argparse
from hashlib import sha256
import importlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return {'path': path, 'sha256': sha256((ROOT / path).read_bytes()).hexdigest()}


def check(row):
    assert pin(row['path'])['sha256'] == row['sha256'], row['path']


def validate(n):
    from atlas_delta_adapter import digest_value
    tag = f'theory{n}'
    service = importlib.import_module(tag + '_services')
    service.verify()
    base, pub, spec = (read(tag + suffix) for suffix in
                       ('-baseline.json', '-publication.json', '-publication-spec.json'))
    subprocess.check_call(['git', 'merge-base', '--is-ancestor', base['commit'], 'HEAD'], cwd=ROOT)
    mutable = ('search-current.json', 'search-manual.md', 'global-relation-complex-roadmap.md')
    for row in list(base['current'].values()) + [base[k] for k in ('scope','extended_scope','manual','setup','intake_heads') if k in base]:
        if row['path'] in mutable:
            raw = subprocess.check_output(['git', 'show', base['commit'] + ':' + row['path']], cwd=ROOT)
            assert sha256(raw).hexdigest() == row['sha256']
        else:
            check(row)
    for name in mutable[:2]:
        raw = subprocess.check_output(['git', 'show', base['commit'] + ':' + name], cwd=ROOT)
        assert (ROOT / (tag + '-baseline-' + name)).read_bytes() == raw
        assert (ROOT / name).read_bytes() == (ROOT / (tag + '-' + name)).read_bytes()
    config = read('search-current.json')
    assert config['data'] == pub['current'] and config['backend'] == tag + '_live_search_current'
    check(pub['specification']); check(pub['publisher']); check(spec['main_review'])
    atlas = read(pub['current']['atlas'])
    assert atlas['parent_manifest'] == base['data']['atlas']
    assert atlas['parent_manifest_sha256'] == pin(base['data']['atlas'])['sha256']
    for col, delta in atlas['deltas'].items():
        assert pin(delta['path'])['sha256'] == delta['file_sha256']
        rows = [json.loads(s) for s in (ROOT / delta['path']).read_text().splitlines()]
        assert len(rows) == delta['record_count'] == pub['new_counts'][col]
        counts = atlas['collections'][col]
        assert counts['parent_length'] + counts['delta_length'] == counts['target_length'] == pub['global_counts'][col]
        for i, row in enumerate(rows):
            assert row['collection'] == col and row['ordinal'] == counts['parent_length'] + i
            payload = row['payload']
            assert payload.get('automatic_promotions', 0) == 0
            if 'evidence' in payload: check(payload['evidence'])
    grammar = read(pub['current']['grammar'])
    assert grammar['parent_manifest'] == base['data']['grammar']
    assert grammar['parent_manifest_sha256'] == pin(base['data']['grammar'])['sha256']
    assert pin(grammar['delta_path'])['sha256'] == grammar['delta_sha256']
    grows = [json.loads(s) for s in (ROOT / grammar['delta_path']).read_text().splitlines()]
    assert len(grows) == grammar['delta_length'] == len(spec['schemas'])
    assert grammar['target_length'] == pub['grammar_total']
    for row, schema in zip(grows, spec['schemas']):
        payload = row['payload']
        assert payload['executor'] == schema['executor'] and payload['input_sorts'] == schema['inputs'] and payload['output_sort'] == schema['output']
        assert payload['automatic_promotions'] == 0; check(payload['receipt'])
    coord = read(pub['current']['coordinates'])
    assert coord['parent_manifest'] == pin(base['data']['coordinates'])
    assert coord['target_count'] == pub['coordinate_total'] and coord['new_count'] == len(spec['coordinates'])
    assert pin(coord['jsonl'])['sha256'] == coord['jsonl_sha256']
    rows = [json.loads(s) for s in (ROOT / coord['jsonl']).read_text().splitlines()]
    assert rows == coord['records']
    for row in rows:
        assert row['semantic_hash'] == digest_value({k: v for k, v in row.items() if k != 'semantic_hash'})
        assert row['raw_value_hash'] == digest_value(row['values']) and row['shape_hash'] == digest_value(row['shape'])
        assert row['shape'] == [len(a['labels']) for a in row['axes']] and row['automatic_promotions'] == 0
        check(row['provenance']); check(row['provenance']['adjudication'])
    works = atlas['top_level_overlay']['phase_grouped_work_records']['records']
    assert len(works) == len(spec['works'])
    for work in works:
        check(work); check(work['evidence'])
        evidence = read(work['evidence']['path']); check(evidence['source']); check(evidence['main_review'])
    sources = read(tag + '-source-packet.json')
    actual_sources = sources['problem376_and_receiver_pins']['source_pins']
    for source in actual_sources:
        check(source)
    backlog = read('literature/intake-backlog/theory356/verification-manifest.json')
    for row in backlog['artifacts']: check(row)
    assert read('literature/intake-backlog/theory356/source-byte-validation-receipt.json')['status'] == 'pass'
    review = read(tag + '-independent-review.json')
    assert review['automatic_promotions'] == 0
    probes = read(tag + '-native-probes.json')
    assert probes['inherited_forcing_chart_rejected'] and probes['automatic_promotions'] == 0
    for row in probes['executions']:
        assert row['envelope']['translation']['status'] == 'bound' and row['result']['status'] in ('constructed', 'obstructed') and row['checker_budget'] == 1
    halo, policy = read(tag + '-conditioned-halo.json'), read(tag + '-policy-lane.json')
    assert halo['automatic_promotions'] == policy['automatic_promotions'] == 0
    recipes = read(tag + '-search-recipes.json'); assert recipes['status'] == 'PASS'
    check(read(tag + '-recurrent-lanes-root-binding.json')['runtime_manifest'])
    oldroad = subprocess.check_output(['git', 'show', base['commit'] + ':global-relation-complex-roadmap.md'], cwd=ROOT)
    assert (ROOT / 'global-relation-complex-roadmap.md').read_bytes().startswith(oldroad)
    files = subprocess.check_output(['git', 'status', '--porcelain=v1', '-z', '--untracked-files=all'], cwd=ROOT).split(b'\0')
    sizes = [(s[3:].decode(), (ROOT / s[3:].decode()).stat().st_size) for s in files if s and (ROOT / s[3:].decode()).is_file()]
    assert all(size < 100_000_000 for _, size in sizes)
    out = {'schema': f'Theory{n}FinalValidation-v1', 'status': 'PASS', 'automatic_promotions': 0,
           'baseline_commit': base['commit'], 'runtime_manifest': pin(service.DEPENDENCY_PATH),
           'publication': pub, 'mathematical_tests': read(tag + '-mathematical-tests.json'),
           'independent_review': pin(tag + '-independent-review.json'),
           'native_modes': len(probes['executions']), 'rules': probes['rules'], 'interfaces': probes['interfaces'],
           'sources_verified': len(actual_sources), 'search_recipes': pin(tag + '-search-recipes.json'),
           'current_manual_config_byte_equal': True, 'old_roadmap_exact_prefix': True,
           'all_changed_files_under_100MB': True, 'largest_changed_file': max(sizes, key=lambda v: v[1]) if sizes else None,
           'recurrent_root_binding': pin(tag + '-recurrent-lanes-root-binding.json'),
           'producer': pin(str(Path(__file__).relative_to(ROOT))), 'formal_authority': 'only actual Lean EML/scalar kernels; no full geometry/PDE proof',
           'checkpoint_status': 'validated; semantic commits recorded separately at phase and closure boundaries'}
    path = ROOT / (tag + '-validation.json')
    assert not path.exists(), 'refuse frozen audit replay'
    path.write_text(json.dumps(out, indent=2, sort_keys=True) + '\n')
    print(f'PASS final {n} mathematical, append-only, runtime, source, search and recovery audit')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(); parser.add_argument('theory', type=int)
    validate(parser.parse_args().theory)

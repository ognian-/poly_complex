"""Close the bounded campaign after its validated publication commit."""
import json
import re
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

def read(p):
    return json.loads((ROOT / p).read_text())

def pin(p):
    return {'path': p, 'sha256': file_sha(ROOT / p)}

def close():
    validation = read('theory312-validation.json')
    for field in ('publication', 'mathematics_tests', 'formal', 'policy', 'runtime',
                  'reviewed_source_contacts', 'blind', 'halo_interpretation'):
        expected = validation[field]
        assert expected == pin(expected['path']), field
    for expected in validation['commands'] + validation['independent_reviews']:
        assert expected == pin(expected['path'])
    tests = read('theory312-tests.json')
    counts = []
    for run in tests['runs']:
        assert run['exit_code'] == 0 and run['output'].rstrip().endswith('OK')
        counts.append(int(re.search(r'Ran (\d+) tests?', run['output']).group(1)))
    assert counts == [35, 11], counts
    formal = read('theory312-formal.json')
    assert formal['exit_code'] == 0 and 'sorryAx' not in formal['output']
    publication = read('theory312-publication.json')
    assert (publication['work_addresses'], publication['grammar_added'], publication['coordinates_added']) == (20, 11, 8)
    assert len(validation['commands']) == 7 and len(validation['independent_reviews']) == 3
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    assert subprocess.check_output(['git', 'show', head + ':theory312-validation.json'], cwd=ROOT) == (ROOT / 'theory312-validation.json').read_bytes()
    names = subprocess.check_output(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=ROOT).decode().split('\0')
    def selected(p):
        if not p or p == 'theory312-closure.json' or '__pycache__' in p:
            return False
        if p in ('search-current.json', 'search-manual.md', 'global-relation-complex-roadmap.md'):
            return True
        if any(s in p for s in ('theory312', 'Theory312', 't312-')):
            return True
        m = re.fullmatch(r'work-(\d+)\.md', p)
        return bool(m and 40204 <= int(m[1]) <= 40223)
    pins = [pin(p) for p in sorted(set(names)) if selected(p) and (ROOT / p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md', p['path'])) for p in pins) == 20
    install('theory312-closure.json', json_data({
        'schema': 'Theory312Closure-v1',
        'baseline_commit': 'a8e34abb06b52b73d01df9eea2d00b88af38cc32',
        'planning_commit': 'd8cb5070d', 'mathematics_commit': '274f4af74',
        'validated_publication_commit': head, 'work_range': [40204, 40223],
        'evidence_pins': pins, 'publication': publication,
        'Python_tests': {'campaign': 35, 'common_operator': 11, 'failures': 0, 'skips': 0},
        'Lean_kernels': 3, 'CLI_checks': 7, 'native_positives': 6, 'native_hostiles': 14,
        'discoveries': {
            'native_graph_receiver_rank': 64, 'Tate_surface_support': 16,
            'conditional_rational_Hodge_ranks': [0, 16, 32],
            'covered_algebraicity_projector_rank_unchanged': 10635,
            'remaining_projector_rank_not_Hodge_count': 4072,
            'graph_arithmetic': 'principal equivalence, cup duals, native diagonal/degree-two anti-diagonal recipes',
            'geometric_square': 'integral two-cube compares movement orders',
            'raw_staircase_obstruction': 'both factors, fixed shared nonface boundary, termwise raw adapter only',
            'rank_laws': 'typed interchange; all-arity ideal-kernel descent; strict output retains higher comparison',
            'ternary_obstruction': {'all_relevant_f2_parameters': 12, 'ambiguity_rank': 4, 'augmented_rank': 5},
            'integral_composition': 'two Z/2 stages form nonsplit Z/4; projector denominator4; staged discriminant reduction'} ,
        'recurring_lanes': {
            'blind_halo': 'fresh four-client sentinel before literature; all15 broad gates open',
            'corpus_and_orthogonal': 'pinned read-only mirror, rational enlarged cycles and semialgebraic Thom-cap receiver',
            'independent_review': 'rank/graph, geometric/metric and services/publication',
            'search': 'six frozen predecessor questions,24 source-adjudicated contacts; post-proof constructor probes',
            'trajectory': '20 episodes grouped into4 dependent mathematical families',
            'training': 'readiness closed; no temporal or whole-lineage independent holdout',
            'other_benchmarks': 'categorical Kahler/discrete-Lie unchanged; AC/condensed-perfectoid no changed native input',
            'deferred': 'norm10 and Prym j2048 followups require concrete new input'},
        'authority': 'scoped written proofs, exact computation, independent reconstruction, source premises and selective Lean kept distinct',
        'preserved_format_diagnostics': ['extra blank EOF in pinned blind-halo Markdown and contact-review JSON; no rewrite of frozen evidence'],
        'remaining': ['nondecomposable non-Tate varying/surface cycles',
                      'supplied Thom-cap face/topological comparison and coefficient coherence',
                      'nonminimal Hom-complex obstruction transport',
                      'nested integral extension on coupled spectral receiver',
                      'all15 broad benchmark obligations'],
        'successor': 'theory312-successor-seed.md',
        'authorized_continuation_position': 'one requested campaign; no automatic successor',
        'all_required_bounded_work_complete': True, 'automatic_promotions': 0}))
    print('PASS Theory312 closure', len(pins), 'pins', flush=True)

if __name__ == '__main__':
    close()

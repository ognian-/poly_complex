"""Main-run append-only corpus, grouped trajectories and honest halo receipts."""
from copy import deepcopy
import json
from pathlib import Path
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT, install, json_data, file_sha


def read(p):
    return json.loads((ROOT/p).read_text())


def pin(p):
    return {'path': str(p), 'sha256': file_sha(ROOT/p)}


def source_pins(value):
    if isinstance(value, dict):
        if 'path' in value and 'sha256' in value and 'poly-assist' in str(value['path']):
            path = Path(value['path'])
            if not path.is_absolute():
                path = ROOT/path
            assert file_sha(path) == value['sha256'], str(path)
            yield {'path': str(path.resolve()), 'sha256': value['sha256']}
        for item in value.values():
            yield from source_pins(item)
    elif isinstance(value, list):
        for item in value:
            yield from source_pins(item)


def build():
    receipts = ['theory285-hodge.json', 'theory285-cycles.json',
                'theory285-solid-attempt-001.json', 'theory285-mellin.json',
                'theory285-compression.json']
    sources = {p['path']: p for r in receipts for p in source_pins(read(r))}
    extra = [
        '../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex',
        '../poly-assist/sources/arxiv/2007.13786/source/gauss.tex',
        '../poly-assist/sources/arxiv/2311.07567v2/source/main.tex',
        '../poly-assist/sources/arxiv/2609.21356/source/dsr_defect.tex']
    for path in extra:
        p = (ROOT/path).resolve()
        sources[str(p)] = {'path': str(p), 'sha256': file_sha(p)}
    corpus = {'schema': 'Theory285Corpus-v1', 'source': pin('theory285-corpus.md'),
        'intake': pin('theory285-compression.json'),
        'prefrontier_sentinel': pin('theory285-blind-halo.md'),
        'fresh_agent': True, 'blind_packet_before_corpus': True,
        'mirror_read_only': True, 'source_files': list(sources.values()),
        'receiver_evidence': [pin(p) for p in receipts],
        'authority': 'selected passages and mechanisms, not whole-paper correctness',
        'orthogonal_source': pin('theory285-compression.md'),
        'automatic_promotions': 0}
    install('theory285-corpus.json', json_data(corpus))

    old_path = 'theory284-conditioned-halo.json'
    parent_path = 'halo-deltas/theory284/manifest.json'
    old, parent = read(old_path), read(parent_path)
    updates = {
        'classical-hodge': ('Specified29-component completion has zero projected boundary and rank-two proper/affine comparison; corrected fixed chain has a native integral Bloch primitive.',
            'Original octic target, full unprojected benchmark and flat admissible family remain.', ['hodge', 'cycles']),
        'condensed-perfectoid': ('Actual supplied-linear nonscalar unit and nonzero underlying ideal square.',
            'Supplied-linear ideal square, higher powers and geometric perfectoid realization remain.', ['solid']),
        'discrete-lie': ('Inserted addressed first response recovers arbitrary reduced-word couplings in the fixed F2 operator.',
            'Finite unknown-support queries, varying frames and higher-rank rigidity remain.', ['spectral']),
        'categorical-kahler': ('unchanged', 'All inherited native geometric and response obligations remain.', [])}
    clients = deepcopy(old['clients'])
    for row in clients:
        cid = row['client_id']; spec = read('benchmark-clients/'+cid+'-v31.json')
        assert row['obligations'] == spec['hard_obligations']
        change, debt, lanes = updates[cid]
        row.update(delta=change, receiver_residual_after=debt,
            residual_before=deepcopy(spec['normalized_residuals']),
            residual_after=change, standing_residual_ASTs=deepcopy(spec['normalized_residuals']),
            standing_residual_after=deepcopy(spec['normalized_residuals']),
            frontier_evidence=[pin('theory285-'+s+'.md') for s in lanes],
            route_change_scope='specified receiver only; not standing benchmark completion',
            route_change_class='unchanged' if not lanes else 'scoped proof or residual reduction',
            conditioned_deep_attack=bool(lanes), standing_obligation_ASTs_unchanged=True,
            hard_gate_status='unchanged-open', authority='main-reviewed scoped mathematics')
        if not lanes:
            row['unchanged_receipt'] = {'obligations': digest_value(spec['hard_obligations']),
                'residuals': digest_value(spec['normalized_residuals']), 'new_native_matching_output': False}
    halo = {'schema': 'Theory285ConditionedHalo-v1', 'parent': pin(old_path),
        'baseline': pin('theory285-baseline.json'), 'source': pin('theory285-conditioned-halo.md'),
        'prefrontier': pin('theory285-blind-halo.md'), 'fresh_blind_claim': True,
        'execution_exception': None,
        'clients': clients, 'corpus': pin('theory285-corpus.json'),
        'all_fifteen_hard_gates_remain_open': True, 'hard_obligations_discharged': 0,
        'inherited_scoped_exchange_discharge': old['inherited_scoped_exchange_discharge'],
        'new_scoped_discharge': 'I_e=0 for specified Ydagger and fixed-chain integral cubical primitive, not full benchmark',
        'automatic_promotions': 0}
    install('theory285-conditioned-halo.json', json_data(halo))

    spec = read('theory285-publication-spec.json')
    families = ['hodge', 'cycles', 'solid', 'spectral', 'AC', 'mellin', 'search']
    trajectories = []
    for family in families:
        comp = next(c for c in spec['components'] if c[0] == family)
        actions = [name for name, path in spec['works'] if path == comp[2]]
        steps = []
        for i, action in enumerate(actions):
            state = {'receiver': comp[1], 'completed_prefix': actions[:i+1],
                     'residual': comp[5], 'native_source_binding': False}
            steps.append({'action': action, 'state': state, 'state_hash': digest_value(state),
                          'depends_on': [] if i == 0 else [i-1], 'checker_calls': None})
        trajectories.append({'family': family, 'campaign': 'Theory285', 'steps': steps,
            'proof': pin(comp[2]), 'review': pin(comp[3]),
            'origin': 'manual and scoped sources; search output separately disclosed',
            'terminal': 'bounded one-source gain at higher total cost' if family == 'AC' else ('paid dictionary abstention and source partial' if family == 'search' else 'scoped proof or useful partial'),
            'curated_after_outcomes': True, 'historical_execution_log': False,
            'automatic_promotions': 0})
    policy = {'schema': 'Theory285Policy-v1', 'source': pin('theory285-policy.md'),
        'baseline': pin('theory285-baseline.json'), 'trajectories': trajectories,
        'families': len(families), 'native_service_grouped_with': 'mellin',
        'companions_not_independent': True, 'effective_independent_sample_size': None,
        'independence': 'not established; all repeated fixtures and reviews grouped',
        'training_enabled': False, 'weights_written': False, 'temporal_holdout': False,
        'whole_lineage_holdout': False, 'learned_hostile_abstention': None,
        'equal_checker_learned_gain': None, 'readiness': 'closed',
        'return_conditioning_enabled': False, 'reinforcement_learning_enabled': False,
        'leakage_audit': 'outcome-curated rows: mask verdicts, terminal claims, identifiers and all same-family companions for future training',
        'actual_supplied_probe_events': 1, 'native_source_bindings': 0,
        'search_feedback': pin('theory285-compression.json'),
        'native_probes': pin('theory285-native-probes.json'), 'automatic_promotions': 0}
    install('theory285-policy.json', json_data(policy))
    cards = parent['conditioned_obligation_cards']
    assert len(cards) == 15 and all(c['status'] == 'open' for c in cards)
    for row in clients:
        for obligation in row['obligations']:
            assert any(c['id'] == obligation['id'] and all(c[k] == obligation[k] for k in ('expected_type','discharge_test','status')) for c in cards)
    manifest = {'schema': 'Theory285HaloManifest-v1', 'parent_manifest': pin(parent_path),
        'conditioned_receipt': pin('theory285-conditioned-halo.json'),
        'packets': [pin(p) for p in ('theory285-blind-halo.md', 'theory285-corpus.json','theory285-policy.json')],
        'conditioned_obligation_cards': cards, 'parent_obligation_count': 15,
        'target_obligation_count': 15, 'delta_obligation_count': 0,
        'standing_residual_ASTs_unchanged': True, 'all_cards_open': True,
        'parent_obligation_digest': digest_value(cards), 'target_obligation_digest': digest_value(cards),
        'automatic_promotions': 0}
    install('halo-deltas/theory285/manifest.json', json_data(manifest))
    print(json.dumps({'source_files':len(sources),'families':7,'standing_hard_gates':15,'training':False}))


if __name__ == '__main__':
    build()

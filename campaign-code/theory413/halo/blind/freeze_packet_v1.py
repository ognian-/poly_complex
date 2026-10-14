"""Seal advisory blind results without changing authoritative client state."""
import datetime
import hashlib
import json
from run_sentinel_v1 import ROOT, OUT, BASELINE, pin, write

now = datetime.datetime.now(datetime.timezone.utc).isoformat()
inputs = json.loads((OUT/'input-pins-v1.json').read_text())
assert all(pin(p['path']) == p for p in inputs['pins'])
registry = json.loads((ROOT/'benchmark-clients/manifest.json').read_text())
notes = {
 'classical-hodge': {
   'local_results': 'The retrieved fixed36-divisor catalog has22 exact principal-function relations, actual Eplus Betti/cup data and etale-local conic extensions. These are inherited scoped results, not this sentinel discoveries.',
   'original_receiver_residual': 'Other138 catalog divisors, full312 product relations, arbitrary CH2 and correspondence composition, named full134 cochain/cup/filtered comparison and global transport remain. No retrieved record supplies every standing target.',
   'hypothesis': 'An explicit full-catalog function constructor plus same-object integral filtered comparison would be a typed improvement for the cycle-class gate.',
   'falsifier': 'A function on the36-divisor catalog or a local family cannot be relabelled as arbitrary Chow equivalence or the full original filtered comparison.',
   'reopening_condition': 'A new coefficient-correct CycleClassMap, complete AlgebraicCycleFamily, or FilteredPeriodComparison on the exact original receiver with the standing discharge test.'},
 'categorical-kahler': {
   'local_results': 'Current retrieval exposes conductor curve crossExt and same-rational-Chow torsion twists, a homology-injection dichotomy, and compactly supported local Hamiltonian third-jet routes.',
   'original_receiver_residual': 'Actual fourfold Atiyah/HKR, categorical filtered trace and original Cech-to-physical comparison, complete disk/quilts, determinant comparison and nonlinear naturality remain. Curve crossExt and local jets have different types from the full conjecture receiver.',
   'hypothesis': 'A receiver-preserving Cech/Atiyah-to-physical comparison with its full off-diagonal response would justify a focused attack.',
   'falsifier': 'Substitute same rational Chow character for the full same-object comparison, curve Ext for fourfold Ext, or finite third jets for nonlinear naturality.',
   'reopening_condition': 'A native GeometricMorphism and SameObjectComparison carrying the full response matrix and natural nonlinear moment relation.'},
 'discrete-lie': {
   'local_results': 'Retrieved integral Heisenberg lifts retain determinant and parity guards. Original graph quotients are nonfaithful and the changed t1 contact loop dies in H1. The index7 subgroup sign yields a rank7 induced module but no rank1 extension.',
   'original_receiver_residual': 'An actual equivariant flag/building chain map with induced coefficients, measurable boundary map, panel/opposition coherence and ambient rigidity conclusion remain.',
   'hypothesis': 'An actual flag/building map using the induced rank7 coefficients could connect local arithmetic data to the standing equivariant-chain gate.',
   'falsifier': 'Erase the nonfaithful kernel or stabilizers, treat a contact-loop period as closed H1, extend the subgroup sign to a nonexistent rank1 ambient character, or infer rigidity from finite-apartment data.',
   'reopening_condition': 'A named action-compatible EquivariantChainMap or genuinely global measurable/building morphism satisfying all original lattice and field guards.'},
 'condensed-perfectoid': {
   'local_results': 'Post-crystalline specialization admits finite-perfect solid-W tensor exchange. A distinct original Ainf CM tower has a nonzero ordinary rank2 limit while the limit of its ordinary specializations is zero. Current AS3 six-model exclusion is not an exclusion of the actual curve.',
   'original_receiver_residual': 'The original Ainf derived/solid specialization and R1lim, nonsplit geometric prismatic maps, full filtered Witt/PD totalization, actual AS3 crystal and perfectoid descent remain.',
   'hypothesis': 'Computing the actual derived limit and specialization morphism, including R1lim and Tor, could separate the remaining exchange failure from a guarded positive derived comparison.',
   'falsifier': 'Move the post-specialization finite-perfect W-linear theorem before Ainf specialization, use unrestricted W[1/p] coefficients, or replace the singular original receiver by a smooth CM crystal.',
   'reopening_condition': 'An explicit TensorLimitExchange or PerfectoidRealization with named topology, completeness, descent and coefficient guards on the original receiver.'}}

receipts = {}
for client in registry['clients']:
    cid=client['client_id']; spec=json.loads((ROOT/client['path']).read_text())
    result=json.loads((OUT/(cid+'-stdout-v1.json')).read_text())['result']['reviewed_frontier']
    command=json.loads((OUT/(cid+'-command-v1.json')).read_text())
    assert command['exit_code']==0
    assert result['native_checker_calls']==result['automatic_promotions']==result['atlas_mutations']==0
    receipts[cid] = dict(client_id=cid, spec_version=spec['spec_version'],
        spec_pin=pin(client['path']), embedded_spec_digest=spec['digest'],
        status='unchanged-open-under-blind-bounded-retrieval',
        query=result['query'], limit=4, eligible_records=result['eligible_records'],
        library_records=result['library_records'],
        command=pin(command['stdout']['path'].replace('-stdout-', '-command-')),
        stdout=command['stdout'], stderr=command['stderr'], exit_code=0,
        retrieved_records=[dict(id=x['id'], score=x['score'], exact_address=x['exact_address'],
            record_canonical_sha256=hashlib.sha256(json.dumps(x['record'],sort_keys=True,separators=(',',':')).encode()).hexdigest(),
            authority=x['record'].get('authority_class',x['record'].get('authority')),
            native_composable=x['record'].get('native_composable',False),
            semantic_executable=x['record'].get('semantic_executable',False)) for x in result['matches']],
        hard_gate_receipts=[dict(obligation_id=o['id'],expected_type=o['expected_type'],
            discharge_test=o['discharge_test'],status_before=o['status'],status_after='open',
            hard_discharge=False) for o in spec['hard_obligations']],
        normalized_residuals_before=spec['normalized_residuals'],
        normalized_residuals_after=spec['normalized_residuals'],
        receiver_guards=spec['type_guards'], hostile_controls=spec['hostile_controls'],
        deep_attack_triggered=False, changed_typed_inputs=[],
        automatic_promotions=0, **notes[cid])

commands=[json.loads(p.read_text()) for p in sorted(OUT.glob('*-command-v1.json'))]
assert len(commands)==7 and all(c['exit_code']==0 for c in commands)
gates=[x for r in receipts.values() for x in r['hard_gate_receipts']]
assert len(gates)==15 and len({x['obligation_id'] for x in gates})==15
info=json.loads((OUT/'public-info-stdout-v1.json').read_text())['result']
counts=dict(standing_clients=4,standing_hard_gates=15,hard_gate_discharges=0,
    actual_process_calls=7,public_cli_calls=6,public_info_calls=1,
    public_reviewed_query_calls=5,client_query_calls=4,orthogonal_query_calls=1,
    local_exact_probe_process_calls=1,local_exact_probability_examples=5,
    new_written_separator_families=1,returned_top_k_records=20,
    native_checker_calls=0,separately_callable_service_calls=0,
    corpus_reads=0,model_training_runs=0,automatic_promotions=0)
packet=dict(schema='Theory413BlindBenchmarkAdvisoryPacket-v1',baseline_commit=BASELINE,
    role='fresh-blind-sentinel-and-orthogonal-guard-skeptic',frozen_utc=now,
    authority='advisory; root alone adjudicates',automatic_promotions=0,atlas_mutated=False,
    blindness=dict(corpus_consulted=False,new_campaign_expected_conclusions_read=False,
        prospective_contracts_read=False,source_suggestions_supplied=False,
        allowed_context='Repository protocol, current public manual/configuration, standing specs, and returned already-admitted atlas records; Theory412 blind file keys only.'),
    corpus_consulted=False,new_campaign_expected_conclusions_read=False,
    input_versions=pin((OUT/'input-pins-v1.json').relative_to(ROOT)),
    baseline=dict(search_config=pin('search-current.json'),search_manual=pin('search-manual.md'),
        client_registry=pin('benchmark-clients/manifest.json'),
        current_written_atlas=pin('atlas-deltas/theory412/atlas/manifest.json'),
        current_written_grammar=pin('atlas-deltas/theory412/grammar-manifest.json'),
        backend='theory368_live_search_current',reviewed_records=info['reviewed_frontier']['records'],
        current_qualified_records=len(info['reviewed_frontier']['current_qualified_record_ids']),
        native_composition_extension=info['native_composition_extension']),
    question_freezes=[pin((OUT/'question-freeze-v1.json').relative_to(ROOT))],
    clients=list(receipts),client_receipts=receipts,hard_gates=gates,hard_gates_closed=[],
    counts=counts,operation_counts=counts,
    count_semantics='Six real public CLI processes (one info, five reviewed queries) and one local exact-probe process. Query retrieval executes zero native checkers and binds no receiver. Five finite examples belong to one written separator family, not five independent discoveries.',
    operations=[pin((OUT/(c['operation']+'-command-v1.json')).relative_to(ROOT)) for c in commands],
    orthogonal_surprise=dict(question='Does TV convergence control infinite Shannon entropy or finite digital-law TV?',
        query_receipt=pin((OUT/'orthogonal-entropy-command-v1.json').relative_to(ROOT)),
        exact_probe_receipt=pin((OUT/'orthogonal-entropy-exact-command-v1.json').relative_to(ROOT)),
        proof=pin((OUT/'entropy-separator-proof-v1.md').relative_to(ROOT)),
        conclusion='Fresh changed-receiver separator: Q_n tends to delta0 in TV at1/n while H(Q_n)>=n. Finite digital support is also at TV distance1 from any atomless law. Original GEM/normal-UCP entropy is not decided.',
        original_receiver_residual='Original law entropy/energy or uniform-integrability hypotheses, any digital receiver bridge, and requested completion semantics remain.',
        hypothesis='A guarded entropy adapter needs a dimension, energy-continuity or uniform-integrability producer on the actual receiver.',
        falsifier='Apply any purported unqualified TV-to-entropy bound to the displayed countable-alphabet family.',
        reopening_condition='An actual same-receiver entropy continuity estimate with its proven energy, dimension or uniform-integrability hypotheses.',
        promotion=False,standing_clients_changed=[]),
    operational_boundary='Public reviewed retrieval is callable written-record search, not native composition. No separately callable mathematical service was executed. Exact local arithmetic checks do not give a formal proof or an original-receiver entropy conclusion.',
    conclusion='All four clients received fresh public sentinels. No standing hard gate is discharged, no baseline residual is relabelled as closed, and no deep attack is triggered by lexical retrieval. The orthogonal guard separator is advisory for root adjudication.',
    nonclaims=['No global search completeness from top4 retrieval.','No theorem promotion by source proximity or retrieval score.',
        'No automatic native input or receiver coercion.','No formal Lean proof or original Gamma entropy computation.',
        'No Theory413 frontier assessment before its typed delta exists.'],
    reopening_policy='Reopen only after a typed producer or exact receiver-local obstruction changes one of the recorded operands or guards.')
write('advisory-packet-v1.json',packet)
artifacts=[pin(p.relative_to(ROOT)) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name not in ['seal-v1.json'] and '__pycache__' not in p.parts]
seal=dict(schema='Theory413BlindSealManifest-v1',baseline_commit=BASELINE,frozen_utc=now,
    automatic_promotions=0,corpus_consulted=False,new_campaign_expected_conclusions_read=False,
    packet=pin((OUT/'advisory-packet-v1.json').relative_to(ROOT)),
    input_pins=pin((OUT/'input-pins-v1.json').relative_to(ROOT)),artifacts=artifacts,
    artifact_count=len(artifacts),seal_excludes_self=True,
    meaning='Frozen pre-frontier advisory blind packet with exact query/output/exit records; every public operation was actually executed under unchanged baseline pins.')
write('seal-v1.json',seal)
print(json.dumps(dict(packet=seal['packet'],seal=pin((OUT/'seal-v1.json').relative_to(ROOT)),counts=counts),indent=2))

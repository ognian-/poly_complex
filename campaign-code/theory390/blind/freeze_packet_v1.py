from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent

def read(p):return json.loads((OUT/p).read_text())
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,x):
 p=OUT/name;assert not p.exists(),name;p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
f=read('input-freeze-v1.json');g=read('exact-two-scope-grammar-v1.json');plan=read('query-plan-v1.json');trace=read('execution-trace-v1.json')
assert trace['returncode']==0 and not trace['budget_stop']
assert read('retrieval-hostile-controls-v1.json')['all_rejected']
for old in f['files']:
 actual=pin(ROOT/old['path']); assert all(actual[k]==old[k] for k in ['bytes','sha256']),old['path']
by_scope=[{q['output_sort']:q for q in scope['queries']} for scope in g['results']]
qualifiers={
'classical-hodge':'The retrieved signed polarization retraction, supplied-divisor rational cubic recipe and H1 slope obstruction retain effectivity, prescribed full-cycle span, same-object filtered comparison and descent debt. A rational Betti identity or rank-one signed retraction cannot discharge the full rational-Hodge target.',
'categorical-kahler':'The retrieved finite-moment separator, three-branch local ruled third jets and two-disk energy resonance do not supply the prescribed full off-diagonal response, same-carrier native arrow or natural nonlinear correspondence. Finite jets, completions and resonant disk energies retain their local data and higher/MC obligations.',
'discrete-lie':'The retrieved induced rank7 sign representation, integral Heisenberg contact lifts and nonfaithful graph quotient retain building, boundary, chosen carrier coherence and original H1/cup/metric data debt. A local lattice map or contact-loop period does not supply the named global rigidity receiver.',
'condensed-perfectoid':'The retrieved finite-perfect solid W exchange after crystalline specialization and ordinary Ainf source-limit calculation retain Ainf derived/solid specialization-limit exchange and perfectoid descent debt. Finite perfect coefficient exchange and ordinary inverse limits do not remove topology, derived Tor or effective gluing guards.'}
clients=[]
for c in f['client_contracts']:
 near=read('NEAR-'+c['client_id']+'-query-v1.json')['result']
 obligations=[]
 for ob in c['hard_obligations']:
  typ=ob['expected_type']; a=by_scope[0][typ]; b=by_scope[1][typ]
  assert [r['declaration'] for r in a['returned']]==[r['declaration'] for r in b['returned']]
  residual=next(r for r in c['normalized_residuals'] if r['obligation_id']==ob['id'])
  obligations.append(dict(obligation_id=ob['id'],source_types=c['initial_interfaces'],target_type=typ,
   target_discharge_test=ob['discharge_test'],source_target_guards=c['type_guards'],
   exact_declaration_count=a['total_matches'],declarations=[r['declaration'] for r in a['returned']],
   residual_before=residual,residual_after=residual,
   before_after_residual_sha256=hashlib.sha256(canonical(residual)).hexdigest(),
   blind_result='unchanged-open',hard_gate_discharged=False,
   written_scope_adds_exact_target_declaration=False,
   native_realization_debt='No native receiver-local constructor or discharge certificate was executed by this sentinel.',
   result_ref=pin(OUT/(ob['id']+'-query-v1.json'))))
 receipt=dict(schema='Theory390BlindSentinelDelta-v1',client_id=c['client_id'],spec_version=c['spec_version'],
  specification_digest=c['digest'],baseline_commit=f['baseline_commit'],
  obligation_ids=[o['id'] for o in c['hard_obligations']],obligations=obligations,
  near_match_records=[dict(id=m['id'],statement=m['record']['statement'],guards=m['record']['guards'],
    remaining_operand=m['record'].get('remaining_operand'),native_ports=m['record'].get('native_ports'),
    source_authority=m['record'].get('authority'),sentinel_promotion=False) for m in near['matches']],
  receiver_local_assessment=qualifiers[c['client_id']],forbidden_relaxations=c['forbidden_relaxations'],
  blind_only=True,conditioned_pass_not_run=True,affected_by_theory390_not_assessed=True,
  declared_mathematical_hostile_controls=c['hostile_controls'],mathematical_hostile_controls_executed=False,
  runtime_hostile_controls='Four actual retrieval input rejections; these are not proofs of the mathematical hostile cases.',
  bounded_conclusion='No hard-gate progress demonstrated by this exact-declaration and qualified-written-retrieval sentinel.',
  falsifier='A supplied native constructor plus a receiver-local discharge certificate satisfying this exact client contract invalidates the unchanged-open assessment.',
  reopening=c['reopening_policy'],automatic_promotions=0,hard_discharges=0)
 save(c['client_id']+'-blind-receipt-v1.json',receipt)
 clients.append(dict(client_id=c['client_id'],receipt=pin(OUT/(c['client_id']+'-blind-receipt-v1.json')),
  obligation_count=len(obligations),hard_discharges=0,conclusion='unchanged-open'))
summary=dict(schema='Theory390BlindHaloAdvisory-v1',created_utc=datetime.now(timezone.utc).isoformat(),
 role='fresh blind four-client sentinel',baseline_commit=f['baseline_commit'],
 input_freeze=pin(OUT/'input-freeze-v1.json'),query_plan=pin(OUT/'query-plan-v1.json'),
 execution_trace=pin(OUT/'execution-trace-v1.json'),exact_grammar=pin(OUT/'exact-two-scope-grammar-v1.json'),
 clients=clients,hard_gates=15,hard_discharges=0,automatic_promotions=0,
 prior_outcomes_read=False,frontier_conclusions_read=False,corpus_read=False,
 actual_commands=[['python3','campaign-code/theory390/blind/run_sentinel_v1.py','freeze'],
 ['python3','campaign-code/theory390/blind/run_sentinel_v2.py','freeze'],
 ['python3','campaign-code/theory390/blind/execute_bounded_v1.py']],
 executable_apis=['QualifiedReviewedFrontier.query(question, limit=3): 19 valid queries',
 'QualifiedReviewedFrontier.query: four invalid-input rejection probes',
 'theory253_global_index.grammar_chain: two pinned scopes, 15 exact output-sort filters each'],
 search_bounds=plan['bounds'],native_execution_calls=0,global_Source_initializations=0,
 grammar_counts=[dict(path=s['manifest']['path'],declarations=s['total_declarations']) for s in g['results']],
 exact_matching_declarations_per_scope=8,obligations_with_declaration_matches=6,
 exact_target_strings_reviewed_hits=0,
 lexical_zero_caution='CamelCase type names are queried literally and are not split by this retrieval tokenizer. Their zero hits are not an absence claim; four additional word queries return guarded near matches.',
 reviewed_library_records=1002,near_match_display_limit=3,
 current_native_component='Retained Source 427/439 plus separately dispatched Euler 3/1 is pinned; neither component is initialized or executed by this sentinel.',
 prefreeze_attempts=['pre-freeze-interruption-v1.json','pre-freeze-correction-v1.json'],
 authority='Advisory computational retrieval and declaration inspection; main agent alone adjudicates authoritative changes.',
 negative_scope='Only the frozen grammars, reviewed library, literal query plan and display bounds. No universal nonexistence, exhaustive native reachability or mathematical hard-gate impossibility is asserted.',
 reopening='New exact producer or receiver-local certificate; changed grammar/atlas/qualification/dependency; source theorem matching the named guards. Conditioned comparison belongs after the frontier is published.',
 planned_deep_attacks=0,reason_no_deep_attack='Blind sentinel found historical guarded near matches, without a fresh certified receiver-local producer satisfying a hard-gate contract.')
save('advisory-v1.json',summary)
files=[pin(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='seal-v1.json']
save('seal-v1.json',dict(schema='Theory390BlindFreezeSeal-v1',created_utc=datetime.now(timezone.utc).isoformat(),
 baseline_commit=f['baseline_commit'],files=files,artifact_count=len(files),automatic_promotions=0,
 manifest_digest=hashlib.sha256(canonical(files)).hexdigest(),status='FROZEN-BEFORE-FRONTIER-EXPOSURE'))
print(json.dumps(dict(advisory=pin(OUT/'advisory-v1.json'),seal=pin(OUT/'seal-v1.json'),artifacts=len(files),hard_gates=15,hard_discharges=0),indent=2))

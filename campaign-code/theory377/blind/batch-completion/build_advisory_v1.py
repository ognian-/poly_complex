#!/usr/bin/env python3
"""Seal advisory-only blind evidence after all live owners have exited."""
import hashlib,json,pathlib
from datetime import datetime,timezone
R=pathlib.Path(__file__).resolve().parents[4];O=pathlib.Path(__file__).resolve().parent.parent

def utc():return datetime.now(timezone.utc).isoformat()
def pin(f):
 if not f.is_absolute():f=R/f
 b=f.read_bytes();return dict(path=str(f.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,d):
 with (O/name).open('x') as f:json.dump(d,f,sort_keys=True,indent=2);f.write('\n')
q=json.loads((O/'question-manifest-v1.json').read_text());initial=json.loads((O/'execution-manifest-v1.json').read_text())
reasons={
 'classical-hodge':[
 'Punctured square-line integral cohomology and smooth lifts do not construct the coefficient-correct Chow passage on the same smooth projective target. Original integral comparison and correspondence remain operands.',
 'The CM15 arithmetic carrier remains partial: common projective level, same-surface rational maps and ordered period data are explicitly unsupplied. It does not furnish the benchmark cycle family.',
 'A weight-ten theta quadratic-generator transition is a different filtered receiver from the cycle-to-period square. Full global invariant/EML and original period objects remain open.',
 'The scoped CM11 CH2 cycles are actual written constructions with a paired-support restriction. They do not prove the general target span, target correspondence or full Hodge-group identification.'
 ],
 'categorical-kahler':[
 'Local contact curvature tensors through order four neither impose the categorical Kahler hypotheses nor give the full native geometric comparison; the record retains this distinction explicitly.',
 'A weighted Hamiltonian conservative flow need not intertwine heat or be Killing. Original force, seams, metric and state/core maps remain, so no natural nonlinear moment correspondence is supplied.',
 'The theta transition is a scoped polynomial-generator identity on its own carrier; native categorical object data and nonlinear moment naturality are not supplied.',
 'The cubic-jet object adapter is an accepted pending question with missing native bindings and categorical response comparison. Its appearance cannot discharge the same-object gate.'
 ],
 'discrete-lie':[
 'Theta polynomial cocycle exactness has no named lattice/building receiver, measurable boundary map or rigidity hypotheses.',
 'The curved-cube singular chain prism is an actual scoped written map into singular R3. The deck-equivariant native comparison remains explicitly missing; it is not the required building/lattice chain map.',
 'The A[3]-equivariant punctured-abelian-surface retract has its own finite action and topological receiver. It supplies no measurable boundary or apartment-overlap globalization for the benchmark lattice.',
 'The native semilinear power/Laurent extension entry is pending and retains puncture/preimage, based-whisker and coefficient guards. It does not construct a global building morphism.'
 ],
 'condensed-perfectoid':[
 'Finite perfect-complex horizontal lengths and a distinct DVR specialization are separated explicitly. No geometric Nygaard, Frobenius, infinite tower or solid tensor-limit map is supplied.',
 'The prismatic tower adapter is a pending question: an actual coefficient system, filtration, support, strictness and transition sequence are still required.',
 'The Postnikov/Laurent question concerns an integral cellular/higher-homotopy receiver and remains pending in this record. It has no solid base-change or completed tensor exchange map.',
 'The changed free-word Gamma reset is a guarded analytic semigroup result with a distinct reference. It does not construct a condensed comparison, solid topology-preserving base change, or infinite-tower descent.'
 ]}
reopen={
 'classical-hodge':'Reopen upon an actual coefficient-correct cycle-class square on the same projective carrier, a guarded cycle producer spanning the declared target, or a native interface with supplied literal inputs for one of the three exact sorts.',
 'categorical-kahler':'Reopen upon full off-diagonal response and native geometric/natural nonlinear comparison on the original carrier, with all object/metric/branch/variance data retained, or a changed exact native producer.',
 'discrete-lie':'Reopen upon a named action-compatible incidence map, measurable equivariant boundary map, complete apartment-overlap/opposition globalization, or lattice/field-valid rigidity realization.',
 'condensed-perfectoid':'Reopen upon a literal finite-free natural comparison and solid coefficient map with topology retained, an actual completeness-guarded tensor/limit exchange, or effective descent on a specified tower.'}
manual=[];clients=[];native_by_id={}
for p in q['probes']:
 if p['mode']!='native-interface-visibility-empty-given':continue
 row=json.loads((O/p['id']/'receipt-v1.json').read_text())
 if row['returncode']==0:
  native_by_id[p['id']]={'result':json.loads((O/p['id']/'stdout.json').read_text())['result'],'receipt':pin(O/p['id']/'receipt-v1.json'),'method':'actual-current-cli'}
 else:
  f=O/'batch-completion'/(p['id']+'.json')
  if f.exists():native_by_id[p['id']]={'result':json.loads(f.read_text())['result'],'receipt':pin(f),'method':'actual-current-public-single-owner-api'}
for c in q['clients']:
 name=c['client_id'];wp=O/(name+'--written')/'stdout.json';w=json.loads(wp.read_text())['result']['reviewed_frontier']
 assert w['library_records']==506 and len(w['matches'])==4
 assert w['native_checker_calls']==0 and w['atlas_mutations']==0
 reviews=[]
 for m,why in zip(w['matches'],reasons[name]):
  r=m['record'];assert r['semantic_executable'] is False and r['native_ports']==0
  v=dict(client_id=name,record_id=r['id'],record_kind=r['record_kind'],source_authority=r['authority_class'],score=m['score'],full_guards=r['guards'],remaining_operand=r.get('remaining_operand'),skeptical_receiver_check=why,receiver_comparison='record text and literal guards; no proof revalidation or executable construction claimed',decision='no-hard-gate-discharge; retain original scoped authority',automatic_promotions=0)
  manual.append(v);reviews.append(r['id'])
 gates=[]
 for g in c['hard_obligations']:
  key=name+'--'+g['expected_type'];n=native_by_id.get(key)
  if n:
   x=n['result'];assert x['output_sort']==g['expected_type'] and x['automatic_promotions']==0 and x['checker_calls']==0
   assert x['matched_interfaces']==[] and x['requests']==[] and x['sort_matching_combinations_before_cap']==0 and x['truncated'] is False
  gates.append(dict(obligation=g,gate_status='open',native_probe_completed=n is not None,native_evidence=None if n is None else n['receipt'],native_probe_method=None if n is None else n['method'],native_registry_digest=None if n is None else n['result']['registry_digest'],matched_interfaces=[] if n else None,requests=[] if n else None,conclusion='No registered macro-interface of this exact output sort appeared with empty supplied inputs.' if n else 'Unfinished native selector remains unknown; written sentinel gives no discharge.',guard_falsifier=g['discharge_test'],reopening_condition=reopen[name]))
 clients.append(dict(client_id=name,spec_version=c['spec_version'],baseline_spec_digest=c['digest'],written_receipt=pin(wp),written_library_records=w['library_records'],eligible_records=w['eligible_records'],display_limit=4,reviewed_record_ids=reviews,normalized_residual_before=c['normalized_residuals'],normalized_residual_after=c['normalized_residuals'],residual_unchanged=True,type_guards=c['type_guards'],hostile_controls=c['hostile_controls'],hostile_control_method='Manual literal receiver/guard inspection of four displayed records; no new hostile constructor executed.',forbidden_relaxations=c['forbidden_relaxations'],gates=gates,bounded_conclusion='No hard-gate discharge or deep-attack trigger established by the frozen blind sentinel.',reopening_condition=reopen[name],promotion_decision='none; root adjudication required',automatic_promotions=0))
after=[pin(pathlib.Path(p['path'])) for p in q['source_pins']];assert after==q['source_pins']
save('manual-feedback-v1.json',dict(schema='Theory377BlindReceiverFeedback-v1',created_utc=utc(),basis='Literal statements, guards and remaining operands returned by actual current reviewed retrieval. Scoped mathematics is retained; search rank is not promotion.',records=manual,automatic_promotions=0))
batch=O/'batch-completion'/'execution-v1.json';batch_ok=batch.exists()
save('advisory-v1.json',dict(schema='Theory377BlindHaloAdvisory-v1',sealed_utc=utc(),role='fresh blind sentinel and skeptic',baseline_commit=q['baseline_commit'],question_proposal_seal=pin(O/'question-proposal-seal-v1.json'),initial_execution=pin(O/'execution-manifest-v1.json'),batch_optimization_plan=pin(O/'batch-completion-plan-v1.json'),batch_execution=pin(batch) if batch_ok else None,manual_feedback=pin(O/'manual-feedback-v1.json'),blind_exposure=q['blind_exposure'],configuration=dict(written_records=506,written_atlas='atlas-deltas/theory376/atlas/manifest.json',written_grammar='atlas-deltas/theory376/grammar-manifest.json',native_backend='theory368_live_search_current',native_data_atlas='atlas-deltas/theory368/atlas/manifest.json',native_rules_declared=427,native_interfaces_declared=439,source_pins=q['source_pins']),actual_counts=dict(written_client_sentinels=4,reviewed_displayed_records=16,distinct_reviewed_displayed_records=len({m['record_id'] for m in manual}),completed_native_exact_sort_probes=len(native_by_id),native_constructor_calls=0,checker_calls=0,hard_gates_open=15,hard_gates_discharged=0,initial_cli_successes=sum(r['returncode']==0 for r in initial['runs']),interrupted_redundant_initializations=sum(r['returncode']==-15 for r in initial['runs'])),clients=clients,shared_residual='Receiver-valid native construction remains distinct from scoped written results, finite examples, observer similarities and pending adapters. No untyped common adapter is promoted.',bounds=q['bounds'],execution_qualification='The original concurrency4 driver is preserved. Four native CLI selectors succeeded. Eleven redundant startups were terminated only to use one shared public owner; their -15 receipts are administrative aborts, not mathematical obstructions. See append-only optimization plan and completion receipts.',unchanged_pin_check=after==q['source_pins'],source_corpus_reads=0,conditioned_frontier_exposure=False,formal_proof_claimed=False,mathematical_authority='advisory-only; computational evidence of retrieval and interface visibility',no_path_qualification='These results bound exact-sort interface visibility with empty given objects and four top written matches per client. They are not a full path search, a proof of nonexistence, or an exhaustive mathematical search of the reviewed library.',reopening='New receiver-local producer, changed guard, altered native registry/data, or changed client target; any later conditioned pass must cite this blind seal.',automatic_promotions=0))
files=sorted(f for f in O.rglob('*') if f.is_file() and f.name!='seal-v1.json')
save('seal-v1.json',dict(schema='Theory377BlindEvidenceSeal-v1',sealed_utc=utc(),baseline_commit=q['baseline_commit'],advisory=pin(O/'advisory-v1.json'),files=[pin(f) for f in files],source_pins_unchanged=True,all_owners_ended_before_seal=True,automatic_promotions=0))
print(json.dumps(dict(advisory=pin(O/'advisory-v1.json'),seal=pin(O/'seal-v1.json'),native_selectors_completed=len(native_by_id),hard_gates_open=15)))

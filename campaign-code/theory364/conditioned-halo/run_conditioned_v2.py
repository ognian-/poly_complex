"""Actual-current364 gated conditioned sentinel; advisory and root-only admission."""
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import importlib, json, subprocess, sys, time
ROOT=Path(__file__).resolve().parents[3]
OWNER=Path(__file__).resolve().parent
OUT=OWNER/'active-v2'
HALO=ROOT/'halo-deltas/theory364'
sys.path.insert(0,str(ROOT/'apoly'))

def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(x):return sha256(canonical(x).encode()).hexdigest()
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):
 p=Path(p)
 if p.exists():raise ValueError('append-only output exists: '+str(p))
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,sort_keys=True,indent=2,allow_nan=False)+'\n');return pin(p)

SCOPE={
 'classical-hodge':dict(reason='Actual named-X Chow matrix units, supplied graph/Hodge tensor compiler, H9 rational Hermite comparison and all-S integral singular-chain lifts enrich that receiver. Exact named standing target maps remain missing.',
  class_='nearby-receiver-evidence-strengthened; standing-hard-gates-unchanged',
  guards=['Q-valued Hodge class versus Q coefficients of generally K-defined CM cycles','actual isotypic j0 CM type and supplied target coefficients; no distinct KS/cubic329/octic adapter','actual balanced tensor slots and graded correspondence signs','H9 acting on actual Y versus full G81 acting on X','rational Hermite averaging versus integral/Z_(3)/char3 comparison','all-S abstract singular-chain lifts versus actual native84 inverse and T vertex strata','effectivity, integral saturation, physical marking and filtered comparison remain separate'],
  falsifiers=['K-defined CM graph operator claimed defined over Q','raw averaged projector claimed idempotent','fullG81 action claimed to lift to the same Y','abstract all-S lift promoted to native84 inverse or global algebraicity'],
  reopen=['Supply the independently certified selected standing target and actual correspondence with coefficient/CM/grading guards','Supply executable same-receiver cycle-class and filtered-period comparison']),
 'categorical-kahler':dict(reason='Orientation-line pairing, normal Araki decay and admitted-history local prisms preserve their own receivers. No off-diagonal response, same categorical object comparison, native categorical arrow or nonlinear moment map is supplied.',
  class_='digest-preserving-no-change',
  guards=['scalar paired orientation blocks versus noncommuting coefficients','input r+2 to output r precision','same categorical carrier and naturality/variance still required','actual admitted history versus initialized reachability','selected local compensated prism versus simultaneous all-box routing','force chosen from flow versus unforced/prescribed-force theorem'],
  falsifiers=['density/Nambu terminology treated as categorical moment map','local singular prism promoted to native categorical surgery','determinant1 promoted to Euclidean isometry'],
  reopen=['Supply a same-carrier off-diagonal response with receiver-valid coefficient/grading/naturality','Supply native geometric arrow and nonlinear moment correspondence']),
 'discrete-lie':dict(reason='The genuine cellular third attachment, full integral Heisenberg resolution and retained nonflat derived H3 sharpen the actual algebraic/higher-graph receiver. The changed graph receiver supplies no original cubical or building/measurable-boundary/rigidity adapter.',
  class_='nearby-receiver-evidence-strengthened; standing-hard-gates-unchanged',
  guards=['actual third attaching cell versus Fox identities alone','untruncated Z[Heis] and central z conventions','Z-free bounded PBW module does not imply group-ring flatness','derived higher homology retained','changed 41/54 graph receiver versus original324/486/85 cubical receiver','same building/boundary, every action, incidence/opposition and local-field/lattice hypotheses retained'],
  falsifiers=['Fox2 identity claimed to supply third cell','Z-free or group-faithful module claimed R-flat','changed higher graph promoted to original building/arithmeticity map'],
  reopen=['Supply original-receiver higher attachment and coefficient-correct equivariant chain comparison','Supply native boundary/building globalization with stabilizers, all actions and overlap/opposition guards']),
 'condensed-perfectoid':dict(reason='Arbitrary normal von Neumann ancillas extend the actual original-clock Araki domain; GEM completion and nonflat integral modules are separate receivers. No solid finite-free comparison, completed tensor/base-change, perfectoid tower or effective descent map is supplied.',
  class_='digest-preserving-no-change',
  guards=['normal spatial UCP state and same omega E_R reference','finite initial Araki D for informative bound; infinite D only trivial extended inequality','singular nonnormal states excluded','normal-vN ancillary domain versus named solid/condensed coefficient and completed tensor','ordinary Z-freeness does not grant derived flatness or topology','literal perfectoid tower/site/untilt/place and effective gluing still missing'],
  falsifiers=['normal ancillary extension treated as completed solid tensor-limit exchange','finite GEM truncation treated as effective perfectoid descent','ordinary integral module treated as solid generator'],
  reopen=['Supply comparison on the exact solid finite-free generating class with named source hypotheses','Supply topology-preserving completed base-change/limit equivalence and effective descent on the named perfectoid tower'])}

def main():
 announced=read('search-current.json')
 if not announced['backend'].startswith('theory364_live_search_current'):raise ValueError('actual root current364 activation required')
 if (ROOT/'search-current.json').read_bytes()!=(ROOT/'theory364-search-current-v1.json').read_bytes():raise ValueError('current configuration alias drift')
 if (ROOT/'search-manual.md').read_bytes()!=(ROOT/'theory364-search-manual-v1.md').read_bytes():raise ValueError('current manual alias drift')
 for path in ['theory364-publication.json','theory364-publication-spec.json','theory364-main-integration.md','theory364-commitment-adjudication-v1.json']:
  if not(ROOT/path).is_file():raise ValueError('root publication required: '+path)
 blind_manifest=read('campaign-code/theory364/blind/freeze-manifest.json')
 if not blind_manifest['blind_stage_complete']:raise ValueError('blind stage not sealed')
 blind_dir='campaign-code/theory364/blind/attempt-v2/'
 blind_inventory=read(blind_dir+'raw/native-inventory.json')
 blind_clients={c['client_id']:c for c in read(blind_dir+'sentinels.json')['clients']}
 blind_declarations=read(blind_dir+'raw/declaration-only-signatures.json')['matches']
 registry=read('benchmark-clients/manifest.json');clients=[read(r['path'])for r in registry['clients']]
 operator=importlib.import_module(Path(announced['entrypoint']).stem)
 backend=importlib.import_module(announced['backend'])
 if getattr(backend,'EXTENSION_SHA','PENDING')=='PENDING':raise ValueError('sealed current364 extension required')
 config,config_ref=operator.cli.load_config(ROOT/'search-current.json')
 frontier_paths=['theory364-main-integration.md','theory364-publication.json','theory364-publication-spec.json','theory364-commitment-adjudication-v1.json',
  'campaign-code/theory364/geometry/manifest-v2.json','campaign-code/theory364/rdic-density/manifest-v2.json','campaign-code/theory364/work2-fold/manifest-v1.json',
  'campaign-code/theory364/blind/freeze-manifest.json','benchmark-clients/manifest.json','search-current.json','search-manual.md',
  announced['entrypoint'],'apoly/'+announced['backend']+'.py',*config['data'].values(),*[r['path']for r in registry['clients']]]
 for key in ['source_context_manifest','retained_question_context']:
  if key in announced:frontier_paths.append(announced[key])
 inputs=[pin(p)for p in sorted(set(frontier_paths))]
 for p in ['search-current.json','search-manual.md']:
  target=OUT/'frozen'/p
  if target.exists():raise ValueError('frozen alias already exists')
  target.write_bytes((ROOT/p).read_bytes())
 started=datetime.now(timezone.utc).isoformat()
 opening=write(OUT/'opening-freeze.json',dict(schema='Theory364ConditionedOpeningFreeze-v1',baseline_commit=blind_manifest['baseline_commit'],
  observed_commit=subprocess.run(['git','rev-parse','HEAD'],cwd=ROOT,capture_output=True,text=True,check=True).stdout.strip(),
  backend=config['backend'],configuration=config_ref,inputs=inputs,role='fresh all-four conditioned sentinel',
  bounds=dict(target_sorts=19,hard_gates=15,global_targets=4,interface_limit_per_sort=64,grammar_limit_per_sort=16,given_objects=0,use_catalogue=False,source_queries=0,native_checker_calls=0,positive_replays=0),
  started_utc=started,automatic_promotions=0))
 print('Actual activated current364 conditioned initialization begins.',flush=True)
 t0=time.monotonic();live=backend.AtlasObjectBoundSearch(given=[],use_catalogue=False,config=config['data'])
 try:
  live.verify()
  from theory261_search import ObjectRegistry,_callable_id
  from theory253_global_index import grammar_chain
  rules=[dict(name=r.name,input_sorts=list(r.inputs),output_sort=r.output,contract_id=r.contract_id,receiver_callable_identity=_callable_id(r.fn))for r in live.native._rules.values()]
  interfaces=[dict(name=s.name,input_sorts=list(s.input_types),output_sort=s.output_type,templates=list(s.templates),question_patterns=list(s.question_patterns))for s in live.native._interfaces.values()]
  inventory=dict(rules=rules,interfaces=interfaces,rule_count=len(rules),interface_count=len(interfaces),raw_sorts=sorted(live.native.registry.raw_types),rules_digest=live.native._rules_digest,registry_digest=live.native.registry.digest)
  comparisons={k:inventory[k]==blind_inventory[k]for k in inventory}
  inventory_ref=write(OUT/'raw/native-inventory.json',dict(**inventory,blind_comparison=comparisons,all_inherited_signatures_and_callable_identities_unchanged=all(comparisons.values()),automatic_promotions=0))
  rows,handles=grammar_chain(ROOT,config['data']['grammar'])
  grammar_ref=write(OUT/'raw/grammar-pins.json',dict(manifest=pin(config['data']['grammar']),declaration_count=len(rows),declarations_semantic_sha256=digest(rows),sources={h.source:h.source_sha256 for h in handles.values()},automatic_promotions=0))
  reachable=set()
  while True:
   new={r['output_sort']for r in rules if set(r['input_sorts'])<=reachable}
   if new<=reachable:break
   reachable|=new
  closure=write(OUT/'raw/empty-input-signature-closure.json',dict(seed_sorts=[],reachable_sorts=sorted(reachable),scope='Least exact registered-signature closure; no inferred raw inputs',native_checker_calls=0,automatic_promotions=0))
  delta_rows=[r for r in rows if '/theory364/' in handles[r['id']].source]
  affected_sorts={r['output_sort']for r in delta_rows if r.get('output_sort')}
  seed_sorts=set(affected_sorts)
  while True:
   additional={r['output_sort']for r in rules if set(r['input_sorts'])&affected_sorts}
   if additional<=affected_sorts:break
   affected_sorts|=additional
  affected_clients={}
  for c in clients:
   watched=set(c['initial_interfaces'])|{o['expected_type']for o in c['hard_obligations']}|{c['target_interface']}
   affected_clients[c['client_id']]=sorted(watched&affected_sorts)
  dependency_ref=write(OUT/'raw/affected-dependency-closure.json',dict(schema='Theory364ConditionedDependencyClosure-v1',
   delta_declaration_ids=[r['id']for r in delta_rows],seed_written_output_sorts=sorted(seed_sorts),native_signature_dependency_closure=sorted(affected_sorts),
   exact_client_sort_intersections=affected_clients,scope='Native signature dependency overlay seeded by new written declarations; declarations are research nodes, never supplied raw operands',
   nearby_mathematical_scope_clients=['classical-hodge','discrete-lie'],native_execution_claimed=False,automatic_promotions=0))
  results=[];candidates=[]
  print('Actual current inventory ready in '+str(round(time.monotonic()-t0,3))+' seconds.',flush=True)
  for client in clients:
   cid=client['client_id'];old=blind_clients[cid];spec_path=next(r['path']for r in registry['clients']if r['client_id']==cid)
   guards=digest(client['type_guards']);residual=digest(client['normalized_residuals'])
   if pin(spec_path)!=old['spec_ref']or guards!=old['guards_sha256']or residual!=old['residual_before_sha256']:raise ValueError('standing client guard/spec changed: '+cid)
   selected=[(o['id'],o['expected_type'],'hard-gate')for o in client['hard_obligations']]+[(cid+':global-target',client['target_interface'],'global-target')]
   current=[]
   for oid,sort,kind in selected:
    discovery=live.interfaces(sort,limit=64);matching=[r for r in rules if r['output_sort']==sort]
    declared=[dict(declaration=r,source=asdict(handles[r['id']]))for r in rows if r.get('output_sort')==sort]
    before={r['declaration']['id']for r in blind_declarations if r['obligation_id']==oid}
    newids=[r['declaration']['id']for r in declared if r['declaration']['id']not in before]
    raw=write(OUT/'raw'/(oid.replace(':','--')+'.json'),dict(schema='Theory364ConditionedExactOutputReceipt-v1',client_id=cid,obligation_id=oid,kind=kind,output_sort=sort,backend=config['backend'],given=[],use_catalogue=False,
     interface_discovery=discovery,matching_native_rules=matching,grammar=dict(matches=declared[:16],matched_before_cap=len(declared),all_matched_ids=[r['declaration']['id']for r in declared],new_ids=newids,executable_binding_admitted=False),
     signature_reachability=dict(closure=closure,target_reachable=sort in reachable),guards_sha256=guards,residuals_sha256=residual,checker_calls=0,automatic_promotions=0))
    result=dict(obligation_id=oid,kind=kind,output_sort=sort,native_rule_count=len(matching),native_interface_count=len(discovery['matched_interfaces']),supplied_request_count=len(discovery['requests']),grammar_count=len(declared),new_grammar_match_ids=newids,reachable_from_empty_input=sort in reachable,receipt=raw)
    current.append(result);results.append(result)
   candidates.append(dict(client_id=cid,spec_version=client['spec_version'],spec_ref=pin(spec_path),baseline_digest=client['digest'],blind=pin('campaign-code/theory364/blind/freeze-manifest.json'),guards_sha256=guards,residual_before_sha256=residual,residual_after_sha256=residual,
    results=current,typed_native_producer_trigger=any(r['native_rule_count']or r['native_interface_count']for r in current),new_declaration_trigger=any(r['new_grammar_match_ids']for r in current),reopening_condition=client['reopening_policy']))
   print('Conditioned '+cid+': '+str(len(current))+' exact targets captured.',flush=True)
  try:ObjectRegistry([dict(id='source-card-encoding-hostile',type='SourceCard',value=dict(authority='source-scoped'))],extra_raw_types=live.native.registry.raw_types)
  except ValueError as e:hostile=write(OUT/'raw/source-card-hostile.json',dict(status='rejected',reason=str(e),scope='Exact synthetic sort-control only',native_checker_calls=0,automatic_promotions=0))
  else:raise ValueError('SourceCard unexpectedly admitted as native raw type')
  live.verify()
  for r in inputs:
   if pin(r['path'])!=r:raise ValueError('conditioned input changed: '+r['path'])
  pins=write(OUT/'raw/backend-pins.json',dict(pins=dict(live._pins),count=len(live._pins),verified_by_actual_backend=True,automatic_promotions=0))
  run=dict(schema='Theory364ConditionedHaloRun-v1',campaign='Theory364',opening=opening,backend=config['backend'],configuration=config_ref,started_utc=started,completed_utc=datetime.now(timezone.utc).isoformat(),
   inventory=inventory_ref,grammar=grammar_ref,backend_pins=pins,source_card_hostile=hostile,source_materialized=live.source_materialized,eager_source_materialized_before_native_scan=True,
   all_inherited_signatures_and_callable_identities_unchanged=all(comparisons.values()),all_target_exact_producers_absent=all(r['native_rule_count']==r['native_interface_count']==0 for r in results),
   all_targets_unreachable_from_empty_input=all(not r['reachable_from_empty_input']for r in results),new_exact_standing_output_declarations=sum(len(r['new_grammar_match_ids'])for r in results),
   client_candidates=write(OUT/'client-candidates.json',dict(clients=candidates,automatic_promotions=0)),exact_output_receipts=[r['receipt']for r in results],
   affected_dependency_closure=dependency_ref,
   bounds=dict(rules=len(rules),interfaces=len(interfaces),grammar_declarations=len(rows),targets=len(results),hard_gates=sum(r['kind']=='hard-gate'for r in results),global_targets=sum(r['kind']=='global-target'for r in results),given_objects=0,use_catalogue=False,source_queries=0,native_checker_calls=0,positive_constructor_replays=0),
   mathematical_authority='advisory exact computational sentinel; root-only receiver-local admission',automatic_promotions=0,authoritative_edits=[])
  if len(candidates)!=4 or len(results)!=19 or run['bounds']['hard_gates']!=15 or run['bounds']['global_targets']!=4:raise ValueError('actual client/target coverage differs from required sentinel')
  write(OUT/'run-manifest.json',run)
 finally:live.close()
 write(OUT/'backend-closed-v1.json',dict(schema='Theory364ConditionedBackendClosed-v1',status='PASS',run=pin(OUT/'run-manifest.json'),backend=config['backend'],closed_successfully=True,source_queries=0,native_constructor_calls=0,automatic_promotions=0))
 print('Backend closed; current364 conditioned exact scan complete.',flush=True)

if __name__=='__main__':main()

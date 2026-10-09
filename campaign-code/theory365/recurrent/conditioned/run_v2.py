"""Conditioned actual-current5 native-slice sentinel; Source stays unopened."""
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import importlib, json, subprocess, sys

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent/'active-v2'
sys.path.insert(0,str(ROOT/'apoly'))


def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(v):return sha256(canon(v).encode()).hexdigest()
def read(p):return json.loads((ROOT/p).read_text())
def ref(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(n,v):
 p=OUT/n
 if p.exists():raise ValueError('append-only output exists: '+str(p))
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2,sort_keys=True,allow_nan=False)+'\n');return ref(p)
def need(v,s):
 if not v:raise ValueError(s)


def main():
 announced=read('search-current.json')
 need(announced['backend']=='theory365_live_search_current','root actual current5 activation required')
 need((ROOT/'search-current.json').read_bytes()==(ROOT/'theory365-search-current-v1.json').read_bytes(),'current configuration alias drift')
 need((ROOT/'search-manual.md').read_bytes()==(ROOT/'theory365-search-manual-v1.md').read_bytes(),'current manual alias drift')
 need(read('theory365-publication.json')['automatic_promotions']==0,'root publication boundary')
 need(read('theory365-runtime-dependencies.json')['root_review_accepted']is True,'actual reviewed new arithmetic ports required')
 blind_manifest=read('campaign-code/theory365/blind/freeze-manifest.json');need(blind_manifest['blind_stage_complete'],'sealed blind packet required')
 blind_inventory=read('campaign-code/theory365/blind/raw/native-inventory.json')
 old_clients={c['client_id']:c for c in read('campaign-code/theory365/blind/sentinels.json')['clients']}
 old_declarations=read('campaign-code/theory365/blind/raw/declaration-only-signatures.json')['matches']
 registry=read('benchmark-clients/manifest.json');clients=[read(r['path'])for r in registry['clients']]
 operator=importlib.import_module(Path(announced['entrypoint']).stem)
 config,config_ref=operator.cli.load_config(ROOT/'search-current.json')
 frontier_paths=['search-current.json','search-manual.md','theory365-runtime-dependencies.json',
  'theory365-publication.json','theory365-publication-spec.json','theory365-main-integration.md',
  'campaign-code/theory365/blind/freeze-manifest.json','benchmark-clients/manifest.json',
  'apoly/theory365_interfaces.py','apoly/theory365_ports.py','apoly/theory365_services.py',
  announced['entrypoint'],'apoly/'+announced['backend']+'.py',*config['data'].values(),*[r['path']for r in registry['clients']]]
 for key in ('source_context_manifest','retained_question_context'):
  if key in announced:frontier_paths.append(announced[key])
 frozen=[ref(p)for p in sorted(set(frontier_paths))]
 opening=write('opening-freeze-v1.json',dict(schema='Theory365ConditionedNativeOpening-v1',
  baseline_commit=blind_manifest['baseline_commit'],observed_commit=subprocess.run(['git','rev-parse','HEAD'],cwd=ROOT,capture_output=True,text=True,check=True).stdout.strip(),
  started_utc=datetime.now(timezone.utc).isoformat(),role='fresh all-four conditioned sentinel with new arithmetic-port encoding attacker',
  configuration=config_ref,frontier_inputs=frozen,native_only=True,source_backend_instances=0,source_queries=0,
  bounds=dict(target_sorts=19,hard_gates=15,global_targets=4,interface_limit_per_sort=64,grammar_limit_per_sort=16,
    given_objects=0,use_catalogue=False,target_checker_calls=0,new_port_encoding_hostiles=3,checker_budget_per_hostile=1),automatic_promotions=0))
 print('Actual current5 native-only conditioned sentinel begins; Source uninitialized.',flush=True)
 from theory365_interfaces import engine
 from theory269_search import discover
 from theory261_search import ObjectRegistry,_callable_id
 from theory253_global_index import grammar_chain
 native=engine([]);native._verify()
 rules=[dict(name=r.name,input_sorts=list(r.inputs),output_sort=r.output,contract_id=r.contract_id,receiver_callable_identity=_callable_id(r.fn))for r in native._rules.values()]
 interfaces=[dict(name=s.name,input_sorts=list(s.input_types),output_sort=s.output_type,templates=list(s.templates),question_patterns=list(s.question_patterns))for s in native._interfaces.values()]
 need(len(rules)==423 and len(interfaces)==435,'root-authorized actual423/435 inventory required')
 old_rules={r['name']:r for r in blind_inventory['rules']};new_rules={r['name']:r for r in rules}
 old_interfaces={r['name']:r for r in blind_inventory['interfaces']};new_interfaces={r['name']:r for r in interfaces}
 inherited_rules={name:new_rules.get(name)==r for name,r in old_rules.items()}
 inherited_interfaces={name:new_interfaces.get(name)==r for name,r in old_interfaces.items()}
 added_rules=[r for name,r in new_rules.items()if name not in old_rules]
 added_interfaces=[r for name,r in new_interfaces.items()if name not in old_interfaces]
 need(len(added_rules)==len(added_interfaces)==3,'sole reviewed three arithmetic additions required')
 inventory=write('raw/native-inventory-v1.json',dict(schema='Theory365ConditionedNativeInventory-v1',rules=rules,interfaces=interfaces,
  rule_count=len(rules),interface_count=len(interfaces),raw_sorts=sorted(native.registry.raw_types),rules_digest=native._rules_digest,
  registry_digest=native.registry.digest,native_pins=dict(native._pins),rules_semantic_sha256=digest(rules),interfaces_semantic_sha256=digest(interfaces),
  inherited_rules_unchanged=inherited_rules,inherited_interfaces_unchanged=inherited_interfaces,
  all_inherited_signatures_unchanged=all(inherited_rules.values())and all(inherited_interfaces.values()),
  added_rules=added_rules,added_interfaces=added_interfaces,source_backend_instances=0,automatic_promotions=0))
 validated=[]
 for path,expected in sorted(native._pins.items()):
  actual=ref(path);need(actual['sha256']==expected,'changed native pin '+path)
  validated.append(dict(actual,external=not (ROOT/path).resolve().is_relative_to(ROOT)))
 pins=write('raw/backend-pins-v1.json',dict(schema='Theory365ConditionedNativePins-v1',validated=validated,
  hash_verification_only=True,semantic_external_source_reads=0,source_backend_instances=0,automatic_promotions=0))
 rows,handles=grammar_chain(ROOT,config['data']['grammar'])
 delta_rows=[r for r in rows if '/theory365/'in handles[r['id']].source]
 grammar=write('raw/grammar-pins-v1.json',dict(schema='Theory365ConditionedGrammarPins-v1',manifest=ref(config['data']['grammar']),
  declaration_count=len(rows),declarations_semantic_sha256=digest(rows),sources={h.source:h.source_sha256 for h in handles.values()},
  new365_declaration_ids=[r['id']for r in delta_rows],automatic_promotions=0))
 reachable=set()
 while True:
  extra={r['output_sort']for r in rules if set(r['input_sorts'])<=reachable}
  if extra<=reachable:break
  reachable|=extra
 closure=write('raw/empty-input-signature-closure-v1.json',dict(seed_sorts=[],reachable_sorts=sorted(reachable),
  scope='Exact registered signatures; payload guards can only reject. No raw input is inferred.',automatic_promotions=0))
 affected={r['output_sort']for r in added_rules}|{r['output_sort']for r in delta_rows if r.get('output_sort')}
 seed=set(affected)
 while True:
  extra={r['output_sort']for r in rules if set(r['input_sorts'])&affected}
  if extra<=affected:break
  affected|=extra
 affected_clients={c['client_id']:sorted(affected&(set(c['initial_interfaces'])|{c['target_interface']}|{o['expected_type']for o in c['hard_obligations']}))for c in clients}
 dependency=write('raw/affected-dependency-closure-v1.json',dict(schema='Theory365ConditionedDependencyClosure-v1',
  new_native_output_sorts=[r['output_sort']for r in added_rules],written_delta_output_sorts=sorted(seed),native_signature_dependency_closure=sorted(affected),
  exact_client_sort_intersections=affected_clients,scope='New written declarations are research nodes, never supplied raw operands.',automatic_promotions=0))
 outputs=[];sentinels=[]
 for c in clients:
  cid=c['client_id'];old=old_clients[cid];spec=ref(next(r['path']for r in registry['clients']if r['client_id']==cid))
  guards=digest(c['type_guards']);residual=digest(c['normalized_residuals'])
  need(spec==old['spec_ref']and guards==old['guards_sha256']and residual==old['residual_before_sha256'],'standing client guard/spec drift '+cid)
  selected=[(o['id'],o['expected_type'],'hard-gate')for o in c['hard_obligations']]+[(cid+':global-target',c['target_interface'],'global-target')]
  current=[]
  for oid,sort,kind in selected:
   discovery=discover(native,sort,64);matching=[r for r in rules if r['output_sort']==sort]
   declarations=[dict(declaration=r,source=asdict(handles[r['id']]))for r in rows if r.get('output_sort')==sort]
   oldids={r['declaration']['id']for r in old_declarations if r['obligation_id']==oid}
   newids=[r['declaration']['id']for r in declarations if r['declaration']['id']not in oldids]
   raw=write('raw/'+oid.replace(':','--')+'.json',dict(schema='Theory365ConditionedExactTarget-v1',client_id=cid,obligation_id=oid,
    output_sort=sort,kind=kind,backend=config['backend'],given=[],use_catalogue=False,interface_discovery=discovery,
    matching_native_rules=matching,grammar=dict(matches=declarations[:16],match_count=len(declarations),all_match_ids=[r['declaration']['id']for r in declarations],
     new_ids=newids,current_binding_admitted=False),signature_reachability=dict(target_reachable=sort in reachable,closure=closure),
    guards_sha256=guards,residuals_sha256=residual,target_checker_calls=0,automatic_promotions=0))
   row=dict(obligation_id=oid,kind=kind,output_sort=sort,native_rule_count=len(matching),native_interface_count=len(discovery['matched_interfaces']),
     supplied_request_count=len(discovery['requests']),grammar_count=len(declarations),new_grammar_match_ids=newids,reachable_from_empty_input=sort in reachable,receipt=raw)
   current.append(row);outputs.append(row)
  trigger=bool(affected_clients[cid])or any(r['native_rule_count']or r['native_interface_count']or r['new_grammar_match_ids']for r in current)
  sentinels.append(dict(schema='SentinelDelta-v1',client_id=cid,spec_version=c['spec_version'],spec_ref=spec,baseline_digest=c['digest'],
    guards_sha256=guards,residual_before_sha256=residual,residual_after_sha256=residual,changed_typed_inputs=affected_clients[cid],
    blind_results=old['blind_results'],conditioned_results=current,typed_deep_trigger=trigger,
    change_class='typed-trigger-review-required'if trigger else'digest-preserving-no-change',
    bounded_conclusion='Exact producer candidate requires root receiver-local review.'if trigger else'No hard-gate route enabled in the new423/435 native inventory with empty raw inputs and frozen standing guards.',
    reopening_condition=c['reopening_policy'],automatic_promotions=0))
  print('Conditioned '+cid+': '+str(len(current))+' exact target receipts.',flush=True)
 hostiles=[]
 for row in added_interfaces:
  need(len(row['input_sorts'])==1,'new port literal unary signature')
  supplied=[dict(id='conditioned-card-'+row['name'],type=row['input_sorts'][0],value=dict(schema='SourceCard',authority='source-scoped',source_card_cast=True))]
  attacker=engine(supplied)
  goal=dict(output_type=row['output_sort'],alternatives=[dict(rule=row['name'],inputs=[dict(object=supplied[0]['id'])])],accepted_statuses=['constructed','obstructed'],label='new arithmetic encoding hostile')
  plan=attacker.plan(goal,max_steps=1,max_nodes=1,max_candidates=1)
  result=attacker.execute(plan,goal=goal,reviewer='Fresh365 conditioned encoding attacker',
    evidence='One synthetic relabeled source-card payload on changed365 arithmetic port; no source theorem.',checker_budget=1)
  need(result['checker_calls']==1 and result['certificate']is None and result['attempts'][0]['status']=='rejected','new arithmetic card-cast must reject')
  hostiles.append(dict(interface=row['name'],supplied=supplied,goal=goal,plan=plan,result=result,checker_budget=1,
    scope='One synthetic malformed card payload per new port; no universal payload classification',automatic_promotions=0))
 hostile=write('raw/new-arithmetic-source-card-hostiles-v1.json',dict(schema='Theory365ConditionedNewPortHostiles-v1',cases=hostiles,actual_checker_calls=3,
   native_constructor_calls=3,source_backend_instances=0,automatic_promotions=0))
 try:ObjectRegistry([dict(id='source-card',type='SourceCard',value=dict(authority='source-scoped'))],extra_raw_types=native.registry.raw_types)
 except ValueError as e:registry_hostile=write('raw/source-card-sort-hostile-v1.json',dict(status='rejected',reason=str(e),checker_calls=0,automatic_promotions=0))
 else:raise ValueError('SourceCard admitted as native raw sort')
 native._verify()
 for p in frozen:need(ref(p['path'])==p,'frozen frontier input drift '+p['path'])
 need(len(sentinels)==4 and len(outputs)==19 and sum(r['kind']=='hard-gate'for r in outputs)==15,'incomplete standing sentinel coverage')
 clients_ref=write('sentinels-v1.json',dict(schema='Theory365ConditionedAllFourSentinels-v1',clients=sentinels,automatic_promotions=0))
 run=write('run-manifest-v1.json',dict(schema='Theory365ConditionedNativeHaloRun-v1',status='PASS',opening=opening,backend=config['backend'],configuration=config_ref,
  completed_utc=datetime.now(timezone.utc).isoformat(),inventory=inventory,grammar=grammar,backend_pins=pins,empty_input_closure=closure,
  dependency_closure=dependency,sentinels=clients_ref,target_outputs=outputs,new_arithmetic_hostiles=hostile,source_card_sort_hostile=registry_hostile,
  actual_native_rules=423,actual_native_interfaces=435,inherited_rule_count=len(old_rules),inherited_interface_count=len(old_interfaces),
  all_inherited_signatures_unchanged=all(inherited_rules.values())and all(inherited_interfaces.values()),
  all_exact_target_producers_absent=all(r['native_rule_count']==r['native_interface_count']==0 for r in outputs),
  all_targets_unreachable_from_empty_input=all(not r['reachable_from_empty_input']for r in outputs),
  typed_deep_trigger_clients=[r['client_id']for r in sentinels if r['typed_deep_trigger']],
  bounds=dict(targets=19,hard_gates=15,global_targets=4,given_objects=0,use_catalogue=False,source_backend_instances=0,source_queries=0,
    target_checker_calls=0,hostile_checker_calls=3,native_constructor_calls=3,positive_constructor_replays=0),
  authority='fresh bounded native-slice computational advisory; no Source runtime/impossibility/benchmark-discharge claim',automatic_promotions=0,atlas_mutated=False))
 print(canon(run),flush=True)


if __name__=='__main__':main()

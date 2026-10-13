#!/usr/bin/env python3
"""Read the generated inventory, check exact conservation, and seal this owned packet."""
import collections
import hashlib
import json
from pathlib import Path

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
def load(path): return json.loads((ROOT/path).read_text())
def pin(path):
 b=(ROOT/path).read_bytes()
 return {'path':str(path),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def write(name,obj): (OUT/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False,sort_keys=True)+'\n')
def local(name):return str((OUT/name).relative_to(ROOT))
checks=[]
def check(value,label):
 if not value:raise ValueError(label)
 checks.append(label)
A=load(local('routing-advisory-v1.json'))
I=load(local('routing-inventory-v1.json'))
S=load(local('source-obligations-v1.json'))
D=load(local('discovery-consumers-v1.json'))
V=load(local('validation-v1.json'))
P=load(A['portfolio']['path'])
C=load(A['current_coverage']['path'])
H=load(A['historical_ownership']['path'])
F=load(A['literal_and_supplemental_sources']['path'])
L=load(A['local_debt_lifecycle']['path'])
Q=load(A['complete_scope']['path'])
R=load(A['selected_records']['path'])
for name,obj in [('routing',A),('inventory',I),('sources',S),('discoveries',D),('validation',V)]:
 check(obj['root_adjudicated'] is False and obj['automatic_promotions']==0,'advisory-only:'+name)
for key in ['portfolio','current_coverage','historical_ownership','literal_and_supplemental_sources','complete_scope','selected_records','local_debt_lifecycle']:
 check(pin(A[key]['path'])==A[key],'current pin:'+key)
owners={}
for field,count in [('test_ordinals',74),('literal_source_action_ordinals',46),('supplemental_source_ids',20),('binding_pairs',2290)]:
 values=[tuple(x)if isinstance(x,list)else x for lane in A['lanes'].values()for x in lane[field]]
 check(len(values)==len(set(values))==count,'unique complete ownership:'+field)
 owners[field]={tuple(x)if isinstance(x,list)else x:name for name,lane in A['lanes'].items()for x in lane[field]}
check(set(owners['test_ordinals'])==set(range(1,75)),'exact1..74 test ordinals')
check(set(owners['literal_source_action_ordinals'])==set(range(46)),'exact0..45 literal ordinals')
check(set(owners['supplemental_source_ids'])=={x['id']for x in F['additional_source_followups']},'exact20 source identities')
check(set(owners['binding_pairs'])=={(x['commitment_id'],x['facet_id'])for x in C['rows']},'exact2290 binding identities')
for lane,old in H['lanes'].items():
 for field in ['test_ordinals','literal_source_action_ordinals','supplemental_source_ids','binding_pairs']:
  check(all(owners[field][tuple(x)if isinstance(x,list)else x]==lane for x in old[field]),'old owner preserved:'+lane+':'+field)
check(owners['test_ordinals'][74]=='root-cantor','new74 root-cantor')
check(owners['supplemental_source_ids']['oai290-modular-spectral-localization']=='root-cantor','OAI290 root-cantor')
check(owners['supplemental_source_ids']['artebani-sarti-2008-order3-fixed-lattice']=='geometry','Artebani-Sarti geometry')
check(len(I['tests'])==len(P['tests'])==len(R['records'])==74,'all74 exact test/record rows')
for row,test,record in zip(I['tests'],P['tests'],R['records']):
 check(row['id']==test['id'] and row['ordinal']==test['ordinal'],'test identity:'+str(test['ordinal']))
 check(row['current_guards']==test['current_qualified_guards'] and row['current_exact_residuals']==test['current_exact_residuals'],'current guards/residuals:'+str(test['ordinal']))
 ref=row['full_new395_result_ref'];check(ref['manifest']==A['selected_records'] and int(ref['json_pointer'].split('/')[-1])+1==test['ordinal'],'qualified selected record:'+str(test['ordinal']))
 for field in ['source_crosslinks','supplement_crosslinks']:
  check(all(x['primary_owner']!=row['primary_owner']for x in row[field]),'true co-consumer:'+str(test['ordinal'])+':'+field)
registered={x for t in P['tests']for x in t['missing_registered_producer']['registered_commitment_ids']}
parents={q['commitment_id']for q in Q['questions']}
no_direct={r['commitment_id']for r in I['parents_not_directly_registered_by_tests']}
check(len(parents)==63 and len(no_direct)==7 and no_direct==parents-registered,'all63 parents and exact7 missing-direct parents')
check('t356-source-filtration'in registered,'new74 source-filtration direct registration')
check(all(r['current_pass_required'] and not r['inventory_is_substantive_attempt'] and r['status']=='pending'for r in I['parents']),'all63 substantive passes remain mandatory')
check(len(L['completed_bindings'])==94 and len({r['facet_id']for r in C['rows']})==556 and C['historical_contexts']==5307,'94 completed inputs/556 facets/5307 contexts conserved')
for d in D['discoveries']:
 actual=[t['ordinal']for t in P['tests']if any(q['id']==d['id']for q in t.get('additional_discovery_questions',[]))]
 check(d['consumer_test_ordinals']==actual,'exact discovery consumers:'+d['id'])
 check(d['consumer_lanes']==sorted({owners['test_ordinals'][n]for n in actual}),'exact discovery consumer lanes:'+d['id'])
check(len(D['discoveries'])==4,'all four accepted discovery handoffs')
check(len(S['literal_source_actions'])==46 and len(S['additional_sources'])==20,'source inventory complete')
check(all(x['primary_owner']==owners['literal_source_action_ordinals'][x['source_action_ordinal']]for x in S['literal_source_actions']),'literal primary owners match')
check(all(x['primary_owner']==owners['supplemental_source_ids'][x['id']]for x in S['additional_sources']),'supplement primary owners match')
for x in S['literal_source_actions']:
 expected=sorted(set(F['source_actions'][x['source_action_ordinal']]['candidate_successor_test_ordinals'])|{t['ordinal']for t in P['tests']if x['source_action_ordinal']in t['source_action_ordinals']})
 check(x['current_test_ordinals']==expected,'literal all explicit co-consumers:'+str(x['source_action_ordinal']))
check(V['all_output_full_record_references_resolved'] and V['all5307_context_occurrences_matched_to_exact_pairs'],'builder full-reference and context audit')
write('separate-validation-v1.json',{'schema':'Theory396SeparateInventoryValidation-v1','status':'PASS-ADVISORY','root_adjudicated':False,'automatic_promotions':0,'checks':checks,'counts':{'tests':74,'literal_source_actions':46,'supplements':20,'bindings':2290,'parents':63,'facets':556,'contexts':5307,'completed_inputs':94,'parents_without_direct_test':7},'validation_kind':'Separate exact reconstruction by the same advisory inventory agent; not an independent mathematical reconstruction or campaign attempt.'})
lines=['# Theory 396 advisory scope inventory','',
'Baseline: `70ebc7bde2de8a7aacf0ea66dffbcc302c32c838`, the captured actual clean and pushed Theory 395 predecessor. This packet is engineering inventory only: `root_adjudicated=false`, `automatic_promotions=0`, and zero research, new-paper or implementation credit. Root must review ownership before adopting it.','',
'The current portfolio contains **74 tests, 46 literal source actions, 20 supplements, 2,290 active binding pairs, 63 parent questions, 556 active facets, 5,307 historical contexts and 94 completed exact input pairs**. The scope top-level 73/18 figures are inherited opening metadata; the pinned complete current inputs and successor portfolio control. Full records, literal wording and corrected guards are retained by verified file pins and JSON pointers. Large predecessor history is not copied.','',
'| Lane | Tests | Literal actions | Supplements | Active bindings |','|---|---:|---:|---:|---:|']
for lane,x in A['lanes'].items():lines.append(f"| {lane} | {len(x['test_ordinals'])} | {len(x['literal_source_action_ordinals'])} | {len(x['supplemental_source_ids'])} | {x['binding_count']} |")
lines+=['','All 73 existing test owners and all binding, literal-source and existing supplement owners are preserved. Test 74 and OAI290 go to root-cantor; Artebani–Sarti goes to geometry. `source-obligations-v1.json` records literal registered consumers separately from current co-consumers, including new74/Farsi/Pearson–Bellissard/AF links and the proposed OAI290-to74 trace comparison. Source13 retains integral-history ownership and the separately qualified analytic consumer; source23 retains integral-history ownership and the root trajectory-policy consumer. No shared association creates duplicate effort or experiment credit.','',
'`discovery-consumers-v1.json` routes all four accepted discoveries with exact portfolio consumer lists: actual AF and shifted Mellin to root-cantor; Rees/Haar nearby cycles to geometry; original secondary relative periods to integral-history. Each listed co-consumer retains its own original receiver guards.','',
'Current qualifications are retained verbatim for all 74 tests. In particular, the new actual AF input retains labelled A/B embeddings, mixed finite centers, the coefficient4 correction, chosen-order commutation versus changed-order obstruction, PF state versus Hilbert trace, and missing original geometric/core maps. The current source-action addenda and root selected records govern source20, source13, HPL/cup, full nearby-cycle and K3 marking obligations. The inventory performs no new source application.','',
'All 63 parents require a new substantive receiver pass. The seven without direct test registration remain explicitly assigned below. Test 74 now directly registers source filtration, reducing this count from the previous eight without closing any question. A scoped test or source application does not by itself discharge the parent or all its bindings.','']
for p in I['parents_not_directly_registered_by_tests']:
 lines.extend([f"- **{p['commitment_id']}** — {p['primary_owner']}; {p['binding_count']} active bindings; watched tests {', '.join(map(str,p['watched_current_test_ordinals']))}. {p['precise_current_input_and_missing_comparison']}"])
lines+=['','For every parent, the required pass is a new construction, source-mechanism implementation/investigation or prospective probe against the full original completion predicate and changed producers. A blocked pass must name a registered producer and exact missing input. Prior395 passes and this routing do not count. All partial, blocked and broader parent questions remain pending.','',
'Run `python campaign-code/theory396/scope-inventory/build_inventory_v1.py` to reconstruct the inventory, then `python campaign-code/theory396/scope-inventory/finish_inventory_v1.py` for a separate exact conservation check and seal. The first pass verifies all63 original question hashes, current full-record references, original source metadata, test-to-binding links and every historical context occurrence. The second reconstructs ownership and consumer sets directly from current inputs. These checks establish record consistency only.','',
'Campaign lanes remain obligations for the root campaign: fresh blind benchmark pass before conditioned literature work, fresh corpus readers using the read-only mirror, protected paper-to-execution allocation of at least25%, and verifier-constrained trajectory-policy evaluation. None is executed or credited by this engineering packet.','']
(OUT/'producer-watches-v1.md').write_text('\n'.join(lines))
artifacts=[pin(local(name))for name in ['build_inventory_v1.py','finish_inventory_v1.py','producer-watches-v1.md','routing-advisory-v1.json','routing-inventory-v1.json','source-obligations-v1.json','discovery-consumers-v1.json','validation-v1.json','separate-validation-v1.json']]
write('advisory-packet-v1.json',{'schema':'Theory396ScopeInventoryAdvisory-v1','status':'PASS-ADVISORY','root_adjudicated':False,'root_adoption_required':True,'automatic_promotions':0,'baseline_commit':A['baseline_commit'],'authority':'advisory-only','artifacts':artifacts,'counts':{'tests':74,'literal_sources':46,'supplemental_sources':20,'active_bindings':2290,'parents':63,'facets':556,'historical_contexts':5307,'completed_inputs':94,'parents_without_direct_tests':7,'accepted_discovery_consumer_groups':4},'material_findings':['Current74/20 successor counts control; frozen scope top-level73/18 is inherited opening metadata.','All73 old test owners and all2290 exact binding owners are preserved.','New74 directly registers source filtration; all seven remaining parents without direct tests retain substantive-pass obligations.','New74/OAI290 assigned root-cantor and Artebani-Sarti geometry, with explicit exact consumers.','All four accepted discoveries have exact consumer lists; association/ownership is not execution or research.','Full original questions, guards, bindings, source identities and historical contexts are retained through validated pins and references.'],'mathematical_research_completed':False,'new_paper_reads':0,'source_reading_or_implementation_credit':0})
write('seal-v1.json',{'schema':'Theory396ScopeInventorySeal-v1','authority':'advisory-only','root_adjudicated':False,'root_adoption_required':True,'automatic_promotions':0,'files':artifacts+[pin(local('advisory-packet-v1.json'))],'mathematical_attempt_or_promotion':False,'no_commit_or_push':True,'only_owned_directory_written':True})
print(json.dumps({'status':'PASS-ADVISORY-SEALED','separate_checks':len(checks),'files_sealed':len(artifacts)+1,'total_sealed_bytes':sum(x['bytes']for x in artifacts)+pin(local('advisory-packet-v1.json'))['bytes']}))

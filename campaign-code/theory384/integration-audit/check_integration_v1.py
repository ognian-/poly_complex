"""Independent serialization/provenance audit; does not execute mathematics."""
from pathlib import Path
import gzip, hashlib, json
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory384/'; O=D+'integration-audit/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
checks=[]
def check(name,condition,details=None):
 checks.append(dict(name=name,pass_=bool(condition),details=details))
selected=read(D+'root/selected-records-input-v1.json'); rs=selected['records']; byid={r['id']:r for r in rs}
coverage=read(D+'root/complete-receiver-coverage-v1.json'); rows=coverage['rows']; pair=lambda r:(r['commitment_id'],r['facet_id']); bypair={pair(r):r for r in rows}
draft=read(D+'continuity-integration/normalized-binding-coverage-draft-v1.json.gz'); oldpairs={pair(r):r for r in draft['rows']}
assembly=read(D+'root/record-assembly-input-v2.json'); coordinates=read(D+'root/coordinate-specs-v1.json')
admission=read(D+'root/scoped-math-admission-v1.json'); registry=read('atlas-deltas/theory384/checked-source-services-v1.json'); predecessor=read(registry['previous_registry']['path'])
check('32 unique selected clauses',len(rs)==len(byid)==32)
check('2298 unique binding identities preserved',len(rows)==len(bypair)==2298 and set(bypair)==set(oldpairs))
check('63 parents / 557 facets represented',len({r['commitment_id']for r in rows})==63 and len({r['facet_id']for r in rows})==557)
inventory=read(D+'continuity-prep/generated/operative-inventory-v1.json')
completed=read(D+'root/local-debt-lifecycle-v1.json')['completed_bindings']
excluded=[r for r in inventory['incidences'] if not r['operative_assignment_required']]
active_contexts=set(i for r in rows for i in r['all_context_indices'])
completed_contexts=set(i for r in excluded for i in r['context_indices'])
check('5307 contexts preserved as5221 operative plus86 historical completed',len(active_contexts)==5221 and len(completed_contexts)==86 and not(active_contexts&completed_contexts) and active_contexts|completed_contexts==set(range(5307)) and {pair(r)for r in excluded}=={pair(r)for r in completed} and all(r['all_context_indices']==oldpairs[pair(r)]['all_context_indices'] for r in rows))
check('all primary literal/family residual objects preserved',all(r['primary_advisory_remaining_operand']==oldpairs[pair(r)]['current_residual'] for r in rows))
check('all literal inventory and context pins preserved',all(all(r[k]==oldpairs[pair(r)][k] for k in ['inventory_ref','inventory_index','context_index_document','primary_binding_pass','primary_facet_pass']) for r in rows))
check('no whole binding or parent closure',all(r['facet_closed'] is False and r['broader_parent_closed'] is False and r['automatic_promotions']==0 for r in rows) and all(r['full_parent_closed'] is False and r['automatic_promotions']==0 and r['root_adjudicated'] for r in rs))
reviews={lane:read(D+'review-'+lane+'/review-v1.json') for lane in ['geometry','integral','analytic','prismatic']}
reviewrows={q.get('id',q.get('record_id')):(lane,q) for lane,d in reviews.items() for q in d['records']}
check('selected identity set matches four reviews',set(byid)==set(reviewrows))
qual_fail=[]
for rid,(lane,q) in reviewrows.items():
 qual=q.get('qualification',q.get('mandatory_qualification'))
 # Root strengthens/replaces the obsolete pending-review wording on its derived source.
 if rid=='t384-CM-Nygaard-derived-Witt-comparison-failure':
  ok='Root has read and admits' in ' '.join(byid[rid]['guards'])
 else:ok=qual in byid[rid]['guards']
 if not ok:qual_fail.append(rid)
check('all independent mandatory record qualifications incorporated',not qual_fail,qual_fail)
aqs={q['family_id']:q for q in read(D+'review-analytic/coverage-family-qualifications-v1.json')['families']}
additions=read(D+'review-analytic/binding-source-qualifications-v1.json')['qualifications']
add_fail=[]
for q in additions:
 r=bypair[pair(q)]; old=oldpairs[pair(q)]
 if not(q['mandatory_qualification'] in r['authoritative_application_qualification'] and r['current_residual']==aqs[q['family_id']]['retained_residual'] and r['primary_advisory_remaining_operand']==old['current_residual']):add_fail.append(pair(q))
check('all 165 source6/source39 additions preserve family and literal residuals',len(additions)==165 and not add_fail,dict(failures=add_fail,action6=sum(q['retained_source_action_ordinal']==6 for q in additions),action39=sum(q['retained_source_action_ordinal']==39 for q in additions)))
check('all root coverage overrides are additive',all(q.get('additive_only') and 'remaining_operand' not in q for q in admission['coverage_overrides']))
for index in [16,17,18,28]:
 anchors=rs[index].get('source_anchors',[])
 check('record %s has both actual source376 anchors'%index,all(any(a.get('start_line')==s and a.get('end_line')==e and a['path'].endswith('/build/main.tex') and a['sha256']=='ad372d6f3f97733fa3d6d57df4298319e0979ac2ea51516e13579035458e24f2' for a in anchors) for s,e in [(145,285),(654,760)]))
check('obsolete geometry pending-review residual repaired','review pending' not in rs[1]['remaining_operand'] and 'Cartier/opposite-left' in rs[1]['remaining_operand'])
check('weight10 explicitly declared lattice scope','300-column' in rs[14]['statement'] and 'enlarged degree-three model' in ' '.join(rs[14]['guards']))
check('spin geometric interval retained','0<l<1' in ' '.join(rs[4]['guards']))
check('refined2g-s / effective5g distinction retained','effectivity remains pending' in ' '.join(rs[6]['guards']) and 'actual effective divisor of class 5g' in ' '.join(rs[6]['guards']))
check('K3 graph and E512 complex remain conditional','conditional on the actual marked graph' in ' '.join(rs[9]['guards']) and 'controlled-complex theorem is not imported' in ' '.join(rs[9]['guards']) and 'Ext2 bound' in rs[9]['remaining_operand'])
check('prismatic field, odd shift and action twist retained','C=C3' in rs[29]['statement'] and 'Restore both nonzero degree positions' in ' '.join(rs[29]['guards']) and 'compatible continuous G_K-action' in ' '.join(rs[30]['guards']) and 'fG_g=q_g^r G_gf' in ' '.join(rs[30]['guards']))
cnorm=[r for r in rows if 'chosen cyclic C17 subgroup' in ' '.join(r['authoritative_application_qualification'])]
check('C17 versus full Artin-Schreier norm separated',len(cnorm)==9 and all('17^4' in ' '.join(r['authoritative_application_qualification']) and 'Neither gives an integral averaging projector' in ' '.join(r['authoritative_application_qualification']) for r in cnorm))
check('nine work groups cover each32 clause exactly once',len(assembly['work_groups'])==9 and sorted(i for g in assembly['work_groups']for i in g['record_ids'])==sorted(byid))
check('28 conservative families, not2298 independent experiments',len(set(assembly['families'].values()))==28 and set(assembly['families'])==set(byid) and all(r['independent_experiment_per_binding'] is False for r in rows))
check('32 coordinate records uniquely linked',len(coordinates['coordinates'])==32 and {r[1]for r in coordinates['coordinates']}==set(byid))
check('70 registry rows / 15new / 55 inherited unchanged',len(registry['services'])==70 and registry['new_services']==15 and registry['inherited_services']==55 and registry['services'][:55]==predecessor['services'])
new={r['id']:r for r in registry['services'][55:]}
check('new checked service links exact15',len(new)==15 and {s for r in rs for s in r['callable_services']}==set(new))
check('CIR and Stein reviewed strict wrappers operative',new['t384-cir']['implementation']['path'].endswith('review-analytic/cir_strict_v1.py') and new['t384-stein']['implementation']['path'].endswith('review-analytic/stein_strict_v1.py'))
check('all new services preserve separate checked authority',all(q['capability']=='checked-instance' and q['native_source_port'] is False and q['automatic_promotions']==0 for q in new.values()))
contract_fail=[]
for lane,filename in [('geometry','proposed-checked-services-reviewed-v1.json'),('integral','reviewed-service-contracts-v1.json'),('analytic','reviewed-service-contracts-v1.json')]:
 for q in read(D+'review-'+lane+'/'+filename)['services']:
  rid=q.get('id',q.get('service_id')); r=new[rid]
  expected_deps={v['sha256']for v in q.get('dependencies',[])if 'sha256'in v}
  actual_deps={v['sha256']for v in r.get('dependencies',[])if 'sha256'in v}
  expected_env=q.get('environment','sage')
  if not(q['implementation']['sha256']==r['implementation']['sha256'] and expected_deps<=actual_deps and q['max_input_bytes']==r['max_input_bytes'] and q.get('max_seconds',q.get('timeout_seconds'))==r['timeout_seconds'] and expected_env==r['environment']):contract_fail.append(rid)
check('14 delegated service contracts retain implementation dependencies limits and environment',not contract_fail,contract_fail)
# Audit exact file bytes of every directly nested pin, including source anchors that omit bytes.
inputs=[D+'root/selected-records-input-v1.json',D+'root/complete-receiver-coverage-v1.json',D+'root/record-assembly-input-v2.json',D+'root/coordinate-specs-v1.json',D+'root/scoped-math-admission-v1.json','atlas-deltas/theory384/checked-source-services-v1.json',D+'root/checked-service-admission-v1.json',D+'root/checked-service-test-config-v1.json']
refs={}
def walk(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str) and len(x['sha256'])==64:refs.setdefault((x['path'],x['sha256']),set()).add(x.get('bytes'))
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for p in inputs:walk(read(p))
failed=[]
for (p,h),lengths in refs.items():
 f=R/p
 if not f.is_file():failed.append(dict(path=p,reason='missing'));continue
 b=f.read_bytes()
 if hashlib.sha256(b).hexdigest()!=h or any(n is not None and len(b)!=n for n in lengths):failed.append(dict(path=p,reason='digest or length mismatch'))
check('all selected/coverage/assembly/registry/config direct provenance pins match',not failed,dict(unique_pins=len(refs),failures=failed))
result=dict(schema='Theory384IndependentIntegrationChecks-v1',status='PASS' if all(c['pass_']for c in checks) else 'FAIL',inputs=[pin(p)for p in inputs],checks=checks,passed=sum(c['pass_']for c in checks),total=len(checks),automatic_promotions=0,mathematics_reexecuted=False,protected_effort_credit=0,scope='Serialization, qualifications, no-closure and exact direct pin audit. Fresh public dispatcher testing is separately owned by review-runtime. Successor scope and postpublication artifacts require their own final checks.')
(R/O/'checks-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(status=result['status'],passed=result['passed'],total=result['total'],failures=[c for c in checks if not c['pass_']]),indent=2))

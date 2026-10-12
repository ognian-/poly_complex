"""Transcribe this root's reviewed Theory389 decisions; no automatic promotion policy."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory389/';B=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p.relative_to(R) if p.is_absolute() else p;b=(R/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
 b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();assert len(b)<100_000_000;f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,('immutable',p)
 else:f.write_bytes(b)
 return pin(p)
def ptr(p,s):return dict(manifest=pin(p),json_pointer=s,full_record_preserved=True)
def ev(x):
 if isinstance(x,list):return sum((ev(v) for v in x),[])
 if isinstance(x,dict):
  if {'path','sha256'}<=x.keys():
   p=Path(x['path'])
   if (not p.is_absolute() or p.is_relative_to(R)) and (R/p).exists():
    q=pin(p);assert q['sha256']==x['sha256'],p;return[q]
   return[]
  return sum((ev(v) for v in x.values()),[])
 return[]
def normalize(x):
 if isinstance(x,list):return[normalize(v) for v in x]
 if isinstance(x,dict):
  o={k:normalize(v) for k,v in x.items()}
  if 'path'in x and 'sha256'in x and Path(x['path']).is_absolute() and Path(x['path']).is_relative_to(R):o.update(pin(x['path']))
  return o
 return x
def txt(x):return ' '.join(map(str,x)) if isinstance(x,list) else str(x)
rows=read(B+'candidate-catalogue-v2.json')['records'];assert len(rows)==74
reviews={};rp=[]
for p,key,idkey in [('review-integral/per-record-review-v1.json','records','id'),('review-analytic-scale/record-verdicts-v1.json','records','id'),('review-geometry/per-record-review-v1.json','records','record_id')]:
 p=D+p;rp.append(pin(p))
 for i,r in enumerate(read(p)[key]):reviews[r[idkey]]=(r,p,'/'+key+'/'+str(i))
p=D+'review-geometry/root-orbit-divisor-lemma-review-v1.json';reviews['t389-orbit-norm-integral-pairing-mechanism']=(read(p),p,'');rp.append(pin(p))
assert set(reviews)=={r['id'] for r in rows}
scope=read(D+'execution-scope-v1.json');parents={q['commitment_id']:q for q in scope['questions']};operative={tuple(v) for v in read(scope['operative_binding_view']['path'])['operative_pairs']}
old={r['id']:r for r in read('campaign-code/theory388/root/selected-records-input-v2.json')['records']}
tests=read(D+'continuity-prep/complete-assignment-v1.json')['tests'];oldtests=read('campaign-code/theory388/root/successor-test-portfolio-v1.json')['tests']
inventory='campaign-code/theory386/continuity-prep/generated/all-literal-source-actions-v1.json';literals=read(inventory)['source_actions']
source={};classp=D+'review-publication/source-association-proposal-v1.json';classes={v['source_action_ordinal']:v for v in read(classp)['rows']}
for p,key,nk in [('review-integral/source-action-review-v1.json','rows','old_source_inventory_ordinal'),('review-geometry/source-action-review-v1.json','source_actions','source_action_ordinal'),('analytic/source-action-results-v1.json','rows','source_action_ordinal')]:
 p=D+p
 for i,v in enumerate(read(p)[key]):source[v[nk]]=(v,p,'/'+key+'/'+str(i))
assert set(source)==set(classes)==set(range(46))
service_map={8:['analytic-weighted'],13:['analytic-thorin'],14:['analytic-thorin'],30:['analytic-weighted'],41:['analytic-thorin'],49:[],58:['heisenberg-affine-cycle'],59:['analytic-heisenberg'],62:['analytic-cantor'],64:['analytic-cantor'],65:['analytic-weighted']}
proofs={'integral-history':D+'review-integral/independent-integral-review-v1.md','geometry':D+'geometry/geometry-proofs-v1.md','analytic':D+'analytic/primary-proofs-v1.md','root':B+'retained-scale-derivations-v1.md'}
# Integral proof filename is the lane's retained full derivation.
if not (R/proofs['integral-history']).exists():
 proof_candidates=list((R/D/'integral-history').glob('*proof*.md'))+list((R/D/'integral-history').glob('*derivation*.md'));assert proof_candidates;proofs['integral-history']=str(proof_candidates[0].relative_to(R))
source_associations=[]
for r in rows:
 rev,p,jp=reviews[r['id']];r['statement']=rev.get('reviewed_statement',rev.get('conclusion',r['statement']));r['remaining_operand']=rev.get('retained_residual',rev.get('residual',rev.get('remaining_residual',r['remaining_operand'])))
 guards=rev.get('current_guards',rev.get('required_guards',rev.get('guards',[])));r['guards']+=guards if isinstance(guards,list) else[guards]
 r['independent_review']=ptr(p,jp);proof=r.get('written_proof') or pin(proofs[r['integration_lane']]);r['written_proof']=proof
 r['evidence']+=ev(rev)+[pin(p),proof,pin(B+'mathematical-adjudication-v1.md')]
 if r['integration_lane']=='geometry':r['evidence'].append(pin(D+'review-geometry/cm11-current-integration-supersession-v1.json'))
 if 6 in r['test_ordinals']:r['evidence'].append(pin(D+'review-integral/cylinder-probability-correction-v1.json'));r['guards'].append('Current first two cylinder conditionals are the corrected review receipt, superseding only stale conditional fields in the primary packet.')
 if r['id']=='t389-actual-gasket-retained-retraction':r['guards'].append('Actual retraction construction and chain checks bounded to levels0,1,2.')
 binds=[]
 for n in r['test_ordinals']:
  if n<=59:binds+=oldtests[n-1].get('existing_bindings',[])
 for oid in r.get('consumes_record_ids',[]):binds+=old[oid].get('existing_bindings',[])
 r['existing_bindings']=list({(b['commitment_id'],b['facet_id']):b for b in binds if b['commitment_id'] in r['parents'] and (b['commitment_id'],b['facet_id']) in operative}.values())
 r['watched_facets']=sorted({b['facet_id'] for b in r['existing_bindings']});assert set(r['parents'])<=set(parents)
 r['parent_question_guards']=[dict(commitment_id=q,question=parents[q]['question'],guard='Only the scoped result is supplied; original completion predicate and missing receiver maps remain pending.') for q in r['parents'] if not any(b['commitment_id']==q for b in r['existing_bindings'])]
 r['callable_services']=sorted(set(r.get('callable_services',[])+['t389-'+s for n in r['test_ordinals'] for s in service_map.get(n,[])]))
 # Only associate literal source actions allocated to this same test. Full source review is retained separately.
 ns=sorted({s for n in r['test_ordinals'] if n<=59 for s in tests[n-1]['source_action_ordinals']})
 r['source_action_results']=r.pop('source_application_results',[])
 for n in ns:
  v,sp,sjp=source[n];cl=classes[n];lit=literals[n];cid=v.get('registered_commitment_id',v.get('commitment_id',lit.get('commitment_id')))
  application=v.get('reviewed_statement',v.get('source_interpretation',v.get('receiver_local_application','See exact reviewed source application.')))
  guard=v.get('current_guards_and_residual',v.get('reviewed_limit',cl['reviewed_limit']));res=v.get('remaining_source_application',guard)
  a=dict(source_action_ordinal=n,commitment_id=cid,literal_source_ref=ptr(inventory,'/source_actions/'+str(n)),exact_literal_next_action=v.get('original_literal_next_action',lit.get('original_literal_next_action',lit.get('next_action','See pinned literal record.'))),actual_changed_application=application,source_specific_guard=txt(guard),residual=txt(res),source_result_ref=ptr(sp,sjp),independent_source_review=ptr(classp,'/rows/'+str(n)),source_read_packet=ptr(sp,sjp),evidence=[pin(sp),pin(classp)],source_association_class=cl['class'],receiver_local_source_mechanism_execution=cl['source_mechanism_executed'],status=cl['class']+'-with-original-guards',root_source_classification_admitted=True,counts_as_new_independent_experiment=False,parent_pending=True,literal_source_action_closed=False,automatic_promotions=0)
  # An assignment may connect a source investigation to several clauses; its record-local execution is never inferred.
  a['record_local_map_claimed']=False;a['source_paper_role']='The pinned source-action application has this classified role. Association to this scoped record supplies no additional receiver map or effort credit.'
  r['source_action_results'].append(a);source_associations.append(dict(record_id=r['id'],**a))
 r['evidence']=list({q['path']:q for q in ev(r['evidence'])}.values())
 authority='reviewed-written-and-selectively-reconstructed-exact-result'
 if r['id']=='t389-retained-scale-formal-kernels':authority='formally-verified-algebraic-kernel'
 if r['id']=='t389-cm19-nonample-cover-new-H1-and-mixed-cycle':authority='reviewed-written-proof'
 if r['id']=='t389-k3-clifford-full-contraction-from-actual-object':authority='source-scoped-written-implication-with-exact-scalar-computation'
 r.update(schema='ReviewedTypedMathematics-v1',campaign='Theory389',record_kind='scoped-result',authority_class=authority,status='admitted-scoped-with-receiver-guards',root_adjudicated=True,root_adjudication_required=False,independent_review_required=False,semantic_executable=False,native_ports=0,native_input_inferred=False,receiver_scope_binding=False,full_parent_closed=False,original_completion_tests_pending=True,automatic_promotions=0)
rows=normalize(rows)
assert {n for r in rows for n in r['test_ordinals']}==set(range(1,68));assert {s['source_action_ordinal'] for r in rows for s in r['source_action_results'] if 'source_action_ordinal'in s}==set(range(46))
selected=put(B+'selected-records-input-v1.json',dict(schema='Theory389RootSelectedRecords-v1',records=rows,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
residuals={};handoff=[]
for r in rows:
 t=dict(existing_bindings=r['existing_bindings'],cross_line_guard_bindings=[],parent_question_guards=r['parent_question_guards'],new_pending_records=[],full_parent_closed=False,completed_subtests=[r['statement']],remaining_operand=r['remaining_operand'],next_action=r['remaining_operand'],qualifications=r['guards'],automatic_promotions=0);residuals[r['id']]=t;handoff.append(dict(t,record_id=r['id'],source_scoped_record=r['id'],candidate_parents=r['parents'],literal_remaining_operand=r['remaining_operand'],disposition='enrich-existing-open-residuals-with-completed-clause-annotations',root_manual_disposition=True))
rp0=put(B+'root-residual-decisions-v1.json',dict(schema='RootReceiverResidualDecisions-v1',selected=selected,residual_targets=residuals,new_whole_binding_closures=0,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
put(B+'residual-handoff-v1.json',dict(rows=handoff,standalone_pending=[],all_original_parents_pending=True,literal_residual_reuse_not_question_omission=True,root_residual_decision=rp0,automatic_promotions=0))
oldlife='campaign-code/theory388/root/local-debt-lifecycle-v1.json';life=read(oldlife);life.update(current_campaign='Theory389',parent_lifecycle=pin(oldlife),new_exact_local_discharges=0,new_completed_scoped_clauses=74,root_mathematical_adjudication=pin(B+'mathematical-adjudication-v1.md'));life['partial_completed_clauses']+=[dict(record_id=r['id'],completed=r['statement'],remaining=r['remaining_operand'],evidence=r['evidence']) for r in rows];assert len(life['completed_bindings'])==94
put(B+'local-debt-lifecycle-v1.json',life)
put(B+'reviewed-mathematics-freeze-v1.json',dict(schema='Theory389ReviewedMathematicsFreeze-v1',reviews=rp,review_seals=[pin(D+p) for p in ['review-integral/advisory-seal-v1.json','review-analytic-scale/seal-v1.json','review-geometry/manifest-v2.json','review-cm11/manifest-v1.json']],root_derivations=pin(B+'mathematical-adjudication-v1.md'),selected=selected,lane_advisories=[pin(D+p) for p in ['integral-history/advisory-seal-v1.json','analytic/seal-v1.json','geometry/manifest-v1.json','root/root-mathematical-packet-v1.json']],root_adjudicated=True,automatic_promotions=0))
put(B+'scoped-math-admission-v1.json',dict(schema='RootScopedMathematicsAdmission-v1',records=selected,root_adjudicated=True,adjudicated_by='root',decision='Admit exactly74 reviewed scoped clauses with current receiver qualifications; no full parent or whole binding closure. Written authority and ten checked services remain separate from the separately admitted Euler native component.',automatic_promotions=0))
put(B+'source-association-classification-v1.json',dict(schema='Theory389SourceAssociationClassification-v1',selected=selected,rows=source_associations,literal_source_actions=46,independent_review=pin(classp),root_adjudicated=True,automatic_promotions=0,association_count_is_not_effort_or_experiment_count=True))
print(json.dumps(dict(status='ROOT-MATHEMATICS-ADMITTED',records=74,tests=67,source_actions=46,whole_closures=0)))

"""Normalize exact lane packets; only explicit root decisions confer authority.

Draft mode deliberately stops short of guessing missing receiver descriptions or
family identity. Admitted mode preserves all prior completed rows and guards.
"""
from common_v1 import *
from campaign_config_v1 import *
from materialize_successor_v1 import materialize_tests
import argparse

def norm(x):
 if type(x)is dict:return {k:(str(Path(v).relative_to(ROOT))if k=='path'and type(v)is str and v.startswith(str(ROOT)+'/')else norm(v))for k,v in x.items()}
 if type(x)is list:return [norm(v)for v in x]
 return x
def ns(r):return r.get('consumed_test_ordinals',r.get('consumer_test_ordinals',[]))
def unique(v):return list({canonical(r):r for r in v}.values())
def authority(a,schema):
 need(a.get('schema')==schema and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root'and a.get('automatic_promotions')==0,'Explicit root admission required: '+schema)
def family_counts(records):
 groups={r['canonical_family_id']for r in records}
 return dict(canonical_family_clusters=len(groups),mathematical_family_clusters=len({r['canonical_family_id']for r in records if r['family_kind']=='mathematical'}),software_family_clusters=len({r['canonical_family_id']for r in records if r['family_kind']=='software'}))

def prepare(version,admission_path=None):
 s=Store();scope=s.read(OPENING);oldtests=materialize_tests(s.checked(scope['current_execution_test_portfolio']),s)
 need(len(oldtests)==EXPECTED['tests'],'Inherited test count changed')
 admitted=admission_path is not None;a=s.read(admission_path)if admitted else {};reviews=a.get('independent_reviews',[]);qualpin=a.get('receiver_qualifications');qual=s.checked(qualpin)if qualpin else {'decisions':[]}
 if admitted:
  authority(a,f'Theory{CAMPAIGN}DraftNormalizationAdmission-v1')
  need(a['implementation']==pin(OWN+Path(__file__).name)and a['configuration']==pin(OWN+'campaign_config_v1.py'),'Normalization implementation/configuration changed')
  need(qualpin is not None,'Receiver qualification admission missing');authority(s.checked(a['mathematical_adjudication']),f'Theory{CAMPAIGN}MathematicalAdjudication-v1')
  need(reviews,'Independent reviews required')
 for p in reviews:s.observe(p)
 pertests={};passes={};rolepins={}
 for role,files in FILES.items():
  rolepins[role]={k:pin(D+p)for k,p in files.items()}
  p=rolepins[role]['per_test'];j=s.checked(p);key='tests'if 'tests'in j else 'rows'
  for i,t in enumerate(j[key]):
   n=t['ordinal'];need(n not in pertests,'Duplicate test owner');pertests[n]=norm(t);passes[n]=ref(p,'/'+key+'/'+str(i))
 need(set(pertests)==set(range(1,EXPECTED['tests']+1)),'Incomplete test partition')
 predecessor_decisions=s.read(PREVIOUS_TEST_DECISIONS)['tests']
 need([t['ordinal']for t in predecessor_decisions]==list(range(1,len(oldtests)+1)),'Predecessor original-test mapping changed')
 parents={t['ordinal']:s.resolve(t['inherited_original_test_record'])['parents']for t in predecessor_decisions}
 records=[];missing=[];overrides=a.get('record_overrides',{});families=a.get('record_families',{})
 for role,files in FILES.items():
  p=rolepins[role]['records']
  for i,r0 in enumerate(s.checked(p)['records']):
   r=norm(copy.deepcopy(r0));ident=r['id'];cons=set(ns(r));r['historical_candidate_record']=ref(p,'/records/'+str(i))
   if role=='integral-history':cons.update(n for n,t in pertests.items()if r['family_id']in t.get('own_mathematical_families',[]))
   override=overrides.get(ident,{})
   need(set(override)<=set(['actual_receiver','statement','remaining_operand','next_exact_test','guards','additional_guards','consumer_test_ordinals','additional_consumer_test_ordinals','additional_evidence','callable_services','authority_class','shared_mathematical_family']),'Unexpected record override field')
   for key in ['actual_receiver','statement','remaining_operand','next_exact_test','callable_services','shared_mathematical_family']:
    if key in override:r[key]=copy.deepcopy(override[key])
   if 'consumer_test_ordinals'in override:cons=set(override['consumer_test_ordinals'])
   cons.update(override.get('additional_consumer_test_ordinals',[]));need(cons and cons<=set(pertests),'Invalid record consumers')
   r['consumed_test_ordinals']=r['consumer_test_ordinals']=sorted(cons);r['parents']=sorted({cid for n in cons for cid in parents[n]})
   for key in ['actual_receiver','statement','remaining_operand','next_exact_test']:
    if type(r.get(key))is not str or not r[key].strip():missing.append(dict(record_id=ident,field=key));r[key]=None
   r['original_authority_class']=r.get('authority_class',r.get('authority'));r['authority_class']=override.get('authority_class','root-adjudicated-receiver-local-written-and-exact-computational'if admitted else'candidate-receiver-local-written-and-exact-computational')
   r.update(record_kind='scoped-result',root_adjudicated=admitted,root_adoption_required=not admitted,root_admission_required=not admitted,semantic_executable=False,native_ports=0,native_composable=False,automatic_promotions=0,full_parent_closed=False,full_original_predicate_closed=False,broader_parent_closed=False)
   guards=list(r.get('guards',[]))
   for field in ['guard','source_execution_boundary']:
    v=r.get(field);guards.extend([v]if type(v)is str else v if type(v)is list else [])
   need(set(guards)<=set(override.get('guards',guards)),'Override cannot drop a candidate guard');guards=override.get('guards',guards)+override.get('additional_guards',[])
   guards += [q['decision']for q in qual.get('decisions',[])if set(q.get('tests',[]))&cons or ident in q.get('record_ids',[])]
   r['guards']=list(dict.fromkeys(guards+['Every original compound completion predicate and unavailable original interface remains pending; completed local operands take precedence only over their exact obsolete missing clauses.','Shared consumer propagation is one family, with no independent execution credit; no native composition or formal kernel proof follows.']))
   r['construction']=r['changed_receiver_local_result']=r['statement']
   r['evidence']=unique(r.get('evidence',[])+[r[k]for k in ['proof']if type(r.get(k))is dict]+override.get('additional_evidence',[])+([qualpin]if qualpin else[])+reviews)
   for ep in r['evidence']:s.observe(ep)
   family=families.get(ident)
   if family:
    need(set(family)=={'id','kind'}and type(family['id'])is str and family['id']and family['kind']in ['mathematical','software'],'Invalid explicit family identity')
    r['canonical_family_id']=family['id'];r['family_kind']=family['kind']
   else:r['canonical_family_id']=None;r['family_kind']=None
   if ident=='t429-geometry-prym':
    r['independent_family_execution_credit']=0
    if admitted:need(family and family['id']in {v['id']for k,v in families.items()if k.startswith('t429-root-c49-')},'C49 peer must share an explicitly admitted root C49 family')
   records.append(r)
 ids={r['id']for r in records};need(len(records)==len(ids)==EXPECTED['records'],'Distinct catalogue count differs')
 if admitted:
  need(set(a['record_ids'])==ids and set(families)==ids and set(overrides)<=ids,'Root admission must name exact catalogue/families')
  need(not missing,'Missing explicit current record fields: '+str(missing))
 prefix=OWN+f'root-inputs-v{version}/';out={}
 def put(name,value):
  value.update(root_adjudicated=admitted,adjudicated_by='root'if admitted else None,automatic_promotions=0)
  p=write_owned(prefix+name+'.json',value);out[name]=p;return p
 selected=put('selected-records-input',dict(schema=f'Theory{CAMPAIGN}RootSelectedRecords-v1',records=records,scoped_records=len(records),**(family_counts(records)if admitted else dict(canonical_family_clusters=None,mathematical_family_clusters=None,software_family_clusters=None)),family_accounting_requires_explicit_root_admission=not admitted,pending_questions=0,test_handoffs=len(oldtests),root_decision=a.get('mathematical_adjudication'),independent_reviews=reviews,normalization_admission=pin(admission_path)if admitted else None))
 bytest={n:[r for r in records if n in ns(r)]for n in pertests};need(all(bytest.values()),'Test missing a qualified producer')
 template=dict(schema=f'Theory{CAMPAIGN}DraftNormalizationAdmission-v1',root_adjudicated=False,adjudicated_by=None,automatic_promotions=0,implementation=pin(OWN+Path(__file__).name),configuration=pin(OWN+'campaign_config_v1.py'),receiver_qualifications=None,mathematical_adjudication=None,independent_reviews=[],record_ids=[r['id']for r in records],record_families={r['id']:dict(id=None,kind=None)for r in records},record_overrides={r['id']:{'actual_receiver':None}for r in records if not r.get('actual_receiver')},test_overrides={},new_question_overrides={},missing_current_fields=missing)
 if not admitted:
  put('normalization-admission-template',template)
  result=put('normalization-report',dict(schema=f'Theory{CAMPAIGN}RootInputNormalization-v1',status='DRAFT-ROOT-ADMISSION-REQUIRED',outputs=out.copy(),missing_current_fields=missing,role_inputs=rolepins,counts=dict(records=len(records),test_views=len(pertests)),inputs=list(s.pins.values()),implementation=pin(OWN+Path(__file__).name),admission=None))
  s.finish();return result
 oldcompleted=scope['completed_scoped_operand_metadata'];meta=copy.deepcopy(s.checked(oldcompleted));need(len(meta['rows'])==EXPECTED['completed_operands'],'Prior completed operands changed')
 meta.update(schema=f'Theory{CAMPAIGN}CompletedScopedOperandMetadata-v1',previous_metadata=oldcompleted,precedence='All previous rows remain exact; new local results supersede only their exact obsolete missing clauses. Original compound predicates and missing interfaces remain pending.')
 for i,r in enumerate(records):meta['rows'].append(dict(operand=r['id'],qualified_records=[ref(selected,'/records/'+str(i))],completed_scoped_claim=r['statement'],current_remaining_obligation=r['remaining_operand'],completion_is_prior_input=False,full_parent_closed=False,new_execution_credit_from_this_audit=0,consumer_test_ordinals=ns(r),guards=r['guards'],canonical_family_id=r['canonical_family_id'],independent_family_execution_credit=r.get('independent_family_execution_credit')))
 completed=put('completed-scoped-operands',meta);tests=[]
 for n in range(1,len(oldtests)+1):
  old=oldtests[n-1];lane=pertests[n];rs=bytest[n]
  original_ref=predecessor_decisions[n-1]['inherited_original_test_record'];original=s.resolve(original_ref)
  t=dict(ordinal=n,current_statement=' '.join(dict.fromkeys(r['statement']for r in rs)),actual_receiver='Distinct current receivers: '+' | '.join(dict.fromkeys(r['actual_receiver']for r in rs)),remaining_operand=lane.get('remaining_operand')or' '.join(dict.fromkeys(r['remaining_operand']for r in rs)),next_exact_test=lane.get('next_exact_test')or' '.join(dict.fromkeys(r['next_exact_test']for r in rs)),current_guards=list(dict.fromkeys(old.get('current_guards',[])+[g for r in rs for g in r['guards']])),current_qualified_records=[ref(selected,'/records/'+str(records.index(r)))for r in rs],actual_lane_pass=passes[n],inherited_current_test=ref(scope['current_execution_test_portfolio'],'/test_occurrences/'+str(n-1)),inherited_original_test_record=original_ref,exact_original_question=predecessor_decisions[n-1].get('exact_original_question')or original.get('exact_original_question',original.get('question')),exact_original_test_preserved=original_ref,root_qualification=qualpin,completed_scoped_operand_metadata=completed,all_original_uncompleted_facets_retained=True,full_parent_closed=False)
  override=a.get('test_overrides',{}).get(str(n),{});need(set(override)<=set(['current_statement','actual_receiver','remaining_operand','next_exact_test','additional_guards','peer_evidence']),'Unexpected test override')
  t.update({k:v for k,v in override.items()if k!='additional_guards'});t['current_guards']=list(dict.fromkeys(t['current_guards']+override.get('additional_guards',[])));tests.append(t)
 tp=put('current-test-decisions',dict(schema=f'Theory{CAMPAIGN}RootCurrentTestDecisions-v1',tests=tests))
 ta=put('test-adjudication',dict(schema=f'Theory{CAMPAIGN}RootTestAdjudication-v1',test_overrides=[{k:t[k]for k in ['ordinal','current_statement','actual_receiver','remaining_operand','next_exact_test','current_guards']}for t in tests],root_test_decisions=tp,selected_records=selected,qualifications=qualpin,completed_scoped_operands=completed))
 oldqp=scope['complete_current_inputs']['current_qualifications'];oldq=s.checked(oldqp);need(len(oldq['qualifications'])==EXPECTED['qualifications'],'Prior qualification count changed');qrows=[]
 for i,q0 in enumerate(oldq['qualifications']):
  q=copy.deepcopy(q0);n=q.get('current_receiver_projection',{}).get('test_ordinal')
  if n:
   t=tests[n-1];q.update(current_statement=t['current_statement'],current_actual_receiver=t['actual_receiver'],current_remaining_operand=t['remaining_operand'],current_next_exact_test=t['next_exact_test'],retained_residual=t['remaining_operand']);q['current_guards']=list(dict.fromkeys(q.get('current_guards',[])+t['current_guards']));q['current_receiver_projection']=dict(test_ordinal=n,test_handoff=ref(tp,'/tests/'+str(n-1)),selected_records=t['current_qualified_records'],prior_projection_reference=ref(oldqp,'/qualifications/'+str(i)),root_adjudicated=True,automatic_promotions=0)
  q['prior_exact_qualification']=ref(oldqp,'/qualifications/'+str(i));q['current_completion_precedence']=completed;qrows.append(q)
 for i,r in enumerate(records):qrows.append(dict(record_id=r['id'],historical_record_sha256=sha256(canonical(r).rstrip(b'\n')).hexdigest(),historical_record_manifest=selected,exact_selected_record=ref(selected,'/records/'+str(i)),current_statement=r['statement'],current_actual_receiver=r['actual_receiver'],current_guards=r['guards'],current_remaining_operand=r['remaining_operand'],current_next_exact_test=r['next_exact_test'],evidence=r['evidence'],native_execution=False,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,authority_boundary='Scoped written and checked receiver result only; no native or whole-parent closure.'))
 put('reviewed-record-receiver-qualifications',dict(schema='ReviewedRecordReceiverQualifications-v1',campaign=CAMPAIGN,qualifications=qrows,previous_qualifications=oldqp,current_selection=selected,current_test_decisions=tp,current_completed_scoped_operands=completed,root_qualification=qualpin,historical_support_receiver_qualification=pin(HISTORICAL_SUPPORT)))
 for old,new in zip(oldq['qualifications'],qrows):need(set(old.get('current_guards',[]))<=set(new.get('current_guards',[])),'Inherited guard lost')
 need(meta['rows'][:EXPECTED['completed_operands']]==s.checked(oldcompleted)['rows'],'Completed prefix changed')
 result=put('normalization-report',dict(schema=f'Theory{CAMPAIGN}RootInputNormalization-v1',status='ROOT-ADMITTED-NORMALIZATION',outputs=out.copy(),counts=dict(records=len(records),**family_counts(records),test_views=len(tests),qualifications=len(qrows),completed_input_rows=len(meta['rows'])),inputs=list(s.pins.values()),implementation=pin(OWN+Path(__file__).name),admission=pin(admission_path),full_original_parents_pending=True))
 s.finish();return result

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--admission');a=p.parse_args();print(json.dumps(prepare(a.version,a.admission),indent=2))

"""Prepare explicit 417 evidence-role and actual trajectory schema adapters."""
from pathlib import Path
R=Path(__file__).resolve().parents[3];p=R/'campaign-code/theory417/publication-prep/publication_evidence_v2.py';s=p.read_text()
s=s.replace(" 'root_contracts':D+'root/candidate-service-contracts-v1.json',", " 'root_contracts':D+'root/candidate-service-contracts-v1.json',\n 'contract_review':D+'runtime/portable-contract-review-v1.json',\n 'native_contracts':D+'runtime/native-technique-contracts-v1.json',")
a=s.index('def validate_evidence_roles(');b=s.index('\n\ndef load_adoption',a)
s=s[:a]+'''def validate_evidence_roles(a,pin):
 """Explicit role owners, exact canonical paths, and all contract roles."""
 need(set(a['roles'])==set(ROLES),'Evidence role set differs')
 need(type(a.get('role_owners'))is dict and set(a['role_owners'])==set(ROLES),'Exact evidence role-owner map required')
 for role,default in ROLES.items():
  owner=a['role_owners'][role];trajectory=role in ('evaluation','qualification','scope','model_card','canonical')
  allowed=('root',)if role=='root_contracts'else(('runtime','review-runtime','trajectory')if trajectory else('runtime','review-runtime'))
  need(owner in allowed,'Wrong explicit evidence role owner')
  filename=default.rsplit('/',1)[1];stem=re.sub(r'-v[1-9][0-9]*\\.json(?:\\.gz)?$','',filename)
  if role=='root_contracts':directories=[D+'root/']
  elif trajectory:
   directories=[D+'trajectory/',D+'runtime/normalized-v1/trajectory/']if owner=='trajectory'else[D+owner+'/trajectory/']
  else:directories=[D+owner+'/']+([D+'runtime/normalized-v1/runtime/']if owner=='runtime'else[])
  ref=a['roles'][role];pattern='(?:'+'|'.join(re.escape(d+stem)for d in directories)+r')-v[1-9][0-9]*\\.json'+(r'\\.gz'if filename.endswith('.gz')else '')
  need(type(ref)is dict and set(ref)=={'path','bytes','sha256'} and re.fullmatch(pattern,ref['path'])is not None,'Wrong explicit evidence role path: '+role)
  need(ref==pin(ref['path']),'Explicit evidence role pin differs: '+role)
 return a['roles']

def same_frozen_content(left,right,pin,label):
 need(left==pin(left['path'])and right==pin(right['path']),label+' changed pinned content')
 need(all(left[k]==right[k]for k in ('bytes','sha256')),label+' snapshot content differs')
 return True
''' +s[b:]
s=s.replace("need(packet['frozen_configuration']==capture['current_search'] and packet['frozen_manual']==capture['current_manual'],'Runtime/native frozen inputs differ from capture')", "same_frozen_content(packet['frozen_configuration'],capture['current_search'],pin,'Frozen configuration');same_frozen_content(packet['frozen_manual'],capture['current_manual'],pin,'Frozen manual')")
a=s.index('def trajectory_v2_check(');b=s.index('\ndef trajectory_publication_view(',a)
s=s[:a]+'''def trajectory_v2_check(t,read,pin):
 from trajectory_schema_v1 import validate
 return validate(t,read,pin)

'''+s[b:]
a=s.index('def trajectory_publication_view(');b=s.index('\n\ndef declared_native_additions(',a)
s=s[:a]+'''def trajectory_publication_view(read,pin,adoption):
 roles=adoption['roles'];t=read(roles['evaluation']['path']);q=read(roles['qualification']['path']);s=read(roles['scope']['path']);m=read(roles['model_card']['path']);n=read(roles['native']['path'])
 check=trajectory_v2_check(t,read,pin)
 for obj,label in [(q,'qualification'),(s,'scope'),(m,'model card'),(n,'native review')]:zero(obj,label);pin_tree(obj,pin)
 for x in(q,s,n):need(x['status']=='PASS','Trajectory/native role failed')
 need(q['schema']=='Theory417TrajectoryPublicationQualification-v1'and s['schema']=='Theory417TrajectoryScopeQualification-v1'and m['schema']=='Theory417EvaluationOnlyModelCard-v1','Actual417 role schema')
 need(q['raw_evaluation']==s['evaluation']==m['evaluation']==roles['evaluation']and q['scope_qualification']==roles['scope']and s['native_api_review']==roles['native']and t['canonical_trajectories']==roles['canonical'],'Exact trajectory role links')
 need(q['training_effective_sample_size']==s['effective_sample_size']==s['training_effective_sample_size']==m['training_effective_sample_size']==0,'Role training ESS')
 need(s['independent_sample_claim']is False and s['learned_gain_claim']is False and s['native_ports']==0,'Scope overclaim')
 for k in('training','readiness_gate','reinforcement_learning','return_conditioning','statistical_independence_claim'):need(m[k]is False,'Model boundary '+k)
 need(m['model']is None and m['raw_records']==t['raw_trajectory_records']and m['canonical_records']==t['canonical_cases']and m['action_steps']==t['actual_checker_calls'],'Model counts')
 need(m['leakage_audit']==t['leakage_audit'],'Model leakage view')
 need(q['useful_partials_by_policy']==check['useful_partials_by_policy'],'Qualified partial count')
 for k in COUNTS:need(type(q[k])is int and type(n[k])is int and q[k]==n[k],'Qualified native count '+k)
 additions=declared_native_additions(adoption,read,pin);need((n['new_native_rules'],n['new_native_interfaces'])==additions==(s['separate_native_rules'],s['separate_native_interfaces']),'Unadmitted native authority')
 for x in(q,s,m):need(x['canonical_mathematical_families']==t['canonical_mathematical_families']==3,'Ancestry quotient differs')
 need(type(s['current_receiver_scope'])is str and s['current_receiver_scope'].strip(),'Receiver scope')
 out=copy.deepcopy(t);out['useful_partial_constructions']=dict(source=roles['evaluation'],counts_by_policy=check['useful_partials_by_policy'],companion_policies_are_not_independent_constructions=True,authority='Exact policy outcomes; candidate/public admission remains separate.')
 out['comparison_limit']=dict(model_card=roles['model_card'],primitive_budget_limitation=t['primitive_budget_limitation'],readiness_failure=t['readiness_failure'],equal_budget_comparison=t['equal_budget_comparison'])
 runtime={k:n[k]for k in COUNTS};runtime.update(source=roles['qualification'],raw_field_qualification=s['current_receiver_scope'],automatic_promotions=0)
 return out,runtime,check
''' +s[b:]
s=s.replace("need(roles['roles']=={k:v for k,v in adoption['roles'].items()if k!='root_contracts'},'Adopted role pins differ from independently reviewed runtime map')", "need(roles['roles']=={k:v for k,v in adoption['roles'].items()if k!='root_contracts'},'Adopted role pins differ from independently reviewed runtime map')\n contracts=read(adoption['roles']['native_contracts']['path']);contract_review=read(adoption['roles']['contract_review']['path'])\n for x,label in [(contracts,'portable native contracts'),(contract_review,'portable contract review')]:zero(x,label);pin_tree(x,pin)\n need(contract_review['schema']=='Theory417PortableContractSelfReview-v1'and contract_review['status']=='PASS'and contract_review['contracts']==adoption['roles']['native_contracts'],'Portable native contract review binding')")
p.write_text(s)
p=R/'campaign-code/theory417/publication-engineering/finish_campaign_v7.py';s=p.read_text().replace("('RecorderContinuation114_416','RecorderPrincipal415','Euler389')", "('PrincipalProduct417','RecorderContinuation114_416','RecorderPrincipal415','Euler389')")
s=s.replace("need(native_review['frozen_configuration']==capture['current_search']and native_review['frozen_manual']==capture['current_manual'],'Native review opening capture differs')", "from publication_evidence_v2 import same_frozen_content\n same_frozen_content(native_review['frozen_configuration'],capture['current_search'],pin,'Native configuration');same_frozen_content(native_review['frozen_manual'],capture['current_manual'],pin,'Native manual')")
p.write_text(s)

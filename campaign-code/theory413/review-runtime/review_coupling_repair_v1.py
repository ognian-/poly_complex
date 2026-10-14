from independent_runtime_review_v1 import *
from copy import deepcopy
import sys
repair=read('campaign-code/theory413/root/coupling-parser-repair-v1.json');check(repair['new_implementation']);oldc=deepcopy(byfamily['coupling']);manifest=read(oldc['dependency_manifest']['path']);manifest['entrypoint']=repair['new_implementation']['path'];manifest['dependencies'][0]=repair['new_implementation'];manifest['dependencies'].append(pin('campaign-code/theory413/root/coupling-parser-repair-v1.json'))
mp=D/'coupling-dependencies-v2.json';dump(mp,manifest);wp=D/'coupling_service_v2.py';wp.write_text("from pathlib import Path\nimport sys\nsys.path.insert(0,str(Path(__file__).resolve().parents[1]/'runtime'))\nfrom strict_adapter_v1 import main\nif __name__=='__main__':raise SystemExit(main("+repr(str(mp.relative_to(ROOT)))+','+repr(pin(mp)['sha256'])+"))\n")
proposal=read(P/'candidate-service-contract-proposals-v1.json');proposal.update(mathematics_changed=False,previous_revision=pin(P/'candidate-service-contract-proposals-v1.json'),independent_review=True,parser_revision=pin('campaign-code/theory413/root/coupling-parser-repair-v1.json'))
c=proposal['services'][2];need(c['family']=='coupling','candidate slot');c['entrypoint']=manifest['entrypoint'];c['implementation']=pin(wp);c['dependency_manifest']=pin(mp);c['dependencies']=[pin(P/'strict_adapter_v1.py'),pin(mp)]+manifest['dependencies'];c['evidence']+= [pin(D/'coupling-parser-gap-v1.json'),pin('campaign-code/theory413/root/coupling-parser-repair-v1.json')];c['guards'][0]='Two matching finite rational probability lists with 1..81 entries; each input is a nonnegative integer or integer/integer string of at most 100 ASCII characters, denominator positive, nonnegative values and exact sum one. Scientific notation, decimal, signed, whitespace and leading-zero integer forms reject before Fraction conversion.'
c['guards'].append('This revised wrapper executes the lexical-guarded v2 coupling implementation. All original v1 evidence is retained; its exponent acceptance is excluded from this admitted request domain.')
dump(D/'candidate-service-contract-proposals-v1.json',proposal);reg=read(P/'proposed-service-registry-v1.json');reg['services'][251:]=proposal['services'];dump(D/'proposed-service-registry-v1.json',reg)
need(reg['services'][:251]==read('atlas-deltas/theory412/checked-source-services-v1.json')['services'],'prefix');need(all(proposal['services'][i]==contracts[i]for i in [0,1,3]),'other contracts exact')
# Use the same detached execution harness, now pointed at the revised contract.
byfamily['coupling']=c
inputs=[('exponent-huge','0e1000000000'),('exponent-small','0e10000'),('decimal','0.0'),('signed','+0'),('space',' 0'),('leading-zero','00'),('zero-denominator','0/0'),('nonascii','٠')]
start=len(records)
for name,value in inputs:execute('coupling-v2-'+name,'coupling',dict(schema=c['input_schema'],p=[value,'1'],q=['0','1']),2)
for name,p,q in [('overlap',['1/5','3/10','1/2'],['2/5','1/10','1/2']),('equal',['1/5','3/10','1/2'],['1/5','3/10','1/2']),('unreduced',['2/6','4/6'],['1/2','1/2'])]:
 z=execute('coupling-v2-'+name,'coupling',dict(schema=c['input_schema'],p=p,q=q));pp,qq=[[Q(x)for x in a]for a in [p,q]];J=[[Q(x)for x in r]for r in z['joint']];need([sum(r)for r in J]==pp and [sum(r[j]for r in J)for j in range(len(pp))]==qq,'repaired marginals');need(Q(z['maximum_equality_probability'])==sum(min(x,y)for x,y in zip(pp,qq)),'maximal diagonal')
# Actual coupling policy revalidation, preserving frozen v1 traces as historical evidence.
ev=read(P/'trajectory/evaluation-v1.json');policy=[]
for name,p in ev['policy_results'].items():
 for row in p['outcomes']:
  if row['family']!='coupling'or not row['checker_calls']:continue
  tr=read(row['trace']['path']);req=read(tr['checker_request']['path']);z=execute('coupling-v2-'+name+'-'+row['case'],'coupling',req,row['execution']['exit_code']);old=read(row['execution']['stdout']['path']);need(z==old,'repair exact output on frozen input');policy.append(dict(policy=name,case=row['case'],original_trace=row['trace'],original_execution=row['execution'],new_execution=records[-1],outputs_exactly_equal=True,terminal_class_unchanged=True))
# Invoke the real current checked-service backend on the revised contract, with a new valid law and the lexical counterexample.
sys.path.insert(0,str(ROOT/'apoly'));import checked_source_service as core;import checked_source_service_qualified as qualified
backend=[]
for name,req,expected in [('new-law',dict(schema=c['input_schema'],p=['1/4','3/4'],q=['2/3','1/3']),0),('zero-exponent',dict(schema=c['input_schema'],p=['0e1000000000','1'],q=['0','1']),2)]:
 z,code=core.execute(c,req);z=qualified.qualify_result(z,None);need(code==expected and z['status']==('checked'if code==0 else'guard-rejected'),'actual backend');f=D/'execution-output'/('coupling-v2-backend-'+name+'-v1.json');dump(f,z);backend.append(dict(case=name,exit_code=code,response=pin(f)))
repaired=module('campaign-code/theory413/root/law_coupling_v2.py','guardedcoupling');originalQ=repaired.Q
repaired.Q=lambda _:(_ for _ in ()).throw(AssertionError('Fraction reached for invalid lexical input'))
for _,value in inputs:
 try:repaired.execute(dict(schema=c['input_schema'],p=[value,'1'],q=['0','1']));raise AssertionError('hostile accepted')
 except ValueError:pass
repaired.Q=originalQ
result=dict(schema='Theory413IndependentCouplingRepairReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,reported_gap=pin(D/'coupling-parser-gap-v1.json'),root_repair=pin('campaign-code/theory413/root/coupling-parser-repair-v1.json'),reviewed_contracts=pin(D/'candidate-service-contract-proposals-v1.json'),reviewed_registry=pin(D/'proposed-service-registry-v1.json'),inherited_prefix_unchanged=251,other_three_candidates_exactly_preserved=True,guard_before_Fraction_verified_by_trap=True,lexical_hostiles=8,fresh_positive_laws=3,coupling_policy_reexecution=policy,coupling_policy_calls=len(policy),actual_backend_calls=backend,standalone_executions=records[start:],historical_primary_traces_retained_unchanged=True,primary_policy_calls=32,repair_policy_calls=8,policy_counts_not_combined_as_independent_samples=True,arithmetic_or_output_changed_on_retained_inputs=False,admissible_input_syntax_narrowed=True,scope='Only repaired v2 is proposed for live admission. Primary 64 traces remain actual historical v1 observations; eight coupling executions are additional explicitly counted repair checks. No new execution of unchanged service families is claimed.',reviewer_not_author_of_v2_mathematics=True)
dump(D/'coupling-parser-repair-review-v1.json',result);print(json.dumps(dict(status='PASS',standalone_commands=len(records)-start,policy_reexecutions=len(policy),backend_calls=2)))

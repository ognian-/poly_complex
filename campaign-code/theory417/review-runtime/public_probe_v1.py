"""Actual installed frontend on explicit candidate-data config; no alias/atlas write."""
from independent_probe_v1 import *
sys.path[:0]=[str(R/'campaign-code/theory417/publication-prep'),str(R/'campaign-code/theory417/publication-engineering')]
import native_admission_v4 as na
from campaign_context_v2 import load_capture
from common417_v1 import module

def main():
 cap=load_capture();contract=dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=pin('campaign-code/theory417/root/native-composition-admission-v1.json'));ad=na.validate_native(contract,read,pin)
 cfg=na.install_configuration(copy.deepcopy(read(cap['current_search']['path'])),contract,ad,cap,read,pin)
 cfg.update(schema='Theory417ExplicitPublicFrontendProbeConfiguration-v1',review_configuration_only=True,atlas_publication_inferred=False)
 cref=put('installed-frontend-probe-config-v1.json',cfg);calls=[]
 givenref=pin(T/'native/public-ready-given-v2.json');goalref=pin(T/'native/public-ready-goal-v2.json');requestref=pin(T/'native/public-ready-request-v2.json')
 cases=read(T/'native/frozen-cases-v2.json')['cases']
 for name in ['quartic-factor1','degree10-factor2','callback-one','extended-useful-partial','changed-factor-ideal','boolean-factor']:
  c=next(x for x in cases if x['name']==name);g=put('public-'+name+'-given-v1.json',c['given']);cmd=['/usr/bin/python3.14','-I','-B','apoly/current_atlas_search_417.py','--config',cref['path'],'native','--request',requestref['path'],'--given',g['path'],'--goal',goalref['path'],'--execute','--checker-budget',str(c['checker_budget']),'--max-steps',str(c['max_steps']),'--reviewer','independent-runtime-review','--evidence',str(D.relative_to(R))+'/advisory-review-v1.json']
  p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=100);out=json.loads(p.stdout)if p.stdout else dict(stderr=p.stderr);assert p.returncode==0,(name,p.returncode,out,p.stderr)
  execution=out['result']['result'];assert execution['status']==c['expected_status'],(name,execution)
  calls.append(dict(case=name,command=cmd,returncode=p.returncode,expected_status=c['expected_status'],status=execution['status'],checker_calls=execution['checker_calls'],output=put('public-'+name+'-output-v1.json',out),passed=True))
 policy=module(pin('apoly/policy_bound_search_417.py'),'independent_policy417');router,chain=policy.live_native_binding(cref['path']);assert set(chain)=={'current','continuation416','recorder415'};identity=policy.system_python_identity();routes=[]
 for name,r in [('417',router),('416',router.previous),('415',router.previous.previous)]:
  request=put('policy-dispatch-'+name+'-request-v1.json',dict(interface=r.INTERFACE,inputs=['a','b']))
  command,component,stdin=policy.dispatch_request(router,['native','--request',request['path'],'--given',givenref['path'],'--goal',goalref['path']]);assert command=='native'and component and stdin is None;routes.append(dict(component=name,interface=r.INTERFACE,uses_pinned_native_python=component))
 for output in [router.OUTPUT,router.previous.OUTPUT,router.previous.previous.OUTPUT]:
  cmd,component,_=policy.dispatch_request(router,['interfaces','--output-sort',output,'--given',givenref['path']]);assert component
 command,component,_=policy.dispatch_request(router,['info']);assert not component and command=='info'
 out=dict(schema='Theory417InstalledFrontendIndependentProbe-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,public_frontend_executed=True,public_aliases_activated=False,final_published_configuration_tested=False,atlas_publication_inferred=False,configuration=cref,native_admission=contract['native_composition_admission'],frontend=pin('apoly/current_atlas_search_417.py'),policy=pin('apoly/policy_bound_search_417.py'),component=pin(na.IMPLEMENTATION),calls=calls,live_policy_chain={k:dict(component=v['component'],schema=v['schema'])for k,v in chain.items()},dispatch=routes,system_python=identity,inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=436,current_entrypoint_interface_union=443,scope='Actual installed public frontend executed on explicit reviewed test config using inherited data and root native admission. All three live policy admissions and dispatch are checked; final aliases/manual/whole publication and historical-policy-view subprocess remain for root.',implementation=pin(__file__))
 print(json.dumps(put('installed-frontend-review-v1.json',out)))
if __name__=='__main__':main()

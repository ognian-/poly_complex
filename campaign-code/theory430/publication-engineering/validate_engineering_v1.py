"""Bounded engineering invariants, never mathematical admission."""
from common_v1 import *
import ast
from campaign_config_v1 import *
import publish_admitted_v1 as pub,close_segmented_v1 as close
s=Store();checks=[]
def check(name,value):need(value,name);checks.append(dict(name=name,passed=True))
for p in sorted((ROOT/OWN).glob('*.py')):ast.parse(p.read_text());check('syntax:'+p.name,True)
check('explicit-campaign-addresses',(CAMPAIGN,PREDECESSOR,SUCCESSOR)==(430,429,431))
check('exact-authorized-batch',AUTHORIZED_BATCH==[428,429,430,431,432,433])
for module,name in [(pub,'publication'),(close,'closure')]:
 try:module.validate_admission(Store(),OWN+name+'-admission-template-v2.json')
 except ValueError as e:check(name+'-unadmitted-template-refused','Explicit root'in str(e))
 else:raise ValueError('Draft admission accepted')
a=s.read(OWN+'assembled-v1/assembly-report.json');c=a['counts'];check('structural-only-blocked',a['structural_coverage_only']and bool(a['blockers'])and a['automatic_promotions']==0)
for key,value in dict(current_records=39,tests=89,pending_bindings=2272,parents=63,literal_variants=601,historical_contexts=5353,discussion_consumers=54,current_discoveries=1437,current_discovery_consumer_pairs=8582,completed_scoped_questions=2,completed_question_consumers=5,source_identities=238,source_consumer_pairs=1910).items():check('rehearsal:'+key,c[key]==value)
for f,n in [('service-checks-v1/validation.json',46),('service-boundaries-v1/validation.json',4)]:
 j=s.read(OWN+f);check(f,j['status']=='PASS'and j['checks']==n and not j['actual_public_dispatcher_execution'])
base=s.read('theory429-search-current-v2.json');d=base['checked_source_services'];check('preserved-context-dispatcher',d['entrypoint']=='apoly/checked_source_service_context_429.py'and d['admitted_context_in_execute']is True)
for p in [d['dispatcher'],*d['context_frontend_dependencies']]:s.observe(p)
check('publisher-preserves-context-config',"cfg['checked_source_services']=copy.deepcopy(baseline['checked_source_services'])"in(ROOT/OWN/'publish_admitted_v1.py').read_text())
for p in (ROOT/OWN).rglob('*'):
 if p.is_file():check('under100MB:'+str(p.relative_to(ROOT/OWN)),p.stat().st_size<CAP)
s.finish();out=write_owned(OWN+'engineering-validation-v1.json',dict(schema='Theory430PublicationEngineeringValidation-v1',status='PASS',checks=len(checks),rows=checks,inputs=list(s.pins.values()),actual_mathematical_admission=False,canonical_installation=False,automatic_promotions=0));print(json.dumps(out,indent=2))

#!/usr/bin/env python3
"""Only root-specified display metadata may differ from runtime-reviewed contracts."""
from pathlib import Path
from hashlib import sha256
import ast,copy,importlib.util,json,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2];D='campaign-code/theory396/';E=D+'publication-engineering/'
sys.path.insert(0,str(HERE/'closure-prep-v1'));import current_receipt_views_v2 as m

def read(p):return json.loads((ROOT/p).read_bytes())
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
r=read(D+'runtime-review/advisory-packet-v2.json');native=read(D+'trajectory-policy/current-native-count-review-v1.json');proposed=read(r['proposed_service_registry']['path']);previous=pin('atlas-deltas/theory395/checked-source-services-v1.json')
# This synthetic decision tests guards only; it is never written as root authority.
metadata=dict(inherited_services=192,new_services=3,previous_registry=previous,root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES')
decision=dict(root_adjudicated=True,automatic_promotions=0,checked_service_publication_metadata=metadata,checked_service_authorities={row['id']:m.CURRENT_SERVICE_AUTHORITY for row in proposed['services'][192:]})
ref=dict(path='disposable-fixture-root-decision.json',bytes=1,sha256='0'*64);admitted=copy.deepcopy(proposed);admitted.update(metadata,current_authority_decision=ref,candidate_registry=r['proposed_service_registry'])
for row in admitted['services'][192:]:row['authority']=m.CURRENT_SERVICE_AUTHORITY
checks=[]
def call(a=admitted,d=decision,q=ref):return m.current_runtime_counts(r,native,proposed,a,d,q,previous)
def test(name,fn,reject=False):
 try:fn()
 except(ValueError,KeyError)as e:
  if not reject:raise
  checks.append(dict(name=name,status='PASS',result='REJECTED',reason=str(e)));return
 if reject:raise AssertionError('Hostile accepted '+name)
 checks.append(dict(name=name,status='PASS',result='ACCEPTED'))
test('exact-root-authority-only-normalization',call)
for name,which,change in [
 ('missing-root-authority','decision',lambda j:j.update(root_adjudicated=False)),
 ('wrong-root-decision-pin','admitted',lambda j:j['current_authority_decision'].update(sha256='1'*64)),
 ('stale-top-count','admitted',lambda j:j.update(new_services=2)),
 ('boolean-top-count','admitted',lambda j:j.update(inherited_services=True)),
 ('pending-current-status','admitted',lambda j:j.update(root_admission_pending=True)),
 ('wrong-previous-registry','admitted',lambda j:j['previous_registry'].update(sha256='0'*64)),
 ('changed-proposal-provenance','admitted',lambda j:j['candidate_registry'].update(sha256='0'*64)),
 ('unadmitted-authority-string','admitted',lambda j:j['services'][-1].update(authority='Parent solved')),
 ('changed-new-service-implementation','admitted',lambda j:j['services'][-1]['implementation'].update(sha256='0'*64)),
 ('changed-new-service-guards','admitted',lambda j:j['services'][-1].update(guards=['Dropped original guards'])),
 ('changed-new-service-evidence','admitted',lambda j:j['services'][-1].update(evidence=[])),
 ('changed-inherited-authority','admitted',lambda j:j['services'][0].update(authority='Changed inherited authority')),
 ('missing-root-authority-row','decision',lambda j:j['checked_service_authorities'].pop(next(iter(j['checked_service_authorities'])))),
 ('extra-root-metadata','decision',lambda j:j['checked_service_publication_metadata'].update(native_ports=1)),
 ]:
 a=copy.deepcopy(admitted);d=copy.deepcopy(decision);change(a if which=='admitted'else d);test(name,lambda a=a,d=d:call(a,d),True)
old=E+'closure-prep-v1/finish_campaign_v6.py';new=E+'closure-prep-v1/finish_campaign_v7.py'
funcs=lambda p:{n.name:ast.dump(n)for n in ast.parse((ROOT/p).read_text()).body if isinstance(n,ast.FunctionDef)}
a,b=funcs(old),funcs(new);test('unchanged-all-other-closure-gates',lambda:m.need(set(a)==set(b)and all(a[k]==b[k]for k in a if k!='validate'),'Unrelated closure gate changed'))
report=dict(schema='Theory396RootServiceMetadataClosureControls-v1',status='PASS',automatic_promotions=0,controls=checks,control_count=len(checks),exact_mathematical_service_rows=195,unchanged_inherited_rows=192,allowed_current_field='authority on three current rows only, using exact root-decision text',fixtures='Synthetic root decision in memory only; candidate rows are the actual reviewed195-row registry. No root admission created.',implementations=[pin(old),pin(new),pin(E+'closure-prep-v1/current_receipt_views_v2.py')],publication_or_closure_mutations=0)
p=HERE/'service-metadata-closure-controls-v1.json';raw=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode()
if p.exists():assert p.read_bytes()==raw
else:p.write_bytes(raw)
print(json.dumps(dict(status='PASS',controls=len(checks),publication_mutations=0)))

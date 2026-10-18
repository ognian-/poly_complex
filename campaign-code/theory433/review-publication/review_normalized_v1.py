"""Review actual root-normalized inputs and actual candidate adapter locations."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import copy, json, subprocess, sys, time
ROOT=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
P=ROOT/'campaign-code/theory433/publication-engineering'
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,v):
 b=(json.dumps(v,sort_keys=True,indent=2)+'\n').encode();p.parent.mkdir(parents=True,exist_ok=True)
 assert not p.exists()or p.read_bytes()==b,str(p)
 if not p.exists():p.write_bytes(b)
 return pin(p)
def main():
 began=time.monotonic();checks=[]
 scope=read(ROOT/'campaign-code/theory433/opening-engineering/scope-v1.json')
 selected=read(P/'root-inputs-v1/selected-records-input.json')
 current=read(P/'root-inputs-v1/reviewed-record-receiver-qualifications.json')
 old=read(ROOT/scope['complete_current_inputs']['current_qualifications']['path'])
 assert len(selected['records'])==37 and selected['canonical_family_clusters']==30
 assert selected['mathematical_family_clusters']==28 and selected['software_family_clusters']==2
 assert len(current['qualifications'])==1101
 for a,b in zip(old['qualifications'],current['qualifications']):
  assert a['record_id']==b['record_id']
  for k in ['historical_record_sha256','historical_record_manifest','exact_selected_record']:
   if k in a:assert a[k]==b[k],(a['record_id'],k)
  assert set(a.get('current_guards',[]))<=set(b.get('current_guards',[]))
  assert b['prior_exact_qualification']['manifest']==scope['complete_current_inputs']['current_qualifications']
 completed=read(P/'root-inputs-v1/completed-scoped-operands.json')
 inherited=read(ROOT/scope['completed_scoped_operand_metadata']['path'])
 assert completed['rows'][:260]==inherited['rows'] and len(completed['rows'])==297
 tests=read(P/'root-inputs-v1/current-test-decisions.json')['tests']
 assert [t['ordinal']for t in tests]==list(range(1,90))
 checks.append(dict(check='37-record-30-family-89-test-297-completed-1101-qualification-continuity',status='PASS'))
 oldids=read(ROOT/'campaign-code/theory432/publication-engineering/source-inputs-v3/source-identity-adjudication.json')['aliases']
 newids=read(P/'source-inputs-v1/source-identity-adjudication.json')['aliases']
 assert all(newids[k]==v for k,v in oldids.items()) and len(oldids)==42
 source=read(P/'source-inputs-v1/source-application-updates.json')['rows']
 assert len(source)==22 and sum(r['new_execution']is True for r in source)==20
 assert all(type(r['new_execution'])is bool and r['root_source_hypothesis_decision'] for r in source)
 assert all(r['per_consumer_execution_credit']==r['new_paper_body_credit_from_this_transport']==r['reading_admin_peer_credit']==0 for r in source)
 checks.append(dict(check='explicit-source-mappings-42-aliases-and-no-propagation-credit',status='PASS'))
 services=read(P/'service-inputs-v1/candidate-service-contracts.json')['services']
 actual=P/'service-inputs-v1/checked_services_v1.py';rehearsal=D/'service-rehearsal-v1/checked_services_v1.py'
 assert actual.read_bytes()==rehearsal.read_bytes()
 assert (P/'service-inputs-v1/service-specifications.json').read_bytes()==(D/'service-rehearsal-v1/service-specifications.json').read_bytes()
 checks.append(dict(check='actual-wrapper-and-specification-byte-identical-to-42-check-rehearsal',status='PASS',actual_wrapper=pin(actual)))
 requests=[]
 for row in services:
  req=read(ROOT/row['positive']['path']);req['receiver']='another-carrier-with-similar-invariants'
  qp=D/'requests'/f"{row['id']}-wrong-receiver.json";put(qp,req)
  requests.append((row['id'],qp))
 def run(item):
  ident,qp=item;p=subprocess.run([sys.executable,'-B',str(actual),ident,str(qp)],cwd=ROOT,capture_output=True,timeout=290)
  out=json.loads(p.stdout);assert p.returncode==2 and out['status']=='guard-rejected' and out['automatic_promotions']==0,(ident,p.returncode,p.stdout,p.stderr)
  return dict(check=ident+'-actual-adapter-receiver-hostile',status='PASS',output=put(D/'outputs'/f'{ident}-actual-hostile.json',out))
 with ThreadPoolExecutor(max_workers=2)as pool:checks.extend(pool.map(run,requests))
 root=next(r for r in services if 'C49' in r['id'])
 proc=subprocess.run([sys.executable,'-B',str(actual),root['id'],str(ROOT/root['positive']['path'])],cwd=ROOT,capture_output=True,timeout=90)
 out=json.loads(proc.stdout);assert proc.returncode==0 and out['child_status']=='PASS'
 checks.append(dict(check='actual-root-adapter-positive-path',status='PASS',output=put(D/'outputs/root-actual-positive.json',out)))
 inputs=[pin(P/x)for x in ['root-inputs-v1/selected-records-input.json','root-inputs-v1/reviewed-record-receiver-qualifications.json','root-inputs-v1/completed-scoped-operands.json','root-inputs-v1/current-test-decisions.json','source-inputs-v1/source-identity-adjudication.json','source-inputs-v1/source-application-updates.json','service-inputs-v1/candidate-service-contracts.json','service-inputs-v1/service-specifications.json','service-inputs-v1/checked_services_v1.py']]
 result=dict(schema='Theory433IndependentNormalizedPublicationReview-v1',status='PASS-CANDIDATE-INTEGRATION',checks=checks,check_count=len(checks),inputs=inputs,rehearsal_review=pin(D/'helper-checks-v1.json'),automatic_promotions=0,canonical_mutation=False,mathematical_admission=False,installed_full_loader_validation_pending=True,wall_seconds=round(time.monotonic()-began,2))
 put(D/'normalized-checks-v1.json',result);print(json.dumps(dict(status=result['status'],checks=len(checks))))
if __name__=='__main__':main()

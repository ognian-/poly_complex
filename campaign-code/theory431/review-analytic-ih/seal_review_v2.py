from pathlib import Path
import json,hashlib,gzip,datetime,copy
D=Path('campaign-code/theory431/review-analytic-ih');A=Path('campaign-code/theory431/analytic');I=Path('campaign-code/theory431/integral-history')
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
x=json.load(open(D/'service-review-output-v1.json'));oldbad=next(r for r in x['rows'] if not r['pass_']);assert oldbad['service']=='npt' and oldbad['observed']=='REJECT'
y=copy.deepcopy(x);y['schema']='Theory431IndependentAnalyticIntegralServiceReview-v2';y['status']='PASS'
for r in y['rows']:
 if r['service']=='npt' and r['case']=='new-changed':
  r.update(request=pin(D/'npt-new-changed-request-v2.json'),output=pin(D/'npt-new-changed-output-v2.json'),expected='PASS',observed='PASS',returncode=0,pass_=True,seconds=None)
  r['command']=['bash','campaign-code/theory361/run-python.sh','campaign-code/theory431/analytic/npt_stationary_v1.py',str(D/'npt-new-changed-request-v2.json')]
  assert json.load(open(r['output']['path']))['status']=='PASS'
z=json.load(open(D/'recorder-independent-comparison-v1.json'));assert z['status']=='PASS' and z['new_pair']!=z['old_pair']
y['rows'].append(dict(service='joint-seven-rule-recorder',case='changed-consumed-first-bit',request=pin(D/'recorder-active-bit-changed-request-v1.json'),output=pin(D/'recorder-active-bit-changed-output-v1.json'),expected='PASS',observed='PASS',returncode=0,pass_=True,independent_original_machine_comparison=pin(D/'recorder-independent-comparison-v1.json')))
y['canonical_new_calls']=len(y['rows']);y['raw_new_CLI_calls_including_reviewer_error']=24;y['additional_direct_original_machine_execution']=1;y['reviewer_input_error']=dict(raw_receipt=pin(D/'service-review-output-v1.json'),error='Reviewer supplied unreduced corner_weight rational; strict service correctly rejected. Canonical equivalent succeeded. No candidate mutation.',raw_row=oldbad);del y['new_calls']
# Inspect all existing IH statuses and nested outcomes, rather than relying on counters.
ih=json.load(open(I/'public-service-checks-v1.json'));nested=[]
for r in ih['rows']:
 o=r['output'];expect='PASS' if r['exitcode']==0 else 'GUARD_REJECTED';assert o['status']==expect
 if r.get('child_expected') is not None:
  child=o['result']['original_result']['status'];assert child==r['child_expected'];nested.append(dict(case=r['name'],outer=o['status'],child=child))
y['inspected_IH_nested_outcomes']=nested
assert all(r['pass_'] for r in y['rows']);(D/'service-review-output-v2.json').write_text(json.dumps(y,indent=2)+'\n')
# Closing verification of the frozen upstream seal graphs.
seen=set();occ=0

def verify(v):
 global occ
 if isinstance(v,dict):
  if {'path','bytes','sha256'}<=v.keys():
   occ+=1;k=(v['path'],v['bytes'],v['sha256'])
   if k not in seen:
    seen.add(k);p=pin(v['path']);assert p['bytes']==v['bytes'] and p['sha256']==v['sha256'],v['path']
  for t in v.values():verify(t)
 elif isinstance(v,list):
  for t in v:verify(t)
for top in [A/'seal-v1.json',I/'advisory-packet-v1.json']:
 obj=json.load(open(top));verify(obj)
 for a in obj['artifacts']:
  p=Path(a['path'])
  if p.suffix=='.json':verify(json.load(open(p)))
  elif p.name.endswith('.json.gz'):verify(json.loads(gzip.decompress(p.read_bytes())))
assert occ==56929 and len(seen)==484
for fn in ['reconstruction-output-v1.json','log-cochain-output-v1.json','recorder-independent-comparison-v1.json','service-review-output-v2.json']:assert json.load(open(D/fn))['status']=='PASS'
effort=dict(schema='Theory431IndependentReviewEffort-v1',substantive_minutes_estimate=20,protected_source_execution_minutes=0,setup_engineering_minutes_estimate=4,method='Coarse retrospective active-agent estimate with roughly35percent uncertainty; waits/CPU time excluded. Review reconstructs existing candidates, so no fresh protected paper-to-execution credit.',automatic_promotions=0);(D/'effort-v1.json').write_text(json.dumps(effort,indent=2)+'\n')
packet=dict(schema='Theory431IndependentAnalyticIntegralReview-v1',status='PASS-WITH-EXPLICIT-GUARDS',reviewed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),decision='Guarded acceptance for root adjudication; no mathematical defect found within this bounded review.',scope=['analytic431 sealed version2, nine mathematical families and nine separately callable services','integral-history431 sealed version1, nine families and two separately callable services'],reviewer='fresh independent skeptical analytic/integral reviewer',source_seals=[pin(A/'seal-v1.json'),pin(I/'advisory-packet-v1.json')],integrity=dict(pin_occurrences=occ,unique_pin_versions=len(seen),frozen_analytic_CLI_checks=72,frozen_IH_CLI_checks=15,closing_pin_graph_unchanged=True),new_executions=dict(canonical_fresh_CLI_calls=23,raw_CLI_calls_including_reviewer_input_error=24,independent_original_machine_execution=1,actual_cochain_evaluations=6888,new_actual_high_arity_checks=8,DGR_fibers=3,DGR_X_specializations_each=2),findings=[{'id':'DGR-Prym-original-marking','decision':'ACCEPT-SCOPED','authority':'independent exact matrix/traces plus reviewed geometric proof; exact beta normalization with numerical corroboration','residual':'Chosen compact CM3 only; O(D), source surface coordinates, old full Jac(C) basis, deleted arrangement and CM15 map remain.'},{'id':'all-arity-history','decision':'ACCEPT-SCOPED','authority':'reviewed universal conilpotent induction; independent arity6/7 checks','residual':'QQ only; no integral/positive/cyclic/filtered/metric/native or physical comparison.'},{'id':'cohomology-log','decision':'ACCEPT-SCOPED','authority':'6888 direct marked-cycle evaluations, exact exterior minors and chart identities','residual':'Inherited rational MHS splitting assumed; global filtered chain gluing remains.'},{'id':'Work2-counterexample','decision':'ACCEPT-EXACT-FEASIBILITY','authority':'All85 exact equations and norm bound independently checked','residual':'First wall and globally winning next sector remain.'},{'id':'finite-detector','decision':'ACCEPT-SOURCE-MECHANISM-ONLY','authority':'primary lemma read; actual scalar perfect-complex specialization and nonroot differential','residual':'No singular crystalline/Nygaard or solid-limit identification.'},{'id':'remaining-families','decision':'ACCEPT-WITH-RECORDED-GUARDS','authority':'written proof review, frozen evidence inspection and fresh changed/hostile execution','residual':'See review-v1.md; no full parent closures or automatic source theorem transfer.'}],reviewer_error=dict(noncanonical_NPT_rational_preserved=True,canonical_retry_passed=True,candidate_defect=False),scope_version_qualification='Frozen CM service retains older original-marking residual; v2 written comparison is a separate producer and must be attributed separately.',automatic_promotions=0,root_sole_adjudicator=True,atlas_mutated=False,native_added=0,formal_kernel_proofs=0,full_parent_closures=0,artifacts=[])
for p in sorted(D.iterdir()):
 if p.is_file() and p.name!='review-packet-v1.json':packet['artifacts'].append(pin(p))
(D/'review-packet-v1.json').write_text(json.dumps(packet,indent=2)+'\n');print('PASS sealed',len(packet['artifacts']),'artifacts',occ,'pins',len(seen),'versions')

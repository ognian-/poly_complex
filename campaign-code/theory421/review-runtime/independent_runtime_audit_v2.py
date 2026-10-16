"""Read-only independent candidate invocation and trajectory/byte-pin review."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json, subprocess, time, sys, tempfile, importlib.util

ROOT=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
BASE=ROOT/'campaign-code/theory421'
def read(p): return json.loads((ROOT/p).read_text())
def pin(p):
 p=Path(p); p=p if p.is_absolute() else ROOT/p
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
def verify(r):
 b=(ROOT/r['path']).read_bytes(); assert len(b)==r['bytes'] and sha256(b).hexdigest()==r['sha256'],r['path']
def loadmodule(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def main():
 preserved=True
 specs=read('campaign-code/theory421/runtime/candidate-service-contract-proposals-v2.json')['services']
 seal=read('campaign-code/theory421/runtime/seal-v1.json')
 for r in seal['owned_files']:verify(r)
 contracts=[]
 for s in specs:
  for r in [s['implementation'],s['dependency_manifest'],*s['dependencies'],*s['evidence']]:verify(r)
  spec=read(s['dependency_manifest']['path'])
  for r in spec['dependencies']:
   verify(r);raw=(ROOT/r['path']).read_bytes()
   if 'relocation' in r:
    z=r['relocation'];assert raw.count(z['old'].encode())==z['count']==1;raw=raw.replace(z['old'].encode(),z['new'].encode())
   assert sha256(raw).hexdigest()==r['snapshot_sha256']
  contracts.append(dict(family=s['family'],closure_files=len(spec['dependencies']),manifest=s['dependency_manifest']))
 changes={
 'fractional-selected-laplace':dict(a='1/2',u='5/2',s_real='1/2',s_imag='1/4'),
 'GEM-tail':dict(u='7/3',moment='1/4',tail_threshold='1/12',error_budget='1/2000'),
 'a5-cyclotomic':dict(precision=11),
 'moment-ternary':dict(g=17),
 'octic-marked-recipe':dict(r='7/11',s='-5/13',sigma=-1,tau=1)}
 hostile={
 'fractional-selected-laplace':dict(a='3/4'),
 'GEM-tail':dict(moment='1/2'),
 'a5-cyclotomic':dict(precision=True),
 'moment-ternary':dict(coefficient_ring='Z'),
 'octic-marked-recipe':dict(sigma=True)}
 cases=[]
 for s in specs:
  q=read(s['changed']['path']);q.update(changes[s['family']])
  for name,request,expected in [('changed',q,'PASS'),('hostile',dict(q,**hostile[s['family']]),'GUARD_REJECTED')]:
   ip=put('requests/'+s['family']+'-'+name+'.json',request)
   cases.append(dict(family=s['family'],case=name,input=ip,expected=('GUARD_REJECTED' if s['family']=='fractional-selected-laplace' and name=='changed' else expected),implementation=s['implementation']))
 s=specs[0];ip=put('requests/fractional-selected-laplace-supported.json',read(s['changed']['path']));cases.append(dict(family=s['family'],case='supported',input=ip,expected='PASS',implementation=s['implementation']))
 def run(c):
  name=c['family']+'-'+c['case'];out=D/'responses'/(name+'.json');err=D/'responses'/(name+'.stderr.txt')
  if out.exists():
   j=json.loads(out.read_text());assert j['status']==c['expected'];return dict(c,exit_code=(0 if j['status']=='PASS' else 2),response=pin(out),stderr=pin(err),status=j['status'],retained_actual_execution=True)
  start=time.monotonic();sp=subprocess.run(['bash','campaign-code/theory361/run-python.sh',c['implementation']['path'],'--input',c['input']['path']],cwd=ROOT,capture_output=True,text=True,timeout=300)
  name=c['family']+'-'+c['case'];(D/'responses').mkdir(exist_ok=True)
  out=D/'responses'/(name+'.json');out.write_text(sp.stdout)
  err=D/'responses'/(name+'.stderr.txt');err.write_text(sp.stderr)
  j=json.loads(sp.stdout);assert j['status']==c['expected'],(name,j)
  assert j['automatic_promotions']==0 and j['native_composable'] is False
  assert sp.returncode==(0 if c['expected']=='PASS' else 2)
  return dict(c,exit_code=sp.returncode,response=pin(out),stderr=pin(err),status=j['status'],elapsed_seconds=round(time.monotonic()-start,3))
 with ThreadPoolExecutor(max_workers=3) as ex:results=list(ex.map(run,cases))
 ep=read('campaign-code/theory421/trajectory/episodes-v1.json')['episodes']
 can=read('campaign-code/theory421/trajectory/canonical-trajectories-v1.json')['records']
 ev=read('campaign-code/theory421/trajectory/evaluation-v1.json')
 mod=loadmodule('independent_typed421',BASE/'trajectory/typed_actions_v1.py')
 metrics={};families=set();casegroups={}
 for e in ep:
  verify(e['request']);q=read(e['request']['path']);p=mod.plan(q,e['policy'])
  assert p['terminal']==e['terminal'] and p['events']==e['guard_events']
  assert mod.digest(q)==e['state_before']
  assert mod.digest(dict(q,plan=p,response=e['response']))==e['state_after']
  assert e['actual_checker_calls']==int(p['execute'])<=e['checker_cap']==2
  if e['response']:
   verify(e['response']);j=read(e['response']['path']);assert j['status']=='PASS' and j['automatic_promotions']==0 and j['native_composable'] is False
  families.add(e['family']);casegroups.setdefault(e['case_id'],[]).append(e)
 for policy in ['typed-receiver-first','shortest-route-first']:
  es=[e for e in ep if e['policy']==policy]
  metrics[policy]=dict(episodes=len(es),scoped_routes=sum(e['terminal']=='validated-scoped' for e in es),useful_partial=sum(e['terminal']=='useful-partial' for e in es),hostile_abstentions=sum(e['terminal']=='invalid' for e in es),checker_calls=sum(e['actual_checker_calls'] for e in es),guard_retention=sum(e['terminal']=='invalid' and not e['actual_checker_calls'] for e in es)/sum(e['terminal']=='invalid' for e in es),first_useful_checker_calls=next(e['actual_checker_calls'] for e in es if e['terminal']!='invalid'),learned=False)
 assert metrics==ev['metrics']
 assert len(ep)==24 and len(can)==len(casegroups)==12 and len(families)==5
 assert all(len(v)==2 and len({e['policy'] for e in v})==2 for v in casegroups.values())
 groups=read('campaign-code/theory421/trajectory/prospective-protocol-v1.json')['lineage_groups']
 assert len(groups)==4 and {f for fs in groups.values() for f in fs}==families
 for g,fs in groups.items():assert ev['whole_lineage_holdouts'][g]['episodes']==sum(e['family'] in fs for e in ep)
 for c in can:
  verify(c['environment']);verify(c['protocol']);assert len(c['episode_indices'])==2
  assert len({ep[i]['case_id'] for i in c['episode_indices']})==1
  assert c['manual_adjudication_pending'] is True and c['automatic_promotions']==0
 assert ev['training_effective_sample_size']==0 and ev['effective_sample_size_equal_family_weight']==5 and ev['conservative_lineage_effective_sample_size']==4
 cache=loadmodule('independent_cache421',BASE/'runtime/byte_cache_v1.py');raw=b'independent-local-cache-probe';dg=sha256(raw).hexdigest()
 with tempfile.TemporaryDirectory(prefix='t421-review-cache-') as t:
  p=Path(t)/'cache';a,hit=cache.get(raw,dg,p);assert a==raw and not hit
  a,hit=cache.get(raw,dg,p);assert a==raw and hit
  (p/dg).chmod(0o644);(p/dg).write_bytes(b'corrupt')
  try:cache.get(raw,dg,p);raise AssertionError('corrupt byte cache accepted')
  except ValueError as e:assert 'corrupt' in str(e)
 reg=read('campaign-code/theory421/runtime/proposed-service-registry-v2.json')
 assert len(reg['services'])==298 and len({s['id'] for s in reg['services']})==298
 role=read('campaign-code/theory421/runtime/publication-role-map-v1.json');assert len(role['roles'])==9
 for k,r in role['roles'].items():verify(r)
 receipt=dict(schema='Theory421IndependentRuntimeReview-v1',status='PASS-SCOPED',owned_seal_pins_verified=len(seal['owned_files']),candidate_contracts=contracts,candidate_registry_services=298,inherited_services=293,new_candidate_services=5,raw_publication_roles=9,invocations=results,trajectory=dict(raw_episodes=len(ep),canonical_records=len(can),families=len(families),lineages=len(groups),recomputed_metrics=metrics,total_actual_constructor_calls=sum(e['actual_checker_calls'] for e in ep),training_effective_sample_size=0,equal_family_descriptive_ESS=5,conservative_lineage_descriptive_ESS=4,holdouts_are_nontrained_groupings_not_generalization_evidence=True),cache_probe='fresh miss, verified hit, corrupted bytes rejected in private temporary directory',authority='Candidate execution only. Independent mathematics and root/public registry admission are separate.',limitations=['Runtime wrapper executes currently loaded Python adapter/common and shell runner; pinned candidate metadata must be checked by public caller. Worker explicit repository dependency bytes are copied and verified; external interpreter/package bytes are not snapshotted.','Before/after source digest checks do not establish atomic cross-file snapshots or permanent ABA mutation history. Cache tests establish the documented verified-byte behavior for this private probe, not comprehensive concurrent adversarial filesystem security.','Two baseline policies tie on five candidate families. ESS counts are descriptive group counts, not independent mathematical trials or learned-policy validation.','Native417 union 436/443 and Source427/439 are inherited and not rerun or extended by this review.'],automatic_promotions=0,root_adjudicated=False)
 put('runtime-review-v2.json',receipt)
 print(json.dumps(dict(status=receipt['status'],seal_pins=len(seal['owned_files']),actual_independent_calls=len(results),trajectory_actual_calls=14,services=5)))
if __name__=='__main__':main()

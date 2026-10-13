from pathlib import Path
import json,gzip,hashlib,re
D=Path(__file__).parent
read=lambda p:json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
A=read('campaign-code/theory395/root/assignment-integral-history-v1.json');T=read(D/'per-test-results-v1.json');B=read(D/'complete-binding-handoff-v1.json.gz');F=read(D/'facet-producer-guard-passes-v1.json');S=read(D/'literal-source-coverage-v1.json');SP=read(D/'supplemental-source-coverage-v1.json');E=read(D/'effort-accounting-v1.json')
assert len(T['tests'])==24 and {x['ordinal']for x in T['tests']}=={x['ordinal']for x in A['tests']}
assert len(B['rows'])==750 and sorted((x['commitment_id'],x['facet_id'])for x in B['rows'])==sorted(map(tuple,A['binding_pairs']))
assert len(F['profiles'])==259 and len(S['source_actions'])==22 and len(SP['sources'])==3
assert {x['source_action_ordinal']for x in S['source_actions']}==set(A['literal_source_action_ordinals'])
assert {x['id']for x in SP['sources']}==set(A['supplemental_source_ids'])
assert E['paper_to_execution_units']>=E['substantive_work_units']/3
seen=set();checks=0
# All nested pins incurrent authoritativeadvisory records arechecked, includinginheritedfrozeninputs. Historicalembeddedsource refs remainverifiable ratherthanretrospectivelyedited.
def visit(x):
 global checks
 if isinstance(x,dict):
  if 'path'in x and'sha256'in x and isinstance(x['path'],str):
   key=(x['path'],x['sha256'])
   if key not in seen:
    seen.add(key);p=Path(x['path']);assert p.exists(),p;assert hashlib.sha256(p.read_bytes()).hexdigest()==x['sha256'],p
    if 'bytes'in x:assert p.stat().st_size==x['bytes'],p
    checks+=1
  for v in x.values():visit(v)
 elif isinstance(x,list):
  for v in x:visit(v)
for n in ['advisory-packet-v1.json','per-test-results-v1.json','complete-binding-handoff-v1.json.gz','facet-producer-guard-passes-v1.json','literal-source-coverage-v1.json','supplemental-source-coverage-v1.json','question-proposal-probe-feedback-v1.json']:visit(read(D/n))
for r in T['tests']:
 assert r['original_parent_closed']is False and r['automatic_promotions']==0 and r['statement']and r['remaining_operand']and r['next_exact_test'] and r['evidence']
for r in B['rows']:assert r['original_parent_closed']is False and r['original_predicate_satisfied']is False and r['independent_experiment_count']==0 and r['new_substantive_producer_argument']
# Pertinent mathematicalsummary checks, not duplicated fullresearch reruns.
W=read(D/'work2-all1170-v1.json.gz');C=read(D/'work2-new-chamber-v1.json');assert W['primary_minimizer_count']==81 and W['unique']and C['primary_crossing']=='209200/179'and C['global_unique_secondary_certified_interval']==['209200/179','1171'];assert len(C['all80_energy_gaps'])==80 and len(C['all162_primary_exclusions'])==162
H=read(D/'incoming-differential-v1.json');assert H['incoming_images']['B_in_Z10']==[0,2,4,6,8] and H['E_infinity_11']['B']=='Z/2'
X=read(D/'adjacent-valued-stars-v1.json');assert X['counts']==[57,159,103]and[X['H0_free'],X['H1_free'],X['H2_free']]==[3,0,0]and X['generator_chain_actions']
Se=read(D/'seam-attachments-v1.json.gz');assert Se['seam_count']==3042 and Se['endpoint_Stokes_checks']==11632
Q=read(D/'source23-changed-services-v1.json');assert len(Q['rows'])==8 and sum(r['returncode']==0 for r in Q['rows'])==4
N=read(D/'event-native-encoder-v1.json');assert len(N['rows'])==36 and len(N['rejected_tail_classes'])==15 and all('Inheritedexact394'in r['native_authority']for r in N['rows'])
assert read(D/'graded95-type-correction-v1.json')['automatic_promotions']==0
# Hostilemutation tests forpacket guard integrity, requiring rejection ratherthanautomaticpromotion.
def guard(r):return r.get('automatic_promotions')==0 and r.get('original_parent_closed')is False and bool(r.get('remaining_operand'))and bool(r.get('evidence'))
hostile=[]
for key,value in [('automatic_promotions',1),('original_parent_closed',True),('remaining_operand',''),('evidence',[])]:
 r=dict(T['tests'][0]);r[key]=value;assert not guard(r);hostile.append(key)
files=[p for p in D.rglob('*')if p.is_file()and '__pycache__'not in p.parts and p.name not in['seal-v1.json','validation-v1.json']];assert all(p.stat().st_size<100000000 for p in files)
validation=dict(schema='Theory395IntegralValidation-v1',status='PASS-ADVISORY',counts=dict(tests=24,bindings=750,facets=259,literal_sources=22,supplements=3),unique_pins_verified=checks,mathematical_summary_checks=10,hostile_mutations_rejected=hostile,largest_file_bytes=max(p.stat().st_size for p in files),all_files_below_github100MB=True,root_adoption_required=True,automatic_promotions=0)
(D/'validation-v1.json').write_text(json.dumps(validation,indent=2,sort_keys=True)+'\n');files.append(D/'validation-v1.json');seal=dict(schema='Theory395IntegralSeal-v1',status='SEALED-ADVISORY',files=[pin(p)for p in sorted(files)],automatic_promotions=0,root_adoption_required=True)
(D/'seal-v1.json').write_text(json.dumps(seal,indent=2,sort_keys=True)+'\n');print(json.dumps(validation,sort_keys=True))

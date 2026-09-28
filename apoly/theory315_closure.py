"""Freeze closure only after validated publication is committed."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def close():
 v=read('theory315-validation.json')
 for key in ('publication','mathematics_tests','formal','policy','trajectories','halo','runtime',
             'mechanisms','source_adjudication','blind','corpus','main_integration','staging_clarifications',
             'operational_clarifications','cache_recovery'):
  r=v[key];assert pin(r['path'])==r,key
 for r in v['commands']+v['independent_reviews']:assert pin(r['path'])==r
 tests=read('theory315-tests.json')
 counts=[int(re.search(r'Ran (\d+) tests',r['output']).group(1)) for r in tests['runs']]
 assert counts==[68,11] and all(r['exit_code']==0 and r['output'].rstrip().endswith('OK') for r in tests['runs'])
 formal=read('theory315-formal.json');assert formal['kernel_count']==5
 assert all(r['exit_code']==0 and 'sorryAx' not in r['output'] for r in formal['runs'])
 pub=read('theory315-publication.json');assert (pub['work_addresses'],pub['grammar_added'],pub['coordinates_added'])==(40,20,15)
 policy=read('theory315-policy.json');assert policy['origin_family_count']==7 and policy['raw_episodes']==23
 assert not policy['training_enabled'] and policy['automatic_promotions']==0
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 assert subprocess.check_output(['git','show',head+':theory315-validation.json'],cwd=ROOT)==(ROOT/'theory315-validation.json').read_bytes()
 names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
 def selected(p):
  if not p or p=='theory315-closure.json' or '__pycache__' in p:return False
  if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
  if any(s in p for s in ('theory315','Theory315','t315-')):return True
  m=re.fullmatch(r'work-(\d+)\.md',p)
  return bool(m and 40280<=int(m[1])<=40319)
 pins=[pin(p) for p in sorted(set(names)) if selected(p) and (ROOT/p).is_file()]
 assert sum(bool(re.fullmatch(r'work-\d+\.md',r['path'])) for r in pins)==40
 install('theory315-closure.json',json_data({'schema':'Theory315Closure-v1',
  'baseline_commit':'6ad629b9e1cdc4e23a3ef273299922ff79f950f2','planning_commit':'d2fcfc08c',
  'mathematics_commit':'89eefbe9b','validated_publication_commit':head,'work_range':[40280,40319],
  'evidence_pins':pins,'publication':pub,'Python_tests':{'campaign':68,'common_operator':11,'failures':0,'skips':0},
  'Lean_kernels':5,'CLI_checks':len(v['commands']),'native_constructed_results':9,'native_hostiles_and_budget_stops':14,
  'active_policy_receipt':v['policy'],'active_trajectories':v['trajectories'],'active_halo_receipt':v['halo'],
  'discoveries':{'mixed_native_Gram':'4096*d_s*d_t*I2 at supplied special fibres',
   'degree3_census':{'affine':6,'distinct_square_parameters':5,'projective_length':12,'infinity_length':6},
   'coherent_relative_Work2':'two-face cup-one cap repairs the full relative-chain differential',
   'varying_f1':'full bounded Hom recurrence and all-arity dilation family',
   'filtered_transfer':'same-object two-filtered commutative contraction with all-arity naturality',
   'primitive_ports':[2131,474,5,2171,22],
   'Grushin':'actual Fourier-Hermite decomposition with retained zero mode and epsilon² norm-resolvent bound',
   'RDIC_module':'(p L-infinity[0,1])^8 of trace8t; balanced square64t',
   'octonionic_law_spectrum':{'0':14,'8':1,'20':7,'24':35,'36':7},
   'derivation_trace':'14t','multiplicative_fold_scale':'91/125'},
  'recurring_lanes':{
   'blind_halo':'fresh paired passes for all four clients plus independent orthogonal pass before source exposure',
   'corpus':'three post-blind source/adapter packets, read-only mirror; no downloads',
   'orthogonal':'independently proposed cup-one coherence; octonionic noncentral hostile and spectral reconstruction',
   'independent_review':'seven mathematical/service/publication review documents plus selective formal review',
   'search':'24 source contacts adjudicated; ten primitives and two composed paths; no new record bindings',
   'trajectory':'23 episodes grouped into7 origins; all executions post-proof; two full questions pre-proof; no training gain',
   'unchanged_clients':'all15 broad obligations open; condensed-perfectoid no-change; other prerequisites scoped; AC untriggered',
   'deferred':'three-face coherence, common-field cycle descent, geometric DB identification, nonlinear G2 repair and unbounded benchmark proofs'},
  'authority':'written proof, exact computation, independent reconstruction, primary-source premises and five Lean kernels remain distinct',
  'successor':'theory315-successor-seed.md','all_fifteen_broad_obligations_open':True,
  'authorized_continuation_position':'one requested extended campaign; no automatic next campaign',
  'all_required_bounded_work_complete':True,'automatic_promotions':0}))
 print('PASS Theory315 closure',len(pins),'pins',flush=True)
if __name__=='__main__':close()

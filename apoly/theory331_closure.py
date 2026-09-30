"""Close only the committed, validated bounded campaign; retain every open front."""
import json, re, subprocess
from theory257_adjudication import ROOT, file_sha, install, json_data

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def need(c,m):
 if not c:raise ValueError(m)
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()

def close():
 v=read('theory331-validation.json');run=read('theory331-validation-runs.json')
 need(v['schema']=='Theory331Validation-v1' and v['automatic_promotions']==0,'validation authority')
 need((v['work_count'],v['schema_count'],v['coordinates_added'],v['formal_kernel_count'],v['actual_CLI_recipes'])==(27,18,11,7,24),'bounded scope incomplete')
 need(run['status']=='passed' and run['frozen_final_receipt'] and v['Python_tests']==run['actual_total_test_count']==82,'actual tests')
 for key in ('publication','executed_runs','integration_validator','runtime_dependencies','authority_review','corpus','policy','current_config','cache'):
  r=v[key];need(file_sha(ROOT/r['path'])==r['sha256'],'changed validated input '+r['path'])
 for r in run['source_pins']:need(file_sha(ROOT/r['path'])==r['sha256'],'changed execution input '+r['path'])
 from theory331_services import verify
 verify()
 head=git('rev-parse','HEAD')
 need(subprocess.check_output(['git','show',head+':theory331-validation.json'],cwd=ROOT)==(ROOT/'theory331-validation.json').read_bytes(),'commit validation before closure')
 pub=read('theory331-publication-v1.json');spec=read('theory331-publication-spec-v2.json')
 need((len(spec['works']),len(spec['schemas']),len(spec['coordinates']))==(27,18,11),'scope drift')
 need(pub['current']==read('search-current.json')['data'],'current route drift')
 required=('theory331-publication-review.md','theory331.md','theory331-successor-seed.md')
 for p in required:need((ROOT/p).is_file(),'missing synthesis '+p)
 paths=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
 def selected(p):
  if not p or p=='theory331-closure.json' or '__pycache__' in p:return False
  if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
  if any(s in p for s in ('theory331','Theory331','t331-')):return True
  m=re.fullmatch(r'work-(\d+)\.md',p);return bool(m and 40841<=int(m[1])<=40867)
 evidence=[pin(p) for p in sorted(set(paths)) if selected(p) and (ROOT/p).is_file()]
 need(sum(bool(re.fullmatch(r'work-\d+\.md',r['path'])) for r in evidence)==27,'work recovery layer')
 result={'schema':'Theory331Closure-v1','baseline_commit':read('theory331-baseline.json')['commit'],
  'planning_commit':git('log','-1','--format=%H','--','theory331-baseline.json'),
  'validated_publication_commit':head,'work_range':[40841,40867],'evidence_pins':evidence,
  'validation':pin('theory331-validation.json'),'synthesis':pin('theory331.md'),
  'successor':pin('theory331-successor-seed.md'),'publication':pub,
  'Python_tests':{'campaign':71,'common_operator':11,'failures':0},'Lean_kernels':7,
  'actual_CLI_recipes':24,'new_native_constructors':5,'native_analyses':14,
  'hostile_guard_or_budget_rejections':11,'recursive_sketch_families':10,
  'recurring_lanes':{
   'fresh_blind_four_client_halo':'ran; one fresh combined sentinel sequenced before source conditioning',
   'conditioned_halo':'ran; actual scoped advances, discrete-Lie no-change',
   'read_only_corpus_observatory':'ran; fresh conditioned source readers plus disclosed reused specialists',
   'orthogonal_reopening_and_source_challenge':'ran; fresh runtime critic and reused independent scheme/derived-limit challenges',
   'trajectory_policy':'exported/evaluated; 35 raw episodes, five conservative origins, independence unknown',
   'training_RL_weights':'no-op; readiness gate closed, no learned gains measured',
   'selective_Lean':'ran; seven algebraic/logical kernels only'},
  'broad_benchmark_discharges':0,'standing_hard_gates_open':15,
  'source_mirror_modified':False,'automatic_promotions':0,
  'bounded_requested_scope_complete':True,
  'remaining_global_mathematics':'full Hodge exhaustion and arbitrary cycle producers; ambient nonexact correction and global regulator normalization; general overlap/all-arity descent; normalization-component/five-chain emission; global Kummer boundary gluing; stronger-topology and solid/perfectoid coefficient comparison'}
 install('theory331-closure.json',json_data(result));print('PASS final closure',len(evidence),'evidence pins')
 return result

if __name__=='__main__':close()


"""Close only the committed, validated bounded campaign; retain every open front."""
import json, re, subprocess
from theory257_adjudication import ROOT, file_sha, install, json_data

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def need(c,m):
 if not c:raise ValueError(m)
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()

def close():
 v=read('theory330-validation.json');run=read('theory330-validation-runs.json')
 need(v['schema']=='Theory330Validation-v1' and v['automatic_promotions']==0,'validation authority')
 need((v['work_count'],v['schema_count'],v['coordinates_added'],v['formal_kernel_count'],v['actual_CLI_recipes'])==(31,21,11,7,16),'bounded scope incomplete')
 need(run['status']=='passed' and run['frozen_final_receipt'] and v['Python_tests']==run['actual_total_test_count']==68,'actual tests')
 for key in ('publication','executed_runs','integration_validator','runtime_dependencies','authority_review','corpus','policy','current_config','cache'):
  r=v[key];need(file_sha(ROOT/r['path'])==r['sha256'],'changed validated input '+r['path'])
 for r in run['source_pins']:need(file_sha(ROOT/r['path'])==r['sha256'],'changed execution input '+r['path'])
 from theory330_services import verify
 verify()
 head=git('rev-parse','HEAD')
 need(subprocess.check_output(['git','show',head+':theory330-validation.json'],cwd=ROOT)==(ROOT/'theory330-validation.json').read_bytes(),'commit validation before closure')
 pub=read('theory330-publication-v1.json');spec=read('theory330-publication-spec-v1.json')
 need((len(spec['works']),len(spec['schemas']),len(spec['coordinates']))==(31,21,11),'scope drift')
 need(pub['current']==read('search-current.json')['data'],'current route drift')
 required=('theory330-publication-review.md','theory330.md','theory330-successor-seed.md')
 for p in required:need((ROOT/p).is_file(),'missing synthesis '+p)
 paths=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
 def selected(p):
  if not p or p=='theory330-closure.json' or '__pycache__' in p:return False
  if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
  if any(s in p for s in ('theory330','Theory330','t330-')):return True
  m=re.fullmatch(r'work-(\d+)\.md',p);return bool(m and 40810<=int(m[1])<=40840)
 evidence=[pin(p) for p in sorted(set(paths)) if selected(p) and (ROOT/p).is_file()]
 need(sum(bool(re.fullmatch(r'work-\d+\.md',r['path'])) for r in evidence)==31,'work recovery layer')
 result={'schema':'Theory330Closure-v1','baseline_commit':read('theory330-baseline.json')['commit'],
  'planning_commit':git('log','-1','--format=%H','--','theory330-baseline.json'),
  'validated_publication_commit':head,'work_range':[40810,40840],'evidence_pins':evidence,
  'validation':pin('theory330-validation.json'),'synthesis':pin('theory330.md'),
  'successor':pin('theory330-successor-seed.md'),'publication':pub,
  'Python_tests':{'campaign':57,'common_operator':11,'failures':0},'Lean_kernels':7,
  'actual_CLI_recipes':16,'new_native_constructors':5,'native_analyses':12,
  'hostile_guard_or_budget_rejections':9,'recursive_sketch_families':10,
  'recurring_lanes':{
   'fresh_blind_four_client_halo':'ran; one fresh combined sentinel sequenced before source conditioning',
   'conditioned_halo':'ran; actual scoped advances, discrete-Lie no-change',
   'read_only_corpus_observatory':'ran; fresh conditioned source readers plus disclosed reused specialists',
   'orthogonal_reopening_and_source_challenge':'ran; fresh source skeptic and derived-limit challenge',
   'trajectory_policy':'exported/evaluated; 31 raw episodes, five conservative origins, independence unknown',
   'training_RL_weights':'no-op; readiness gate closed, no learned gains measured',
   'selective_Lean':'ran; seven algebraic/logical kernels only'},
  'broad_benchmark_discharges':0,'standing_hard_gates_open':15,
  'source_mirror_modified':False,'automatic_promotions':0,
  'bounded_requested_scope_complete':True,
  'remaining_global_mathematics':'full cycle exhaustion and effective Chow relations; ambient regulator normalization; actual overlap descent; finite trace triangulation; boundary-flux/global Green gluing; declared topological/solid/perfectoid coefficient comparison'}
 install('theory330-closure.json',json_data(result));print('PASS final closure',len(evidence),'evidence pins')
 return result

if __name__=='__main__':close()

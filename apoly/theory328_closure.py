"""Close only after complete validated publication is committed, main invoked."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def require(c,m):
 if not c:raise ValueError(m)
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
def close():
 v=read('theory328-validation.json');run=read('theory328-validation-runs.json')
 require(v['schema']=='Theory328Validation-v1' and v['automatic_promotions']==0,'wrong validation')
 require((v['work_count'],v['schema_count'],v['coordinates_added'],v['Python_tests'],v['formal_kernel_count'],v['actual_CLI_recipes'])
         ==(33,25,14,70,8,15),'incomplete validated scope')
 for key in ('publication','executed_runs','runtime_dependencies','authority_review','corpus','policy','current_config','cache'):
  row=v[key];require(file_sha(ROOT/row['path'])==row['sha256'],'changed validated input '+row['path'])
 require(run['status']=='passed' and run['frozen_final_receipt'] and run['actual_total_test_count']==70,'not a final executed receipt')
 for row in run['source_pins']:
  require(file_sha(ROOT/row['path'])==row['sha256'],'changed execution source '+row['path'])
 from theory328_services import verify
 verify()
 for p in ('theory328-publication-review.md','theory328-completion-audit.md','theory328.md','theory328-successor-seed.md'):
  require((ROOT/p).is_file(),'missing final review '+p)
 head=git('rev-parse','HEAD')
 require(subprocess.check_output(['git','show',head+':theory328-validation.json'],cwd=ROOT)
         ==(ROOT/'theory328-validation.json').read_bytes(),'commit validation before closing')
 spec=read('theory328-publication-spec.json');pub=read('theory328-publication-v1.json')
 require((len(spec['works']),len(spec['schemas']),len(spec['coordinates']))==(33,25,14),'scope drift')
 require(pub['current']==read('search-current.json')['data'],'current data drift')
 paths=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
 def selected(p):
  if not p or p=='theory328-closure.json' or '__pycache__' in p:return False
  if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
  if any(s in p for s in ('theory328','Theory328','t328-')):return True
  m=re.fullmatch(r'work-(\d+)\.md',p);return bool(m and 40753<=int(m[1])<=40785)
 pins=[pin(p) for p in sorted(set(paths)) if selected(p) and (ROOT/p).is_file()]
 require(sum(bool(re.fullmatch(r'work-\d+\.md',r['path'])) for r in pins)==33,'work layer incomplete')
 baseline=read('theory328-baseline.json')
 result={'schema':'Theory328Closure-v1','baseline_commit':baseline['commit'],
  'planning_commit':git('log','-1','--format=%H','--','theory328-baseline.json'),
  'validated_publication_commit':head,'work_range':[40753,40785],'evidence_pins':pins,
  'validation':pin('theory328-validation.json'),'synthesis':pin('theory328.md'),
  'successor':pin('theory328-successor-seed.md'),'publication':pub,
  'Python_tests':{'campaign':59,'common_operator':11,'failures':0},
  'Lean_kernels':8,'actual_CLI_recipes':15,'new_native_constructors':9,
  'native_analyses':16,'hostile_guard_or_budget_rejections':13,'recursive_sketch_families':9,
  'recurring_lanes':{'blind_four_client_halo':'ran','conditioned_halo':'ran',
   'read_only_corpus_observatory':'ran;7 pinned preprint families and primary premises',
   'orthogonal_reopening_and_cross_review':'ran','trajectory_policy':'evaluated/exported;training gate closed',
   'training_RL_weights':'no-op;readiness absent','selective_Lean':'ran;algebra kernels only'},
  'broad_benchmark_discharges':0,'standing_hard_gates_open':15,'source_mirror_modified':False,
  'automatic_promotions':0,'bounded_requested_scope_complete':True,
  'remaining_global_mathematics':'general cycle producer surjectivity, full arbitrary target comparison, native bounding chains, normalized regulator, enhanced singular and same-carrier geometric comparisons'}
 install('theory328-closure.json',json_data(result));print('PASS final closure',len(pins),'evidence pins')
 return result
if __name__=='__main__':close()

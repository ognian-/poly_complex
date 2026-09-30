"""Main-only closure after validated publication is committed."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def require(c,m):
 if not c:raise ValueError(m)
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
def close():
 v=read('theory329-validation.json');run=read('theory329-validation-runs.json')
 require(v['schema']=='Theory329Validation-v1' and v['automatic_promotions']==0,'wrong validation')
 require((v['work_count'],v['schema_count'],v['coordinates_added'],v['formal_kernel_count'],v['actual_CLI_recipes'])
         ==(24,20,10,8,12),'incomplete validated scope')
 require(v['Python_tests']==run['actual_total_test_count']>=65,'missing actual test inventory')
 for key in ('publication','executed_runs','integration_validator','runtime_dependencies','authority_review','corpus','policy','current_config','cache'):
  row=v[key];require(file_sha(ROOT/row['path'])==row['sha256'],'changed validated input '+row['path'])
 require(run['status']=='passed' and run['frozen_final_receipt'],'not final executed receipt')
 for row in run['source_pins']:
  require(file_sha(ROOT/row['path'])==row['sha256'],'changed execution source '+row['path'])
 from theory329_services import verify
 verify()
 for p in ('theory329-publication-review.md','theory329-completion-audit.md','theory329.md','theory329-successor-seed.md'):
  require((ROOT/p).is_file(),'missing final review '+p)
 head=git('rev-parse','HEAD')
 require(subprocess.check_output(['git','show',head+':theory329-validation.json'],cwd=ROOT)
         ==(ROOT/'theory329-validation.json').read_bytes(),'commit validation before closing')
 spec=read('theory329-publication-spec-v2.json');pub=read('theory329-publication-v1.json')
 require((len(spec['works']),len(spec['schemas']),len(spec['coordinates']))==(24,20,10),'scope drift')
 require(pub['current']==read('search-current.json')['data'],'current data drift')
 paths=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
 def selected(p):
  if not p or p=='theory329-closure.json' or '__pycache__' in p:return False
  if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
  if any(s in p for s in ('theory329','Theory329','t329-')):return True
  m=re.fullmatch(r'work-(\d+)\.md',p);return bool(m and 40786<=int(m[1])<=40809)
 evidence=[pin(p) for p in sorted(set(paths)) if selected(p) and (ROOT/p).is_file()]
 require(sum(bool(re.fullmatch(r'work-\d+\.md',r['path'])) for r in evidence)==24,'work layer incomplete')
 baseline=read('theory329-baseline.json')
 result={'schema':'Theory329Closure-v1','baseline_commit':baseline['commit'],
  'planning_commit':git('log','-1','--format=%H','--','theory329-baseline.json'),
  'validated_publication_commit':head,'work_range':[40786,40809],'evidence_pins':evidence,
  'validation':pin('theory329-validation.json'),'synthesis':pin('theory329.md'),
  'successor':pin('theory329-successor-seed.md'),'publication':pub,
  'Python_tests':{'campaign':run['tests']['campaign_tests'],'common_operator':run['tests']['manual_fixture_tests'],'failures':0},
  'Lean_kernels':8,'actual_CLI_recipes':12,'new_native_constructors':6,
  'native_analyses':10,'hostile_guard_or_budget_rejections':10,'recursive_sketch_families':8,
  'recurring_lanes':{'blind_four_client_halo':'ran; baseline visibility disclosed','conditioned_halo':'ran; discrete-Lie compact no-change',
   'read_only_corpus_observatory':'ran; three source readers plus independent primary geometric contexts',
   'orthogonal_reopening_and_cross_review':'ran','trajectory_policy':'evaluated/exported; four conservative origin groups, training gate closed',
   'training_RL_weights':'no-op; readiness absent','selective_Lean':'ran; algebra kernels only'},
  'broad_benchmark_discharges':0,'standing_hard_gates_open':15,'source_mirror_modified':False,
  'automatic_promotions':0,'bounded_requested_scope_complete':True,
  'remaining_global_mathematics':'exact-fibre Hodge exhaustion and universal cycle production; effective finite native trace certificate; corrected regulator primitive/normalization; global higher comparison; arbitrary metric forcing; solid/perfectoid site transport'}
 install('theory329-closure.json',json_data(result));print('PASS final closure',len(evidence),'evidence pins')
 return result
if __name__=='__main__':close()

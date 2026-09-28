"""Freeze campaign closure after the validated publication is committed."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def close():
 v=read('theory314-validation.json')
 for field in ('publication','mathematics_tests','formal','policy','runtime','mechanisms',
               'reviewed_source_contacts','blind','halo_interpretation','corpus','active_halo_receipt','active_trajectories','trajectory_timing_semantics'):
  r=v[field];assert pin(r['path'])==r,field
 for r in v['commands']+v['independent_reviews']:assert pin(r['path'])==r
 t=read('theory314-tests.json');counts=[]
 for r in t['runs']:
  assert r['exit_code']==0 and r['output'].rstrip().endswith('OK')
  counts.append(int(re.search(r'Ran (\d+) tests?',r['output']).group(1)))
 assert counts==[53,11],counts
 f=read('theory314-formal.json');assert f['kernel_count']==7
 assert all(r['exit_code']==0 and 'sorryAx' not in r['output'] for r in f['runs'])
 p=read('theory314-publication.json')
 assert (p['work_addresses'],p['grammar_added'],p['coordinates_added'])==(32,17,14)
 assert len(v['commands'])==9 and len(v['independent_reviews'])==4
 policy=read('theory314-policy.json');assert policy['origin_family_count']==7 and policy['raw_episodes']==26
 assert not policy['training_enabled'] and policy['automatic_promotions']==0
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 assert subprocess.check_output(['git','show',head+':theory314-validation.json'],cwd=ROOT)==(ROOT/'theory314-validation.json').read_bytes()
 names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
 def selected(p):
  if not p or p=='theory314-closure.json' or '__pycache__' in p:return False
  if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
  if any(s in p for s in ('theory314','Theory314','t314-')):return True
  m=re.fullmatch(r'work-(\d+)\.md',p)
  return bool(m and 40248<=int(m[1])<=40279)
 pins=[pin(p) for p in sorted(set(names)) if selected(p) and (ROOT/p).is_file()]
 assert sum(bool(re.fullmatch(r'work-\d+\.md',r['path'])) for r in pins)==32
 install('theory314-closure.json',json_data({'schema':'Theory314Closure-v1',
  'baseline_commit':'1e1f4b9be4e50ef5af3a9d0f988155d41af599a4','planning_commit':'ce8e4c637',
  'mathematics_commit':'b9f2ca310','validated_publication_commit':head,'work_range':[40248,40279],
  'evidence_pins':pins,'publication':p,'Python_tests':{'campaign':53,'common_operator':11,'failures':0,'skips':0},
  'Lean_kernels':7,'CLI_checks':9,'native_constructed_certificates':10,'native_hostiles_and_budget_stops':16,
  'active_policy_receipt':v['policy'],'active_trajectories':v['active_trajectories'],'active_halo_receipt':v['active_halo_receipt'],
  'trajectory_timing_semantics':v['trajectory_timing_semantics'],
  'discoveries':{'new_isogeny_square_polynomial':[512,2287232,-24910081],'native_nonTate_Gram':[[16384,0],[0,16384]],
   'nonproduct_ball_fvector':[433,3168,7344,6912,2304],'all_integer_boundary_periods':[76,5,59,22],
   'full_higher_Hom':'polynomial torsor F0 exp Z over linear centralizer through5; exact all-lower-coordinate receiver',
   'filtered_singular_memory':'RP1 of limiting lines; generally nonnormal',
   'finite_branch_census':[3,1,2],'quotient_weight2_profile':[4,3,1]},
  'recurring_lanes':{
   'blind_halo':'fresh bounded pass for all four clients before corpus exposure',
   'corpus_observatory':'fresh sequential source/adapter/historical role; read-only wave40 sources with corrected guards',
   'orthogonal':'filtered brackets, quotient descent and historical reopenings',
   'independent_review':'four review packets; fresh reconstructions of cycles, cap chains, full bar operators and all integer residues',
   'search':'32 reviewed source contacts; actual two-/three-stage constructors; prospective label correction disclosed',
   'trajectory':'26 episodes in7 origins; deterministic guard checks; no learned holdout or training claim',
   'unchanged_clients':'categorical Kahler/discrete-Lie/condensed-perfectoid broad gates unchanged; no AC trigger',
   'deferred':'generic Hodge, algebraic Chow return, filtered same-object transfer, analytic bracket spectra and unbounded cycle completeness'},
  'authority':'written proof, exact computation, independent reconstruction, source hypotheses and selective Lean remain distinct',
  'source_corrections':'stale history, Gabber quantifier, anchor-kernel typing, Bernoulli recurrence/index/sign, singular quotient and Newton support guards',
  'prospective_correction':'semantic AST pre-proof; required display label repaired after metric proof before implementation',
  'successor':'theory314-successor-seed.md','all_fifteen_broad_obligations_open':True,
  'authorized_continuation_position':'one requested campaign; no automatic next campaign',
  'all_required_bounded_work_complete':True,'automatic_promotions':0}))
 print('PASS Theory314 closure',len(pins),'pins',flush=True)

if __name__=='__main__':close()

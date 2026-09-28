"""Freeze the complete reviewed campaign after validated phase publication."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def build():
 v=read('theory301-validation.json');pub=read('theory301-publication.json')
 assert v['automatic_promotions']==0 and v['global_benchmark_discharge']==0
 assert len(v['commands'])==9 and v['mathematics_test_count']>=34
 assert v['atlas_counts']==pub['global_counts'] and v['manual_snapshot_matches'] and v['configuration_snapshot_matches']
 spec=read('theory301-publication-spec.json');first=39905;last=first+len(spec['works'])-1
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 paths=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
 def selected(p):
  if p=='theory301-closure.json':return False
  if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
  if any(tag in p for tag in ('theory301','Theory301','t301-')):return True
  m=re.fullmatch(r'work-(\d+)\.md',p)
  return bool(m and first<=int(m[1])<=last)
 pins=[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(set(paths)) if selected(p) and (ROOT/p).is_file()]
 assert sum(bool(re.fullmatch(r'work-\d+\.md',p['path'])) for p in pins)==len(spec['works'])
 assert sum(p['path'].startswith('evidence/Theory301-') for p in pins)==len(spec['works'])
 for p in ('theory301.md','theory301-successor-seed.md','theory301-validation.json','theory301-main-integration.md','theory301-obligation-transitions.json'):
  assert any(row['path']==p for row in pins),p
 def commit(s):return subprocess.check_output(['git','rev-parse',s],cwd=ROOT,text=True).strip()
 install('theory301-closure.json',json_data({'schema':'Theory301Closure-v1',
  'baseline_commit':read('theory301-baseline.json')['commit'],'planning_commit':commit('b71813432'),
  'mathematics_commit':commit('bfdf25dd0'),'validated_publication_commit':head,
  'work_range':[first,last],'evidence_pins':pins,
  'scope_disposition':read('theory301-obligation-transitions.json')['rows'],
  'mathematics_tests':v['mathematics_test_count'],'operator_tests':v['operator_test_count'],
  'CLI_checks':len(v['commands']),'Lean_kernels':4,'publication':pub,
  'recurring_lanes':{'blind_halo':'fresh four clients before corpus,15 broad gates open',
   'corpus':'read-only exact-source, adapter and integral-moving historical reopening roles',
   'review':'independent Hodge, metric, native and search/publication; main authoritative integration',
   'trajectory':'three conservative post-outcome source groups, not independent training examples',
   'training':'intentional no-op: independent holdouts and equal-checker benefit absent',
   'AC':'no native move trigger; no replay',
   'discrete_Lie':'no new native group trigger; finite active metric inverse only'},
  'authority':'written local arguments, inherited/source premises, exact computations, 4formal kernels distinguished',
  'unchanged_boundaries':['15 broad benchmark gates open','general Hodge andAC conjectures not proved; even-dimensional Fermat Hodge receivers proved',
   'projector ranks are not rational Hodge dimensions','integral cohomology gluing is not integral cycle construction',
   'no global marked-ruler constructibility theorem admitted','no fractional point-set cells',
   '279845 historical source-role coverage unchanged','no automatic record-to-port binding'],
  'sequence_index':2,'authorized_sequence_count':4,'umbrella_goal_complete':False,
  'successor':'theory301-successor-seed.md','automatic_promotions':0,
  'closure_commit':'commit containing this file; no self hash'}))
 print('PASS closure',len(pins),'files',len(spec['works']),'work records')

if __name__=='__main__':build()

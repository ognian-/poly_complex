"""Freeze closure only after reviewed publication and exact validation commit."""
import json,re,subprocess
from theory257_adjudication import ROOT,file_sha,install,json_data
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def close():
 v=read('theory309-validation.json');pub=read('theory309-publication.json')
 for p in [v[k] for k in ('publication','mathematics_tests','sage_tests','formal','policy','blind_receipt')]+v['commands']+v['independent_reviews']:
  assert p==pin(p['path']),p
 assert read('theory309-tests.json')['tests']==33
 assert read('theory309-sage-tests.json')['test_count']==3
 formal=read('theory309-formal.json');assert formal['compile']['exit_code']==0 and 'sorryAx' not in formal['compile']['stdout']
 assert len(v['commands'])==8 and len(v['independent_reviews'])==3
 assert 'Status: **accepted' in (ROOT/'theory309-review-publication.md').read_text()
 assert pub['work_addresses']==22 and pub['grammar_added']==10 and pub['coordinates_added']==7
 for tag,wanted in [('selection','constructed'),('reduction','constructed'),('retraction','constructed'),('hostile-selection-receiver','no-certificate')]:
  envelope=read('theory309-cli-'+tag+'.json')['result']
  assert envelope['backend']=='theory309_live_search_current' and envelope['automatic_promotions']==0
  assert envelope['result']['result']['status']==wanted
 coordinate=read('theory309-cli-coordinates.json')['result']['result']
 assert coordinate['matched_before_cap']==1
 assert coordinate['matches'][0]['declaration']['id']=='coord-t309-fixed-fiber'
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 assert subprocess.check_output(['git','show',head+':theory309-validation.json'],cwd=ROOT)==(ROOT/'theory309-validation.json').read_bytes()
 names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
 def selected(p):
  if p=='theory309-closure.json' or '__pycache__' in p:return False
  if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
  if any(x in p for x in ('theory309','Theory309','t309-')):return True
  m=re.fullmatch(r'work-(\d+)\.md',p);return bool(m and 40132<=int(m[1])<=40153)
 pins=[pin(p) for p in sorted(set(names)) if selected(p) and (ROOT/p).is_file()]
 assert sum(bool(re.fullmatch(r'work-\d+\.md',p['path'])) for p in pins)==22
 install('theory309-closure.json',json_data({'schema':'Theory309Closure-v1','baseline_commit':read('theory309-baseline.json')['commit'],
  'planning_commit':'c0ca0ddf5','mathematics_commit':'59e65142a','validated_publication_commit':head,
  'work_range':[40132,40153],'evidence_pins':pins,'publication':pub,'Python_tests':33,'Sage_tests':3,'Lean_kernels':4,'CLI_checks':8,
  'recurring_lanes':{'blind':'fresh four-client','corpus':'read-only exact-source/adapter/orthogonal',
   'review':'two independent mathematical reconstructions plus source and publication audit',
   'trajectory':'three dependent origin families; readiness closed','training':'intentional no-op; no independent holdouts',
   'categorical_Kahler_discrete_Lie_condensed_perfectoid':'unchanged native gates','AC':'no legal-move trigger; no-op'},
  'remaining':['nonattaining frame minima and59 residual directions','integral spectral gluing and regular realization',
   'native octic/Prym correspondence','relative explicit curve-cycle transport','all15 broad benchmark gates'],
  'authority':'written proofs, source premises, exact reconstruction and generic Lean kernels distinguished',
  'successor':'theory309-successor-seed.md','authorized_continuation_position':'one requested campaign; no automatic successor',
  'all_required_bounded_work_complete':True,'automatic_promotions':0}))
 print('PASS Theory309 closure',len(pins),'pins')
if __name__=='__main__':close()

"""Close only after exact validation is committed; preserve old campaigns."""
import json,re,subprocess
from theory257_adjudication import ROOT,file_sha,install,json_data
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def close():
 v=read('theory308-validation.json');pub=read('theory308-publication.json')
 for p in [v[k] for k in ('publication','mathematics_tests','sage_tests','formal','policy','blind_receipt')]+v['commands']+v['independent_reviews']:
  assert p==pin(p['path']),p
 assert read('theory308-tests.json')['tests']==18
 assert read('theory308-sage-tests.json')['test_count']==9
 formal=read('theory308-formal.json');assert formal['compile']['exit_code']==0 and 'sorryAx' not in formal['compile']['stdout']
 assert len(v['commands'])==7 and len(v['independent_reviews'])==3
 assert pub['work_addresses']==20 and pub['grammar_added']==9 and pub['coordinates_added']==6
 for tag,wanted in [('carry','constructed'),('cellular','constructed'),('hostile-carry-receiver','no-certificate')]:
  envelope=read('theory308-cli-'+tag+'.json')['result']
  assert envelope['backend']=='theory308_live_search_current' and envelope['automatic_promotions']==0
  assert envelope['result']['result']['status']==wanted
 coordinate=read('theory308-cli-coordinates.json')['result']['result']
 assert coordinate['matched_before_cap']==1
 assert coordinate['matches'][0]['declaration']['id']=='coord-t308-carry-extension'
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 assert subprocess.check_output(['git','show',head+':theory308-validation.json'],cwd=ROOT)==(ROOT/'theory308-validation.json').read_bytes()
 names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
 def selected(p):
  if p=='theory308-closure.json' or '__pycache__' in p:return False
  if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
  if any(x in p for x in ('theory308','Theory308','t308-')):return True
  m=re.fullmatch(r'work-(\d+)\.md',p);return bool(m and 40112<=int(m[1])<=40131)
 pins=[pin(p) for p in sorted(set(names)) if selected(p) and (ROOT/p).is_file()]
 assert sum(bool(re.fullmatch(r'work-\d+\.md',p['path'])) for p in pins)==20
 install('theory308-closure.json',json_data({'schema':'Theory308Closure-v1','baseline_commit':read('theory308-baseline.json')['commit'],
  'planning_commit':'955e74c4b','mathematics_commit':'666a36eb4','validated_publication_commit':head,
  'work_range':[40112,40131],'evidence_pins':pins,'publication':pub,'Python_tests':18,'Sage_tests':9,'Lean_kernels':5,'CLI_checks':7,
  'recurring_lanes':{'blind':'fresh four-client','corpus':'read-only source/adapter/orthogonal','review':'three independent reports plus source audit',
   'trajectory':'three dependent origin families; readiness closed','training':'intentional no-op','AC':'no legal-move trigger; no-op'},
  'remaining':['nonlinear native sharp sections','59 non-carry zero-tail directions','integral/regular metric reduction','native octic/Prym correspondence','all15 broad gates'],
  'authority':'written proofs, source premises, exact checks and generic Lean kernels kept distinct',
  'successor':'theory308-successor-seed.md','authorized_continuation_position':'second and final after Theory306',
  'all_required_bounded_work_complete':True,'automatic_promotions':0}))
 print('PASS Theory308 closure',len(pins),'pins')
if __name__=='__main__':close()

"""Apply root decisions to advisory feedback, facets and actual closure inputs."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,sys
R=Path(__file__).resolve().parents[3];B='campaign-code/theory442/';A=B+'continuity/advisory-final/'
def load(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def save(p,x):
 b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists() and f.read_bytes()!=b:raise ValueError('Immutable conflict '+p)
 f.write_bytes(b)
def fixtext(s):
 return s.replace('pending fresh review','independently reviewed and root-adjudicated').replace('Identify the exact norm/orbit cokernel via a receiver-local Tate-cohomology calculation; seek an actual rational cycle in the remaining index2 class after adjoining h^2. Do not infer full Chow descent from this restricted image.','The norm/orbit cokernel is already identified with degree-zero Tate cohomology. Give a structural integral-module derivation and seek an actual rational cycle in the remaining index2 class after adjoining h^2; no full Chow descent follows.')
if sys.argv[1]=='feedback':
 d=load(A+'feedback-disposition-candidate-v1.json')
 d.update(adjudicated_by='root',status='ROOT-ADJUDICATED-ACTUAL-REPAIRS',template_only=False,independent_review_status='PASS-WITH-STATED-BOUNDARIES',required_review_blockers=[])
 rev=pin(B+'review/manifest-v1.json')
 for q in d['questions']:
  if q['question_id']=='t442-feedback-x01':q.update(status='addressed',result='Fresh independent review found no required mathematical corrections. Seven documented commands passed from detached directories; all34author cases and25reviewer-designed requests passed. Exact frozen package bytes and authority limits are recorded.',next_action='Use the frozen review packages for specialist evaluation; preserve the distinct unresolved research and priority questions.',evidence=[rev,pin(B+'review/independent-review-v1.json'),pin(B+'packages/manifest-v1.json')])
  elif q['status']=='addressed':q['evidence'].append(rev)
 d['question_counts']=dict(Counter(q['status'] for q in d['questions']))
 d['required_revisions_addressed']=26;d['optional_addressed']=1;d['optional_unfinished']=8
 save(B+'root/feedback-disposition-v2.json',d)
 f=load(A+'facet-handoff-candidate-v1.json');f.update(status='ROOT-ADJUDICATED-CONSERVED-FACETS',feedback_disposition=pin(B+'root/feedback-disposition-v2.json'),mathematical_admission=pin(B+'root/mathematical-adjudication-v1.json'))
 for fs in f['facets'].values():
  for row in fs:
   row['root_admission_pending']=False
   for k in ['paper_revision_result','next_test','remaining_question']: row[k]=fixtext(row[k])
   row['unfinished_feedback_question_ids']=[qid for qid in row['unfinished_feedback_question_ids'] if qid!='t442-feedback-x01']
 save(B+'root/facet-handoff-v2.json',f)
 print(d['question_counts'])
elif sys.argv[1]=='plan':
 p=load(A+'closure-plan-candidate-v1.json');runtime=pin(B+'runtime-review/final-v2-runtime-review-v1.json');r=load(runtime['path']);assert r['status'].startswith('PASS')
 p.update(adjudicated_by='root',approved=True,template_only=False,preparation_status='ROOT-APPROVED-ACTUAL-PUBLICATION-REVIEW-AND-FINAL-RUNTIME',required_root_inputs=[],facet_handoff=pin(B+'root/facet-handoff-v2.json'),feedback_disposition=pin(B+'root/feedback-disposition-v2.json'),successor_feedback_handoff=pin(B+'continuity/feedback-successor-handoff-v2.json'),final_runtime_review=runtime,final_configuration=pin('theory442-search-current-v2.json'),final_manual=pin('theory442-search-manual-v2.md'),paper_packages=pin(B+'packages/manifest-v1.json'))
 p.pop('backlog_candidate',None);p.pop('mathematical_successor',None)
 p['paper_to_execution']=dict(actual_units=17,implementation_units=6,administration_and_writing_excluded=True,rationale='Six of17 estimated substantive units (35.3%) implement source techniques on actual changed receivers. Writing alone, unchanged replay and administration receive no protected credit; estimates are not person-hour measurements.',evidence=[pin(B+'root/effort-actual-v1.json')])
 p['change']['evidence']=[p['feedback_disposition'],p['facet_handoff'],pin(B+'root/mathematical-adjudication-v1.json'),pin('theory442-scoped-math-publication-v1.json')]
 p['change']['changes']['inputs']=['atlas-deltas/theory442/reviewed-records-v1.json',B+'k3/prior_art_check_v1.py',B+'octic/period_integrality_v1.py',B+'moving/manuscript-v1.md']
 rec=load(B+'root/selected-records-v1.json')['records'];fs=load(B+'root/facet-handoff-v2.json')['facets']
 for cid,t in p['attempts'].items():
  rows=[z for z in rec if z['paper_commitment_id']==cid];t['result']=fixtext(t['result']);t['next_action']='Obtain specialist feedback on the revised focused papers; preserve every unfinished optional question and inherited facet. '+rows[0]['next_exact_test'];t['revisit_triggers']=[f['next_test'] for f in fs[cid]]
  t['evidence']=[z for z in t['evidence'] if 'advisory-final/' not in z['path']]+[p['facet_handoff'],pin(B+'review/manifest-v1.json'),p['paper_packages']]
  t['atlas_publication']=[pin('theory442-scoped-math-publication-v1.json')];t['root_adjudication']=[pin(B+'root/mathematical-adjudication-v1.json')];t['atlas_disposition']=dict(status='published',record_ids=[z['id'] for z in rows],full_parent_closed=False)
  if cid=='paper-detour-curved-octic-integral-descent-extension':t['source_mechanisms']=[pin(B+'moving/appendices-v1.md'),pin('campaign-code/theory441/octic/prior-art-v1.md')]
 p['trajectory_evaluation'].append(pin(B+'root/trajectory-outcomes-v1.json'))
 p['four_client_halo'].append(pin(B+'root/campaign-lanes-v1.json'));p['skeptical_review']=[pin(B+'review/manifest-v1.json'),runtime]
 save(B+'root/closure-plan-v1.json',p);print('root plan ready')

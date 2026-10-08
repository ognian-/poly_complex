"""Append root admission evidence after replacing provisional prose authority."""
from pathlib import Path
import json,hashlib
from copy import deepcopy
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=hashlib.sha256((R/p).read_bytes()).hexdigest())
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
W='theory360-work2-adjudication.md';M='theory360-mellin-support.md';E='theory360-eml-law.md'
reversals={W:('Authority: root-adjudicated written receiver-local proof with exact finite\nconstruction packets and [independent reconstruction](campaign-code/theory360/review/group-source/independent-review.md).','Authority: root proposed written integration of exact finite construction\npackets, pending the independent group/source review.'),M:('The [independent review](campaign-code/theory360/review/root-math/independent-review.md)\nreconstructs these inputs; the [root admission addendum](campaign-code/theory360/root-math-admission-addendum.md)\nsupplies Bochner norm continuity and the exact80 versus N-81 support count.','The independent root-math review is required\nbefore final admission.'),E:('The [independent reconstruction](campaign-code/theory360/review/group-source/independent-review.md)\npasses the macro and implicit inverse within these guards. Root admits this\nlocal result; automatic promotions=0.','Final independent review remains an admission input; automatic promotions=0.')}
queue=read('theory360-discovery-candidates.json');resolution=[]
for p,(now,before)in reversals.items():
 text=(R/p).read_text();assert now in text;text=text.replace(now,before);expected={r['sha256']for f in queue['facets']for r in f.get('evidence',[])if type(r)is dict and r.get('path')==p};assert len(expected)==1;assert hashlib.sha256(text.encode()).hexdigest()==next(iter(expected))
 draft='campaign-code/theory360/queue-origin-drafts/'+p;q=R/draft;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_text(text)
 resolution.append(dict(original_proposed_ref=dict(path=p,sha256=next(iter(expected))),physical_frozen_draft=pin(draft),current_admitted_ref=pin(p),reason='provisional root prose changed only authority paragraph after independent review; actual math/receiver unchanged'))
write('theory360-admission-evidence-refinement.json',dict(schema='Theory360AdmissionEvidenceRefinement-v1',automatic_promotions=0,candidate_queue=pin('theory360-discovery-candidates.json'),resolutions=resolution,automatic_proof_promotion=False,root_manual_admission_reviews=[pin(p)for p in ['campaign-code/theory360/review/group-source/manifest.json','campaign-code/theory360/review/root-math/freeze-manifest.json']]))
by={r['original_proposed_ref']['path']:r for r in resolution};a=read('theory360-commitment-adjudication-v2.json')
def visit(obj):
 if type(obj)is dict:
  for key,value in list(obj.items()):
   if key=='evidence'and type(value)is list:
    changed=[]
    for ref in value:
     if type(ref)is dict and ref.get('path')in by and ref.get('sha256')==by[ref['path']]['original_proposed_ref']['sha256']:
      r=by[ref['path']];changed.append(dict(r['current_admitted_ref'],historical_proposed_ref=r['original_proposed_ref'],physical_frozen_draft=r['physical_frozen_draft'],root_evidence_refinement=pin('theory360-admission-evidence-refinement.json')))
     else:changed.append(ref)
    obj[key]=changed
   elif key!='opening_record':visit(value)
 elif type(obj)is list:
  for value in obj:visit(value)
visit(a);a.update(schema='Theory360FullQuestionRootAdjudication-v3',previous=pin('theory360-commitment-adjudication-v2.json'),admission_evidence_refinement=pin('theory360-admission-evidence-refinement.json'),scope_or_mathematical_result_changed=False)
write('theory360-commitment-adjudication-v3.json',a)
c=read('theory360-question-context-v2.json');c.update(schema='Theory360RetainedQuestionContext-v3',previous=pin('theory360-question-context-v2.json'),root_adjudication=pin('theory360-commitment-adjudication-v3.json'),admission_evidence_refinement=pin('theory360-admission-evidence-refinement.json'))
for row in c['rows']:row['root_disposition_path']='theory360-commitment-adjudication-v3.json'
write('theory360-question-context-v3.json',c)
for p in ['apoly/theory360_live_search_current.py','theory360-search-current.json','search-current.json','theory360-search-manual.md','search-manual.md']:
 q=R/p;s=q.read_text();q.write_text(s.replace('theory360-question-context-v2.json','theory360-question-context-v3.json'))
print('Three provisionalproof snapshots preserved;rootadmission refscurrent;fullscopeunchanged')

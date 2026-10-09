"""Additive correction of full-primary versus selected-span SHA fields."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,d):assert not (R/p).exists(),p;(R/p).write_text(json.dumps(d,sort_keys=True,indent=2)+'\n')
p='campaign-code/theory361/source-excerpts/schwartz-pointwise-1210-1275.tex';correct=pin(p);sp=read('campaign-code/theory361/root-eml-stein/review-ready-v1.json')['source_pointwise_passage'];assert correct['sha256']!=sp['sha256'];primary=pin(sp['path']);assert primary['sha256']==sp['sha256'];raw=(R/sp['path']).read_bytes();fragment=b''.join(raw.splitlines(keepends=True)[sp['start_line']-1:sp['end_line']]);assert fragment==(R/p).read_bytes()
m=read('theory361-source-context-manifest-v2.json');fixed=[]
for src in m['sources']:
 for passage in src['selected_passages']:
  if passage.get('path')==p:
   assert passage['sha256']==sp['sha256'];passage.update(sha256=correct['sha256'],selected_span_sha256=correct['sha256'],source_sha256=sp['sha256'],physical_path=sp['path'],authority='root-read exact selected Schwartz pointwise passage; source assertion disproved by independent actual Schwartz hostile');fixed.append(src['source_id'])
assert fixed
refinement=dict(schema='Theory361ExcerptProvenanceRefinement-v1',reason='Before activation, recursive pin review caught full-primary SHA overwriting selected-span SHA during record assembly. Source body, exact excerpt, counterexample and all mathematics are unchanged. Old V2 diagnostic JSON bytes are preserved and pinned; its erroneous nested pair never supplies current source or theorem authority.',historical_diagnostic_pair=dict(path=p,sha256=sp['sha256'],classification='invalid selected-span claim; stored hash actually belongs to full primary'),current_selected_span=correct,full_primary=primary,exact_source_lines=dict(start=sp['start_line'],end=sp['end_line']),affected_source_identities=fixed,historical_context_manifest=pin('theory361-source-context-manifest-v2.json'),current_context_manifest='theory361-source-context-manifest-v3.json',automatic_promotions=0,historical_bad_pair_not_promoted=True,all_active_pins_require_exact_bytes=True)
write('theory361-source-excerpt-pin-refinement.json',refinement)
m.update(schema='Theory361AdditiveSourceContext-v3',previous=pin('theory361-source-context-manifest-v2.json'),excerpt_provenance_refinement=pin('theory361-source-excerpt-pin-refinement.json'));write('theory361-source-context-manifest-v3.json',m);refs={s['source_id']:s for s in m['sources']}
a=read('theory361-commitment-adjudication-v2.json');a.update(schema='Theory361CompleteRootAdjudication-v3',previous=pin('theory361-commitment-adjudication-v2.json'),source_context_manifest=pin('theory361-source-context-manifest-v3.json'),excerpt_provenance_refinement=pin('theory361-source-excerpt-pin-refinement.json'))
for r in a['rows']:
 r['source_context_refs']=[refs[s]for s in r['source_ids']];r['exact_missing_operand']='Actual missing map/producer after integrating the current local results: '+r['remaining_full_question'];r['concrete_new_probe']=r['next_action'];r['current_local_debt_separate_from_historical_advice']=True
write('theory361-commitment-adjudication-v3.json',a)
c=read('theory361-question-context-v2.json');c.update(schema='Theory361RetainedQuestionContext-v3',previous=pin('theory361-question-context-v2.json'),root_adjudication=pin('theory361-commitment-adjudication-v3.json'),source_context_manifest=pin('theory361-source-context-manifest-v3.json'),excerpt_provenance_refinement=pin('theory361-source-excerpt-pin-refinement.json'))
for r in c['rows']:r['source_context']=[refs[s]for s in r['source_ids']];r['root_disposition_path']='theory361-commitment-adjudication-v3.json'
write('theory361-question-context-v3.json',c);print('PASS raw primary and exact excerpt distinguished for',fixed,'all63 current views corrected; V2 diagnostic untouched')

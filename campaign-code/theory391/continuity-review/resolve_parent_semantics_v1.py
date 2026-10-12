from common_v1 import *
import sys,importlib.util
sys.path.insert(0,str(ROOT/'campaign-code/theory391/publication-prep'))
from compact_questions_v1 import resolve_questions
s=read('campaign-code/theory391/execution-scope-v1.json');full=resolve_questions(s);assert len(full)==63
keys=['commitment_id','question','completion_test','dependencies','watch_lines','watch_inputs','lines','status']
for q,f in zip(s['questions'],full):assert all(q[k]==f[k]for k in keys)
save('full-parent-resolution-audit-v1.json',dict(schema='Theory391FullParentSemanticResolution-v1',scope=pin('campaign-code/theory391/execution-scope-v1.json'),frozen_question_file=pin(OUT/'literal-producer-questions-v1.json.gz'),parent_count=63,full_resolution_canonical_sha256=digest(full),core_projection_sha256=digest([{k:f[k]for k in keys}for f in full]),question_freeze_label_correction='The initial question-freeze resolved_parent_semantics_sha256 hashes the displayed exact core projections, not the recursively expanded records. Literal per-binding questions/guards were already pinned in full before proposal; this independent audit now resolves and checks every original full parent record and append-only addendum.',all_core_predicates_unchanged=True,resolver=pin('campaign-code/theory391/publication-prep/compact_questions_v1.py'),automatic_promotions=0))
print('Resolved complete63 parent histories and exact core projection; initial hash-label qualification recorded without rewriting evidence.')

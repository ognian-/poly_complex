"""Append-only current-pointer overlay, preserving every mathematical row."""
from pathlib import Path
import json,hashlib
from atlas_delta_adapter import canonical,digest_value
from theory154_atlas import fast_materialize
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=hashlib.sha256((R/p).read_bytes()).hexdigest())
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
parent='atlas-deltas/theory360/atlas/manifest.json';m=read(parent);old=fast_materialize(parent);cols=('nodes','edges','higher_cells','proof_routes','residual_signatures');overlay=dict(m['top_level_overlay'])
oldrefs={k:overlay.get(k)for k in ['current_canonical_trajectories','current_literal_goal_revision','current_portable_contracts','current_receiver_scope_clarifications']}
updates=dict(identifier='Coh_poly/Theory360-current-context/v2',parent=parent,active_search=dict(backend='theory360_live_search_current_v2',entrypoint='apoly/theory360_search_v2.py'),current_canonical_trajectories=pin('theory360-canonical-trajectories.json'),current_literal_goal_revision=pin('adjudication/theory360/manifest.json'),current_portable_contracts=pin('theory360-mechanism-contracts.json'),current_root_adjudication=pin('theory360-commitment-adjudication-v3.json'),current_original_question_context=pin('theory360-question-context-v3.json'),current_admission_evidence_refinement=pin('theory360-admission-evidence-refinement.json'),current_coordinate_conventions=pin('theory360-coordinate-conventions.json'),inherited359_receiver_scope_clarification_intentionally_retained=True)
overlay.update(updates);target={**overlay,**{c:old[c]for c in cols}};deltas={};collections={}
for col in cols:
 p='atlas-deltas/theory360-current/atlas/'+col+'.jsonl';q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_bytes(b'');deltas[col]=dict(path=p,file_sha256=hashlib.sha256(b'').hexdigest(),record_count=0);collections[col]=dict(parent_length=len(old[col]),delta_length=0,target_length=len(old[col]),target_collection_digest=digest_value(old[col]))
p='atlas-deltas/theory360-current/atlas/manifest.json';write(p,dict(format_version=2,parent_manifest=parent,parent_manifest_sha256=pin(parent)['sha256'],parent_semantic_digest=digest_value(old),top_level_overlay=overlay,deltas=deltas,collections=collections,target_semantic_digest=digest_value(target)))
write('theory360-current-context-publication.json',dict(schema='Theory360CurrentPointerMetadataPublication-v1',parent=pin(parent),current=pin(p),inherited_current_fields=oldrefs,root_current_fields=updates,mathematical_rows_added=0,mathematical_rows_rewritten=0,global_counts=overlay['global_counts'],grammar_total=45737,coordinate_total=1443,automatic_promotions=0))
assert digest_value(fast_materialize(p))==digest_value(target);print('PASS zero-rowcurrentcontextoverlay;all mathematicalrows/digests preserved')

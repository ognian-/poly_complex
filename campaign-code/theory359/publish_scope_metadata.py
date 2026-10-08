"""Zero-row append-only atlas metadata view; never rewrites mathematical records."""
import json
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
from theory154_atlas import fast_materialize
from atlas_delta_adapter import digest_value
R=Path(__file__).resolve().parents[2]
def pin(p):return {'path':p,'sha256':sha256((R/p).read_bytes()).hexdigest()}
parent='atlas-deltas/theory359-addendum/atlas/manifest.json';m=json.loads((R/parent).read_text());old=fast_materialize(parent);overlay=deepcopy(m['top_level_overlay'])
overlay.update(current_receiver_scope_clarifications=pin('theory359-receiver-scope-clarification.json'),current_literal_goal_revision=pin('adjudication/theory359/manifest-v2.json'),current_portable_contracts=pin('theory359-mechanism-contracts-v2.json'),current_canonical_trajectories=pin('theory359-canonical-trajectories-v2.json'),active_search={'backend':'theory359_live_search_current_v2','entrypoint':'apoly/theory359_search_v2.py'})
cols=['nodes','edges','higher_cells','proof_routes','residual_signatures'];deltas={};counts={}
for col in cols:
 path='atlas-deltas/theory359-scope/atlas/'+col+'.jsonl';p=R/path;p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists();p.write_bytes(b'');deltas[col]={'path':path,'file_sha256':sha256(b'').hexdigest(),'record_count':0};counts[col]={'parent_length':len(old[col]),'delta_length':0,'target_length':len(old[col]),'target_collection_digest':digest_value(old[col])}
target={**overlay,**{c:old[c]for c in cols}};out={'format_version':2,'parent_manifest':parent,'parent_manifest_sha256':pin(parent)['sha256'],'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,'collections':counts,'target_semantic_digest':digest_value(target)}
path='atlas-deltas/theory359-scope/atlas/manifest.json';(R/path).write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
assert digest_value(fast_materialize(path))==digest_value(target)
(R/'theory359-scope-publication.json').write_text(json.dumps({'schema':'Theory359ScopeMetadataPublication-v1','automatic_promotions':0,'parent':pin(parent),'current':pin(path),'scope_correction':pin('theory359-receiver-scope-clarification.json'),'mathematical_rows_added':0,'mathematical_rows_rewritten':0,'global_counts':overlay['global_counts'],'grammar_total':45712,'coordinate_total':1433},indent=2,sort_keys=True)+'\n')
print('PASS zero-row metadata extension;23scoped-domain corrections and13goal-reference revisions')

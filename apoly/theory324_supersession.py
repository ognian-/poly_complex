"""Machine-readable metadata revision with no duplicate record admission."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
old=json.loads((ROOT/'theory324-publication-v1.json').read_text())
new=json.loads((ROOT/'theory324-publication-v2.json').read_text())
assert old['parent']==new['parent'] and old['global_counts']==new['global_counts']
install('theory324-metadata-supersession.json',json_data({'schema':'Theory324MetadataSupersession-v1',
 'superseded':pin('theory324-publication-v1.json'),'active':pin('theory324-publication-v2.json'),
 'active_specification':pin('theory324-publication-spec-v2.json'),
 'active_contracts':pin('theory324-mechanism-contracts-v2.json'),
 'clarification':pin('theory324-publication-clarification.md'),
 'same_parent':True,'same_record_IDs_and_counts':True,'native_or_proof_changes':False,
 'reason':'Underlying-acyclic pair is not weight-graded acyclic; guarded current launcher and explicit v2 routing clarified.',
 'automatic_promotions':0}))

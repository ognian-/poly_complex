from pathlib import Path
import hashlib,json,datetime
R=Path(__file__).resolve().parents[3]
O=Path(__file__).resolve().parent
def pin(p):
    b=(R/p).read_bytes()
    return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']
config=json.loads((R/'theory420-search-current-v1.json').read_text())
files=['AGENTS.md','benchmark-halo-protocol.md','theory420-search-current-v1.json','theory420-search-manual-v1.md','apoly/current_atlas_search_417.py','apoly/atlas_search.py','benchmark-clients/manifest-v31.json']+[f'benchmark-clients/{c}-v31.json' for c in clients]+[config[k]['path'] for k in ['current_written_atlas','current_written_grammar','current_written_coordinates']]+[config['reviewed_frontier']['manifest']['path']]+list(config['data'].values())
queries=[
    ('classical-hodge','t420-root-octic-77','CycleClassMap','Q-cycle and rational Hodge class on the same named smooth projective receiver; oriented intersections and integral normalization cannot be silently supplied.'),
    ('categorical-kahler','tracefree cellular bracket Jacobi','SameObjectComparison','Same categorical carrier, coefficient and naturality direction; failed strict Jacobi may ask for higher operations but cannot certify a native higher filler.'),
    ('discrete-lie','GL3 Q2 shear cross defects','GlobalBuildingMorphism','Actual local field, chamber, full-word action and overlaps; a finite/apartment comparison cannot establish original global action.'),
    ('condensed-perfectoid','solid tensor limit finite free comparison','TensorLimitExchange','Named solid coefficients, completed tensor, tower/site and completeness; finite-stage arithmetic is distinct from effective descent.')]
probes=[]
prefix=['python3','-B','apoly/current_atlas_search_417.py','--config','theory420-search-current-v1.json']
for c,q,sort,guard in queries:
    probes.extend([
        {'id':c+'-reviewed','client_id':c,'kind':'reviewed-only','argv':prefix+['query',q,'--reviewed-only','--limit','4'],'timeout_seconds':60,'guard':guard},
        {'id':c+'-grammar','client_id':c,'kind':'grammar-exact','argv':prefix+['grammar','--output-sort',sort,'--limit','4'],'timeout_seconds':60,'guard':guard}])
probes.append({'id':'orthogonal-q8-reviewed','client_id':'orthogonal-history','kind':'reviewed-only','argv':prefix+['query','Q8 twisted tensor cup','--reviewed-only','--limit','4'],'timeout_seconds':60,'guard':'A literal degree-two presentation-to-bar/tensor-cup comparison is not original higher-cell/full120 same-rank-eight comparison; preserve orientation, local system and integral coefficients.'})
plan={'schema':'Theory421BlindHaloProspectivePlan-v1','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline_commit':'04b399dd148547aeba5107be3cafb661425d5dc2','baseline_attestation':'Actual clean/pushed closed420 baseline supplied by root; no Git command run by this agent.','configuration':'theory420-search-current-v1.json','manual':'theory420-search-manual-v1.md','pins':[pin(p) for p in files],
    'blindness':{'no421_recommendations_supplied':True,'forbidden_material_not_read':['planning/after-theory420','next-campaign-after-theory420','Theory421 root successor priorities','../poly-assist'],'read_material_scope':'AGENTS, benchmark protocol, frozen420 manual/config, v31 benchmark clients, current frontend implementation. Broad filename/text search incidentally exposed historical420 paths and summary fields; no421 campaign mathematics or recommendations consumed.','source_role_effort_credit':0},
    'scope':'Fresh finite baseline sentinel across four clients and one orthogonal historical receiver; reviewed mathematical retrieval and exact declaration search only.',
    'success':'Preserve raw outputs and distinguish native construction, written evidence, lexical retrieval, exact declarations, and residual obligations.',
    'expected_falsifiers':['A result attempts to certify a benchmark using a changed receiver, dropped coefficient or completed-tensor guard.','A declared semantic_executable flag is mistaken for admitted native binding.','A finite explicit cycle span or degree-two comparison is asserted to cover its entire parent target.','A source/card-only result is silently promoted.'],
    'nonclaims':['No benchmark closure.','No absolute no-path statement from absent output-sort declarations or top4 misses.','No fresh theorem validation of retrieved historical records.','No paper intake or source-role credit.'],
    'budget':{'probes':9,'reviewed_limit_each':4,'grammar_limit_each':4,'seconds_per_call':60,'max_native_calls':0,'native_checker_budget':0,'new_policy_views':0,'adaptivity':'No deep/native execution in this packet. A typed trigger is returned to root with receiver guards.'},'probes':probes,'automatic_promotions':0}
p=O/'prospective-plan-v1.json'
assert not p.exists()
p.write_text(json.dumps(plan,indent=2,sort_keys=True)+'\n')
(O/'prospective-plan-sha256.txt').write_text(hashlib.sha256(p.read_bytes()).hexdigest()+'  prospective-plan-v1.json\n')
for c in clients:
    d=json.loads((R/f'benchmark-clients/{c}-v31.json').read_text())
    selected={k:d[k] for k in ['client_id','spec_version','target_interface','hard_obligations','type_guards','forbidden_relaxations','hostile_controls','normalized_residuals','reopening_policy','search_bounds']}
    (O/(c+'-spec-extract-v1.json')).write_text(json.dumps(selected,indent=2,sort_keys=True)+'\n')
print(json.dumps({'plan':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'probes':len(probes),'pins':len(files)}))

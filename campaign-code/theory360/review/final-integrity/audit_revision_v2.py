#!/usr/bin/env python3
"""Independent changed-boundary audit: current metadata overlay and activation wrapper."""
import ast,hashlib,json,sys,datetime
from pathlib import Path
R=Path(__file__).resolve().parents[4];O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
from theory154_atlas import fast_materialize

def read(p):return json.loads((R/p).read_text())
def sha(p):return hashlib.sha256((R/p).read_bytes()).hexdigest()
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest()
checks={};fail=[]
def check(n,t,d=None):
 checks[n]={'passed':bool(t),'detail':d}
 if not t:fail.append(n)
revision='theory360-search-revision-dependencies.json';m=read(revision);expected='aade12a92d470502c7cad4d7e809def9673db567fa2d4abff16993ccc555125e';check('revision-manifest-exact',sha(revision)==expected)
bad=[p for p in m['pins']if not(R/p['path']).is_file()or sha(p['path'])!=p['sha256']]
check('14-distinct-physical-pins',len(m['pins'])==len({p['path']for p in m['pins']})==14 and not bad,{'failures':bad})
check('v1-math-boundary-unchanged',sha(m['parent_manifest']['path'])==m['parent_manifest']['sha256']=='e7fdc8921beece2e20b4e7d4f03a21d81c45db54122fb38ec6eab44ec370326c')
source=(R/'apoly/theory360_live_search_current_v2.py').read_text();check('sole-inactive-wrapper-wall',source.splitlines().count("EXTENSION_SHA='PENDING'")==1 and sha('apoly/theory360_live_search_current_v2.py')==m['reviewed_unactivated_backend']['sha256'])
tree=ast.parse(source);assignments={n.targets[0].id:n.value for n in tree.body if isinstance(n,ast.Assign)and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)}
conf=read('theory360-search-current-v2.json');current=assignments['CURRENT'];literal_current={k.arg:ast.literal_eval(k.value)for k in current.keywords}
check('class-defaults-match-current-config',literal_current==conf['data'] and isinstance(current,ast.Call)and isinstance(current.func,ast.Name)and current.func.id=='dict')
classdef=next(n for n in tree.body if isinstance(n,ast.ClassDef));init=next(n for n in classdef.body if isinstance(n,ast.FunctionDef)and n.name=='__init__');verify=next(n for n in classdef.body if isinstance(n,ast.FunctionDef)and n.name=='verify')
check('wrapper-preserves-parent-and-verifies-first',len(classdef.bases)==1 and isinstance(classdef.bases[0],ast.Name)and classdef.bases[0].id=='Parent' and ast.unparse(init.body[0])=='verify_revision()' and 'super().__init__'in ast.unparse(init.body[1]) and ast.unparse(verify.body[0])=='super().verify()' and ast.unparse(verify.body[1])=='verify_revision()')
oldcli=(R/'apoly/theory360_search.py').read_text();newcli=(R/'apoly/theory360_search_v2.py').read_text();check('cli-only-exact-backend-name-change',oldcli.replace('theory360_live_search_current','theory360_live_search_current_v2')==newcli)
# Explicitly exercise the inactive integrity wall; this never instantiates search or a native receiver.
import theory360_live_search_current_v2 as module
try:module.verify_revision();wall={'rejected':False}
except ValueError as e:wall={'rejected':True,'reason':str(e)}
check('inactive-wrapper-rejects',wall=={'rejected':True,'reason':'unreviewed dependency boundary'},wall)
cur=read(conf['data']['atlas']);parent=read(cur['parent_manifest']);pub=read('theory360-current-context-publication.json');cols=['nodes','edges','higher_cells','proof_routes','residual_signatures'];check('append-only-parent-manifest',sha(cur['parent_manifest'])==cur['parent_manifest_sha256']==pub['parent']['sha256'] and cur['parent_semantic_digest']==parent['target_semantic_digest'])
for c in cols:
 x=cur['collections'][c];px=parent['collections'][c];d=cur['deltas'][c]
 check('zero-row-'+c,x['delta_length']==d['record_count']==0 and x['parent_length']==x['target_length']==px['target_length'] and x['target_collection_digest']==px['target_collection_digest'] and (R/d['path']).read_bytes()==b'' and sha(d['path'])==d['file_sha256'])
old=fast_materialize(cur['parent_manifest']);target={**cur['top_level_overlay'],**{c:old[c]for c in cols}};check('independent-overlay-target-semantic',digest(target)==cur['target_semantic_digest'])
expected_fields={**parent['top_level_overlay'],**pub['root_current_fields']};check('only-declared-current-metadata-changes',expected_fields==cur['top_level_overlay'] and pub['mathematical_rows_added']==pub['mathematical_rows_rewritten']==0 and pub['global_counts']==parent['top_level_overlay']['global_counts'] and pub['grammar_total']==45737 and pub['coordinate_total']==1443)
newfields=pub['root_current_fields'];bad=[{'field':k,'pin':p}for k,p in newfields.items()if isinstance(p,dict)and 'path'in p and sha(p['path'])!=p['sha256']];check('new-current-pointers-physical',not bad,{'failures':bad})
check('stale-pointer-issue-resolved',newfields['current_canonical_trajectories']['path']=='theory360-canonical-trajectories.json' and newfields['current_literal_goal_revision']['path']=='adjudication/theory360/manifest.json' and newfields['current_portable_contracts']['path']=='theory360-mechanism-contracts.json' and cur['top_level_overlay']['current_receiver_scope_clarifications']==parent['top_level_overlay']['current_receiver_scope_clarifications'] and newfields['inherited359_receiver_scope_clarification_intentionally_retained']is True)
check('current-v3-and-conventions',newfields['current_root_adjudication']['path']=='theory360-commitment-adjudication-v3.json' and newfields['current_original_question_context']['path']=='theory360-question-context-v3.json' and newfields['current_coordinate_conventions']['path']=='theory360-coordinate-conventions.json' and newfields['current_admission_evidence_refinement']['path']=='theory360-admission-evidence-refinement.json')
check('maintained-current-config-byteexact',(R/'search-current.json').read_bytes()==(R/'theory360-search-current-v2.json').read_bytes());check('maintained-current-manual-byteexact',(R/'search-manual.md').read_bytes()==(R/'theory360-search-manual-v2.md').read_bytes())
manual=(R/'theory360-search-manual-v2.md').read_text();oldmanual=(R/'theory360-search-manual.md').read_text();expected_manual=oldmanual.replace('current Theory360','current Theory360 metadata revision2',1).replace('`apoly/theory360_search.py`','`apoly/theory360_search_v2.py`').replace('`theory360-search-current.json` and `theory360-search-manual.md`','`theory360-search-current-v2.json` and `theory360-search-manual-v2.md`').replace('apoly/theory360_search.py ','apoly/theory360_search_v2.py ')
check('manual-preserves-v1-with-documented-revision',manual.startswith(expected_manual) and 'zero-row current-context overlay'in manual[len(expected_manual):] and 'matching frozenconfiguration'in manual[len(expected_manual):])
check('current-config-math-inventory-unchanged',conf['manual_receiver_bindings']['records']==69 and conf['manual_receiver_bindings']['new_native_interfaces']==6 and conf['retained_question_context']['original_questions']==63 and conf['reviewed_portable_native_contracts']['contracts']==14 and conf['runtime_revision']['actual_native_ports_changed']is False and conf['runtime_revision']['new_ports']==conf['runtime_revision']['new_profiles']==0 and conf['automatic_promotions']==0)
out={'schema':'Theory360IndependentCurrentMetadataRevisionReview-v2','created_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reviewed_revision_manifest':{'path':revision,'sha256':sha(revision)},'reviewed_inactive_backend':m['reviewed_unactivated_backend'],'checks':checks,'failures':fail,'advisory_safe_for_root_sole_EXTENSION_SHA_replacement':not fail,'authorized_only_replacement':"EXTENSION_SHA='PENDING' -> EXTENSION_SHA='"+expected+"'",'native_constructor_replays':0,'new_mathematical_rows':0,'closure_and_successor_pending':True,'automatic_promotions':0,'initial_guard_count_parser_correction':'The initial text counter counted both the assignment and the normalization string. Exactly one complete assignment line is required; the digest literal after activation occurs only there. All initial nonparser checks passed.'}
(O/'current-revision-review-v2.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps({'checks':len(checks),'failures':fail,'safe_for_root_sole_literal_activation':not fail},indent=2))

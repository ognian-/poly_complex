#!/usr/bin/env python3
"""Verify sole-literal activations and active review freeze without construction."""
import ast,datetime,gzip,hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[4];O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
def read(p):return json.loads((R/p).read_text())
def sha(p):return hashlib.sha256((R/p).read_bytes()).hexdigest()
def digest_file(pin):return(R/pin['path']).is_file()and sha(pin['path'])==pin['sha256']and ('bytes'not in pin or(R/pin['path']).stat().st_size==pin['bytes'])
checks={};fail=[]
def check(n,t,d=None):
 checks[n]={'passed':bool(t),'detail':d}
 if not t:fail.append(n)
def field_value(src,name):
 rows=[x for x in ast.parse(src).body if isinstance(x,ast.Assign)and any(isinstance(t,ast.Name)and t.id==name for t in x.targets)]
 assert len(rows)==1
 return ast.literal_eval(rows[0].value)
mat=read('theory360-runtime-dependencies.json');rev=read('theory360-search-revision-dependencies.json');na=read('theory360-native-activation.json');ca=read('theory360-current-context-activation.json');freeze_path='campaign-code/theory360/review/runtime/active-v2-freeze-v1.json';f=read(freeze_path)
for label,src_path,field,manifest_path,manifest,receipt,before,after,hashkey in [('native','apoly/theory360_services.py','DEPENDENCY_SHA','theory360-runtime-dependencies.json',mat,na,'service_before','service_after','reviewed_unactivated_service'),('current','apoly/theory360_live_search_current_v2.py','EXTENSION_SHA','theory360-search-revision-dependencies.json',rev,ca,'backend_before','backend_after','reviewed_unactivated_backend')]:
 src=(R/src_path).read_text();value=field_value(src,field);line=field+"='"+value+"'";normalized=src.replace(line,field+"='PENDING'",1);normalized_sha=hashlib.sha256(normalized.encode()).hexdigest()
 check(label+'-sole-activation',value==sha(manifest_path)and src.splitlines().count(line)==1 and src.count(line)==1 and normalized_sha==manifest[hashkey]['sha256']==receipt[before]['sha256'] and len(normalized.encode())==receipt[before]['bytes'])
 check(label+'-physical-after-pin',digest_file(receipt[after])and receipt[after]['path']==src_path and receipt[before]['path']==src_path)
 check(label+'-zero-authority-change',receipt['automatic_promotions']==0 and (receipt.get('changed_mathematical_rows',receipt.get('mathematical_rows_changed'))==0))
 if label=='current':check('current-exact-frozen-reviewed-draft',(O/'reviewed-v2-wrapper-draft.py').read_text()==normalized)
check('native-independent-review-association',digest_file(na['draft_review'])and digest_file(na['independent_publication_integrity'])and all(digest_file(x)for x in na['review_receipts'])and na['draft_review']['path']=='campaign-code/theory360/review/runtime/draft-freeze-v1.json'and na['independent_publication_integrity']['path']=='campaign-code/theory360/review/final-integrity/manifest-v1.json')
check('current-independent-review-association',digest_file(ca['independent_boundary_review'])and digest_file(ca['mathematical_service_activation'])and digest_file(ca['revision_dependencies'])and ca['independent_boundary_review']['path']=='campaign-code/theory360/review/final-integrity/current-revision-review-v2.json'and ca['mathematical_service_activation']['path']=='theory360-native-activation.json')
r=read(ca['independent_boundary_review']['path']);check('current-review-explicit-pass',r['advisory_safe_for_root_sole_EXTENSION_SHA_replacement']is True and not r['failures']and len(r['checks'])==23 and all(x['passed']is True for x in r['checks'].values()))
check('precheck-failures-before-mutation-recorded','no mutation occurred'in na['precheck_correction']and'before mutation'in ca['precheck_correction'])
profiles=read('campaign-code/theory360/review/runtime/draft/profiles-receipt.json');bad=[]
for row in profiles['profiles']:
 raw=row['raw'];b=gzip.decompress((R/raw['path']).read_bytes())
 if not digest_file(raw)or len(b)!=raw['uncompressed_bytes']or hashlib.sha256(b).hexdigest()!=raw['uncompressed_sha256']:bad.append(row['profile'])
check('ten-native-draft-receipt-positive-association',profiles['actual_profiles']==10 and len(profiles['profiles'])==10 and all(x['status']=='constructed'and x['checker_calls']==1 for x in profiles['profiles'])and all(x['rejected']is True for x in profiles['controls'])and not bad and profiles['old_positive_constructors_executed']==0,{'raw_receipt_failures':bad})
fp={p['path']:p for p in f['pins']};base={p['path']:p for p in mat['pins']+rev['pins']};bad=[p['path']for p in f['pins']if not digest_file(p)]
check('active-freeze4384-physical-pins',len(f['pins'])==len(fp)==f['complete_review_pins']==4384 and not bad,{'failures':bad})
check('all4361-plus14-immutable-pins-conserved',f['native_immutable_dependency_pins']==len(mat['pins'])==4361 and f['revision_dependency_pins']==len(rev['pins'])==14 and len(base)==4375 and all(k in fp and fp[k]['sha256']==v['sha256']for k,v in base.items()))
check('active-freeze-association',f['backend_activation_sha']==sha('theory360-search-revision-dependencies.json')and f['service_activation_sha']==sha('theory360-runtime-dependencies.json')and fp['apoly/theory360_services.py']['sha256']==na['service_after']['sha256']and fp['apoly/theory360_live_search_current_v2.py']['sha256']==ca['backend_after']['sha256']and f['parent_ready_received']is True and f['inactive_bypasses']==0)
check('maintained-docs-equal-frozen-v2',(R/'search-current.json').read_bytes()==(R/'theory360-search-current-v2.json').read_bytes()and(R/'search-manual.md').read_bytes()==(R/'theory360-search-manual-v2.md').read_bytes()and f['config']=='theory360-search-current-v2.json'and f['manual']=='theory360-search-manual-v2.md')
check('ledger-mutable-excluded-from-runtime-freeze',f['ledger_and_current_frontier_not_pinned_for_runtime']is True and not any(p in fp for p in ['discovery-frontier/commitments-v1.jsonl','research-frontier-current.json','global-relation-complex-roadmap.md']))
ledger=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes();check('pre-closure-ledger-still292',len(ledger.splitlines())==292 and hashlib.sha256(ledger).hexdigest()=='1cc997233e56b18bb8158ac5e9b80848d980ac6de1e72e20dbe6718aac8cb0c1')
check('successor-not-yet-published',not(R/'planning/after-theory360/scope-v1.json').exists())
# Actual activated boundary verification only; no receiver or search instance is constructed.
import theory360_services, theory360_live_search_current_v2
try:theory360_services.verify();theory360_live_search_current_v2.verify_revision();verified=True;error=None
except Exception as e:verified=False;error=str(e)
check('actual-activated-verifiers-pass',verified,{'error':error,'native_constructor_calls':0})
out={'schema':'Theory360IndependentPostactivationContinuity-v1','created_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation_receipts':[{'path':p,'sha256':sha(p)}for p in ['theory360-native-activation.json','theory360-current-context-activation.json']],'active_runtime_freeze':{'path':freeze_path,'sha256':sha(freeze_path)},'checks':checks,'failures':fail,'native_constructor_replays':0,'actual_verifier_calls':2,'current_runtime_lanes_in_progress':True,'closure_and_successor_pending':True,'automatic_promotions':0}
(O/'postactivation-continuity-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps({'checks':len(checks),'failures':fail,'native_constructor_replays':0},indent=2))

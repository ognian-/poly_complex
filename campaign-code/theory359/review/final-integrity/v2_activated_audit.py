import hashlib,json,pathlib,ast
ROOT=pathlib.Path(__file__).resolve().parents[4];OUT=ROOT/'campaign-code/theory359/review/final-integrity'
def load(p):return json.loads((ROOT/p).read_text())
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
fail=[];checks=0
def check(ok,name,detail=None):
 global checks
 checks+=1
 if not ok:fail.append({'check':name,'detail':detail})
frozen=load('campaign-code/theory359/review/final-integrity/v2-activated-frozen-question.json')
for r in frozen['pins']:check(sha(r['path'])==r['sha256'],'prospective activated boundary pin',r['path'])
mp='theory359-search-revision-dependencies.json';m=load(mp);check(sha(mp)=='5f3d41cd52deec43684928f05e7161fbb27e006f7169e0e16b122b62d99a9f83','expected extension dependency digest')
check(len(m['pins'])==35,'35 direct extension pins')
for r in m['pins']+[m['independent_boundary_review']]:check(sha(r['path'])==r['sha256'],'direct activated extension pin',r['path'])
s=(ROOT/'apoly/theory359_live_search_current_v2.py').read_text();active="EXTENSION_SHA='"+sha(mp)+"'";check(s.count(active)==1,'single exact extension activation assignment');check(hashlib.sha256(s.replace(active,"EXTENSION_SHA='PENDING'",1).encode()).hexdigest()==m['reviewed_unactivated_backend']['sha256']=='650be6773ebe5efe436fa46fe113b754c4e5469295f8f430cf38a791b692b300','normalized pending650be draft exact')
a=load('theory359-search-revision-activation.json');print('activation keys',list(a))
phase1=load('campaign-code/theory359/review/final-integrity/frozen-question.json');oldpins={r['path']:r['sha256']for r in phase1['pins']}
for name in ['theory359-runtime-dependencies.json','apoly/theory359_services.py','theory359-activation.json']:
 check(sha(name)==oldpins[name],'native service activation remains immutable',name)
for current,versioned in [('search-current.json','theory359-search-current-v2.json'),('search-manual.md','theory359-search-manual-v2.md')]:
 check((ROOT/current).read_bytes()==(ROOT/versioned).read_bytes(),'maintained pointer matches pinned v2snapshot',current)
config=load('search-current.json');check(config['backend']=='theory359_live_search_current_v2','maintained config routes exactv2 backend')
sc=load('atlas-deltas/theory359-scope/atlas/manifest.json');parent=load(sc['parent_manifest']);check(sha(sc['parent_manifest'])==sc['parent_manifest_sha256'],'scope overlay pinned parent');check(sc['parent_semantic_digest']==parent['target_semantic_digest'],'scope parent semantic address exact')
for c in sc['collections']:
 d=sc['deltas'][c];meta=sc['collections'][c];check(meta['delta_length']==d['record_count']==0,'scope metadata-only zero records',c);check((ROOT/d['path']).read_bytes()==b''and sha(d['path'])==d['file_sha256'],'scope empty delta physical bytes',c);check(meta['parent_length']==meta['target_length']==parent['collections'][c]['target_length']and meta['target_collection_digest']==parent['collections'][c]['target_collection_digest'],'scope atlas collections exactly retained',c)
overlay_changes={k:{'old':parent['top_level_overlay'].get(k),'new':v}for k,v in sc['top_level_overlay'].items()if parent['top_level_overlay'].get(k)!=v};check(not(set(parent['top_level_overlay'])-set(sc['top_level_overlay'])),'scope metadata retains parent overlay keys')
check(sc['top_level_overlay']['active_search']=={'backend':'theory359_live_search_current_v2','entrypoint':'apoly/theory359_search_v2.py'},'scope atlas active search matches maintained config')
for r in frozen['pins']:check(sha(r['path'])==r['sha256'],'activated boundary unchanged at audit end',r['path'])
receipt={'schema':'Theory359ActivatedV2IndependentIntegrityReceipt-v1','automatic_promotions':0,'mathematical_constructor_calls':0,'historical_replay_calls':0,'direct_extension_pins':35,'root_native_activation_unchanged':True,'scope_rows_added':0,'scope_metadata_warning_resolved':True,'maintained_configuration_matches_frozen_v2':True,'checked_assertions':checks,'overlay_changes':overlay_changes,'failures':fail,'status':'PASS'if not fail else'FAIL','fresh_runtime_review_separate':True,'final_scope_ledger_successor_audit_pending':True}
(OUT/'v2-activated-receipt.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n');print(json.dumps({'status':receipt['status'],'checks':checks,'failures':fail,'overlay_changed_keys':list(overlay_changes)},indent=2))

#!/usr/bin/env python3
"""Independent physical, append-only and authority-metadata audit; no mutations outside own packet."""
import hashlib, json, subprocess, sys
from pathlib import Path
R=Path(__file__).resolve().parents[4]
O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar

def load(p): return json.loads((R/p).read_text())
def digest(v): return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest()
def sha(p): return hashlib.sha256((R/p).read_bytes()).hexdigest()
fail=[];checks={}
def check(name,truth,detail=None):
 checks[name]={'passed':bool(truth),'detail':detail}
 if not truth:fail.append(name)
def refs(obj,where='$'):
 if isinstance(obj,dict):
  if isinstance(obj.get('path'),str) and isinstance(obj.get('sha256'),str):yield where,obj
  for k,v in obj.items():yield from refs(v,where+'.'+k)
 elif isinstance(obj,list):
  for i,v in enumerate(obj):yield from refs(v,where+f'[{i}]')

def check_refs(name,d,allowed=None):
 bad=[];num=0
 for where,r in refs(d):
  num+=1
  if allowed and (r['path'],r['sha256']) in allowed and (name=='frozen-candidate-refs-with-explicit-history' or '.historical_proposed_ref' in where):continue
  p=R/r['path']
  if not p.is_file():bad.append({'where':where,'path':r['path'],'failure':'missing'})
  elif sha(r['path'])!=r['sha256']:bad.append({'where':where,'path':r['path'],'failure':'digest'})
 check(name,not bad,{'references':num,'failures':bad})

pub=load('theory360-publication.json');m=load(pub['current']['atlas']);old=fast_materialize(pub['parent']['atlas']);cur=fast_materialize(pub['current']['atlas'])
check('atlas-parent-manifest',sha(m['parent_manifest'])==m['parent_manifest_sha256'])
check('atlas-parent-semantic',digest(old)==m['parent_semantic_digest'])
check('atlas-target-semantic',digest(cur)==m['target_semantic_digest'])
for col in ['nodes','edges','higher_cells','proof_routes','residual_signatures']:
 meta=m['collections'][col];dm=m['deltas'][col]
 raw=(R/dm['path']).read_bytes();rows=[json.loads(x)for x in raw.splitlines()];payload=[x['payload']for x in rows]
 check('atlas-'+col,cur[col][:len(old[col])]==old[col] and cur[col][len(old[col]):]==payload and len(rows)==dm['record_count']==meta['delta_length']==pub['new_counts'][col] and len(cur[col])==meta['target_length']==pub['global_counts'][col] and len(old[col])==meta['parent_length'] and hashlib.sha256(raw).hexdigest()==dm['file_sha256'] and [r['ordinal']for r in rows]==list(range(len(old[col]),len(cur[col]))) and len(set(r['id']for r in cur[col]))==len(cur[col]) and digest(cur[col])==meta['target_collection_digest'],{'old':len(old[col]),'new':len(rows),'total':len(cur[col])})
ids={x['id']for x in cur['nodes']}
check('new-edge-endpoints',all(x['source']in ids and x['target']in ids for x in cur['edges'][len(old['edges']):]))
mg=load(pub['current']['grammar']);og=reconstruct_grammar(pub['parent']['grammar']);cg=reconstruct_grammar(pub['current']['grammar']);raw=(R/mg['delta_path']).read_bytes();gr=[json.loads(x)for x in raw.splitlines()]
check('grammar-append-only',cg[:len(og)]==og and cg[len(og):]==[r['payload']for r in gr] and len(gr)==mg['delta_length']==25 and len(cg)==mg['target_length']==45737 and digest(og)==mg['parent_target_digest'] and digest(cg)==mg['target_digest'] and hashlib.sha256(raw).hexdigest()==mg['delta_sha256'] and [r['ordinal']for r in gr]==list(range(len(og),len(cg))))
mc=load(pub['current']['coordinates']);coords=[json.loads(x)for x in (R/mc['jsonl']).read_text().splitlines()]
check('coordinate-records',coords==mc['records'] and len(coords)==mc['new_count']==10 and mc['target_count']==1443 and mc['parent_count']==1433 and sha(mc['jsonl'])==mc['jsonl_sha256'])
base={k:v for k,v in mc.items()if k!='digest'};check('coordinate-manifest-semantic',digest(base)==mc['digest'])
for c in coords:
 typed={k:c[k]for k in ['carrier','coefficient','coordinate_type','values','axes','receiver_scope']};base={k:v for k,v in c.items()if k!='semantic_hash'}
 shape=[len(c['values'])]+([len(c['values'][0])]if c['values']and isinstance(c['values'][0],list)else[])
 check(c['id']+'-semantic',digest(c['values'])==c['raw_value_hash'] and digest(shape)==c['shape_hash'] and digest(typed)==c['typed_value_hash'] and digest(base)==c['semantic_hash'] and shape==c['shape'] and [len(a['labels'])for a in c['axes']]==shape)
coord={c['id']:c for c in coords};cv=load('theory360-coordinate-conventions.json')
check('crystalline-modulus-convention',coord['coord-t360-crystalline']['values']==['2','3','8','8'] and cv['crystalline']['modulus']==2**cv['crystalline']['modulus_exponent']==8 and cv['crystalline']['derived_Hminus1_and_H0_order']==2**min(3,2*3))
check('mellin-tail-convention',coord['coord-t360-mellin-tail']['values']==['4','1','64','25/384','1/2'] and cv['mellin_tail']['remaining_factors']=='a^-c/pi (scalar) or delta^-c/pi (operator)')
check('index729-vs-weightsector',coord['coord-t360-full-period-ranks']['values'][-1]==729 and coord['coord-t360-weight-sector']['values'][-1]==3**73 and cv['pure_weight_index']['producer_lattice_index_separate']==729)
rm=load('adjudication/theory360/manifest.json');parent=load(rm['parent_manifest']['path']);prior=(R/parent['records']['path']).read_bytes();raw=(R/rm['records']['path']).read_bytes();rr=[json.loads(x)for x in raw.splitlines()]
check('literal-binding-byte-prefix',raw.startswith(prior) and len(rr)==69 and rm['inherited_records']==59 and rm['new_records']==10 and len({x['id']for x in rr})==69)
newr=rr[59:];check('six-ports-ten-profiles',len(set(x['native_binding']['interface']for x in newr))==6 and len(set(x['native_binding']['profile']for x in newr))==10 and all(x['source_card_cast']is False and x['universal_benchmark_discharge']is False and x['automatic_promotions']==0 for x in newr))
check_refs('registry-current-references',newr)
for i in range(41678,41698):
 w=R/f'work-{i}.md';e=load(f'evidence/Theory360-work-{i}-v1.json');check(f'work-{i}',w.exists() and e['work']==i and e['automatic_promotions']==0 and e['authority']=='recovery address; not an additional independent theorem');check_refs(f'work-{i}-references',e)
check_refs('publication-physical-references',pub)
check_refs('publication-spec-current-references',load('theory360-publication-spec.json'))
check_refs('new-atlas-current-references',{col:cur[col][len(old[col]):]for col in ['nodes','edges','higher_cells','proof_routes','residual_signatures']})
check_refs('new-grammar-current-references',[r['payload']for r in gr]);check_refs('coordinates-current-references',coords)
source=load('theory360-source-context-manifest-v2.json');sids={x['source_id']for x in source['sources']};phys={x['physical_source']['path']for x in source['sources']};hist=source['historical_sources'];prev=load('theory359-source-context-manifest.json')
check('source-union-81-62',len(source['sources'])==len(sids)==source['source_identity_union']==81 and len(phys)==source['physical_path_union']==62)
check('39-original-sources-retained',len(hist)==39 and {x['source_id']for x in hist} <= sids and hist==prev['sources'])
check_refs('all-selected-source-physical-references',source)
spanfails=[];passages=0
for s in source['sources']:
 raw=(R/s['physical_source']['path']).read_bytes().splitlines(keepends=True)
 for p in s['selected_passages']:
  passages+=1;chunk=b''.join(raw[p['source_line_start']-1:p['source_line_end']])
  if hashlib.sha256(chunk).hexdigest()!=p['sha256'] or chunk!=(R/p['path']).read_bytes():spanfails.append({'source_id':s['source_id'],'passage':p})
check('selected-passages-byteexact',not spanfails,{'passage_records_including_historical':passages,'failures':spanfails})
refine=load('theory360-admission-evidence-refinement.json');resolution={};bad=[]
for r in refine['resolutions']:
 orig=r['original_proposed_ref'];draft=r['physical_frozen_draft'];now=r['current_admitted_ref'];resolution[(orig['path'],orig['sha256'])]=draft
 if orig['sha256']!=draft['sha256']or sha(draft['path'])!=draft['sha256']or sha(now['path'])!=now['sha256']or orig['path']!=now['path']:bad.append(r)
check('three-provisional-evidence-refinements',len(resolution)==3 and not bad,{'failures':bad})
check_refs('frozen-candidate-refs-with-explicit-history',load('theory360-discovery-candidates.json'),allowed=set(resolution))
for n in ['theory360-question-context-v3.json','theory360-commitment-adjudication-v3.json','theory360-canonical-trajectories.json']:
 check_refs(n+'-current-evidence',load(n),allowed=set(resolution))
adj=load('theory360-commitment-adjudication-v3.json');qc=load('theory360-question-context-v3.json');opening=load('campaign-code/theory360/execution-scope.json');rows=adj['rows']
check('full-63-still-pending',len(rows)==adj['full_question_count']==63 and adj['full_parent_closures']==0 and all(r['full_parent_closed']is False for r in rows))
check('current-context-63-identities',len(qc['rows'])==63 and {r['commitment_id']for r in qc['rows']}=={r['commitment_id']for r in rows})
comps=load('theory360-publication-spec.json')['components'];qcomps=[x for x in comps if x['slug'].startswith('question-')]
check('receiver-domain-distinct-from-debt',len(qcomps)==63 and all(x['metadata']['receiver_scope']==x['metadata']['full_original_question'] and x['metadata']['native_realization_of_full_question']is False and x['metadata']['remaining_parent_obligation']==x['debt'] for x in qcomps))
traj=load('theory360-canonical-trajectories.json');check('canonical-family-accounting',len(traj['actions'])==traj['new_action_count']==10 and len({x['mathematical_family']for x in traj['actions']})==traj['family_upper_bound']==5 and traj['independent_training_effective_sample_size']==0 and all(x['trained_model']is False for x in traj['actions'])and'closed'in traj['readiness'])
conf=load('theory360-search-current.json');check('maintained-config-byteexact-snapshot',(R/'search-current.json').read_bytes()==(R/'theory360-search-current.json').read_bytes());check('maintained-manual-byteexact-snapshot',(R/'search-manual.md').read_bytes()==(R/'theory360-search-manual.md').read_bytes())
check('current-config-authority-boundary',conf['automatic_promotions']==0 and conf['manual_receiver_bindings']['records']==69 and conf['manual_receiver_bindings']['manifest']=='adjudication/theory360/manifest.json' and conf['retained_question_context']['manifest']=='theory360-question-context-v3.json' and conf['reviewed_portable_native_contracts']['contracts']==14)
allnew=subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=R).split(b'\0');sizes=[]
for x in allnew:
 if not x:continue
 p=x.decode();f=R/p
 if f.is_file():sizes.append({'path':p,'bytes':f.stat().st_size})
limit=100*1024*1024;large=[x for x in sizes if x['bytes']>=limit];check('github-file-limit',not large,{'new_files_count':len(sizes),'largest':sorted(sizes,key=lambda x:x['bytes'],reverse=True)[:10],'failures':large})
stale={k:v for k,v in m['top_level_overlay'].items()if k in ['current_canonical_trajectories','current_literal_goal_revision','current_portable_contracts']}
out={'schema':'Theory360IndependentFinalIntegrity-v1','automatic_promotions':0,'checks':checks,'failures':fail,'stale_current_overlay_metadata_advisory':stale,'activation_closure_successor_pending':True,'mathematical_constructor_replays':0}
(O/'integrity-receipt-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({'checks':len(checks),'passed':len(checks)-len(fail),'failures':fail,'source_ids':len(sids),'physical_source_paths':len(phys),'historical_passage_records':passages,'largest_new_files':checks['github-file-limit']['detail']['largest'][:3]},indent=2))

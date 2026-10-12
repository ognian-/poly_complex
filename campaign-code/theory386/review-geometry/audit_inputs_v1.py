from pathlib import Path
import json,gzip,hashlib
P=Path(__file__).resolve().parent;G=P.parent/'geometry'
def get(n):return json.load(gzip.open(G/n,'rt')if n.endswith('.gz')else open(G/n))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
s=G/'seal-v1.json';assert digest(s)=='b70f4897e0981aa8038e94b274489f1874f3a838fabd2ddae7ab923c261adc99'
seal=get('seal-v1.json')
for f in seal['files']:
 p=Path(f['path']);assert p.stat().st_size==f['bytes']and digest(p)==f['sha256'],p
A=get('compact-assignment-v1.json');B=get('all592-binding-passes-v1.json.gz')['rows'];F=get('all200-facet-passes-v1.json.gz')['rows'];S=get('all12-literal-source-action-passes-v1.json')['rows'];T=get('all16-successor-test-outcomes-v1.json')['rows'];families=get('receiver-family-probes-v1.json')['rows']
assert len(B)==592 and len(F)==200 and len(S)==12 and len(T)==16 and len(families)==14
for i,(a,b)in enumerate(zip(A['bindings'],B)):
 assert b['ordinal']==i and (a['commitment_id'],a['facet_id'])==(b['commitment_id'],b['facet_id'])
 for k in ['all_context_refs','latest_coverage_ref','latest_residual_refs','completed_clause_refs']:assert a[k]==b[k],(i,k)
 assert b['complete_context_occurrences_resolved']==len(b['all_context_refs'])
 assert b['all_contexts_consumed']and b['prior_residual_preserved']and not b['full_parent_closed']and not b['comparison_proves_original_receiver_map']
for f in F:
 assert f['bindings']==[b['ordinal']for b in B if b['facet_id']==f['facet_id']]
 for r in f['new_family_refs']:assert 0<=int(r['json_pointer'].split('/')[-1])<14
 assert not f['full_parent_closed']
assert sum(len(b['all_context_refs'])for b in B)==1415
reads=get('literal-source-reads-v1.json');sources=[]
for i,r in enumerate(reads):
 p=Path(r['path']);assert digest(p)==r['sha256']and p.stat().st_size==r['bytes']
 lines=p.read_bytes().decode().splitlines();text='\n'.join(lines[r['start_line']-1:r['end_line']]);assert text==r['excerpt'],i
 sources.append(dict(index=i,path=str(p),sha256=r['sha256'],range=[r['start_line'],r['end_line']],excerpt_sha256=hashlib.sha256(text.encode()).hexdigest(),literal_action_ordinals=r['literal_action_ordinals']))
for a in S:
 assert any(a['inventory_ordinal']in r['literal_action_ordinals']for r in reads)
 assert not a['actual_source_action_complete']and a['pending_original_action_retained']
(P/'input-audit-v1.json').write_text(json.dumps(dict(primary_seal_sha256=digest(s),all_sealed_files_verified=len(seal['files']),counts=dict(bindings=592,facets=200,parents=16,literal_source_actions=12,tests=16,contexts=1415,experiment_families=14),all_binding_context_and_prior_residual_refs_equal=True,all_source_actions_pending=True,literal_source_excerpts=sources,root_adjudicated=False,automatic_promotions=0),indent=2)+'\n')
print('AUDIT PASS',len(seal['files']),len(reads))

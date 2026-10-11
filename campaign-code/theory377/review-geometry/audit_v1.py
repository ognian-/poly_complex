from pathlib import Path
import json,gzip,hashlib,collections,datetime,urllib.request,concurrent.futures
ROOT=Path('/home/ogi-agent/github/poly_complex'); G=ROOT/'campaign-code/theory377/geometry'; O=G.parent/'review-geometry'
def read(p):
 b=p.read_bytes(); return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pin(p):return {'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)}
seal=read(G/'seal-v1.json'); sealchecks=[]
for ref in seal['files']:
 p=Path(ref['path']); good=p.exists() and sha(p)==ref['sha256'] and p.stat().st_size==ref['bytes']
 sealchecks.append({'path':str(p),'pass':good})
assert all(x['pass'] for x in sealchecks)
payload=read(G/'input-payload-v1.json')
parents=read(G/'16-individual-parent-passes-v1.json.gz')['parents']
bindings=read(G/'633-individual-binding-passes-v1.json.gz')['bindings']
facets=read(G/'217-individual-facet-passes-v1.json')['facets']
actions=read(G/'12-literal-GLOBAL-source-action-passes-v1.json.gz')['actions']
inputs=read(G/'9-completed-local-input-policies-v1.json.gz')['inputs']
assert [len(x) for x in [parents,bindings,facets,actions,inputs]]==[16,633,217,12,9]
assert len({(x['commitment_id'],x['facet_id']) for x in bindings})==633
assert {x['facet_id'] for x in bindings}=={x['facet_id'] for x in facets}
byid={x['facet_id']:x for x in facets}
assert all(b['new_receiver_pass']==byid[b['facet_id']] for b in bindings)
# Compare literal binding wrappers to the frozen input payload rather than trusting counts.
payloadmap={(b['commitment_id'],b['facet_id']):b for b in payload['incidences']}
assert set(payloadmap)=={(b['commitment_id'],b['facet_id']) for b in bindings}
ctx=[]
for b in bindings:
 original=payloadmap[(b['commitment_id'],b['facet_id'])]
 retained=b['full_literal_binding_and_contexts']
 ctx.append({'commitment_id':b['commitment_id'],'facet_id':b['facet_id'],'literal_context_equal':retained==original})
assert all(x['literal_context_equal'] for x in ctx)
evidence={}
for f in facets:
 assert f['actual_probe_execution_claimed'] and f['actual_evaluated_receiver_pass'] and f['evidence']
 for r in f['evidence']:
  p=Path(r['path']); evidence[str(p)]=p.exists() and sha(p)==r['sha256']
assert all(evidence.values())
assert all(a['actual_probe_execution_claimed'] and a['actual_evaluated_receiver_pass'] for a in actions)
assert all(i['actual_evaluated_use'] for i in inputs)
report={'schema':'Theory377GeometryIndependentCoverageAudit-v1','counts':dict(zip(['parents','bindings','facets','GLOBAL_actions','completed_inputs'],map(len,[parents,bindings,facets,actions,inputs]))),'geometry_seal_files_verified':len(sealchecks),'geometry_seal_pass':True,'bindings_identical_to_input_payload':True,'facet_pass_references_exact':True,'distinct_facets_not_independent_experiments':True,'families':dict(collections.Counter(f['probe_family'] for f in facets)),'actual_evaluated_text_present_for_all_facets_actions_inputs':True,'substantive_review':'The ten auxiliary receiver proof families and four main constructors contain evaluated exact models and premise tests. Pass text links the named model to each receiver and names unsupplied operands. Imperative historical lead-ins are not counted as execution; completed calculations/proof paragraphs are the evidence. These are substantive bounded passes, not completion of the original native constructions.','evidence_hash_checks':evidence,'GLOBAL_ordinals':[x['GLOBAL_ordinal'] for x in actions],'all_parent_closure_recommendations':False,'automatic_promotions':0}
(O/'coverage-audit-v1.json').write_text(json.dumps(report,indent=2)+'\n')
(O/'binding-context-audit-v1.json').write_text(json.dumps(ctx,indent=2)+'\n')
(O/'geometry-seal-verification-v1.json').write_text(json.dumps(sealchecks,indent=2)+'\n')
print(json.dumps(report))

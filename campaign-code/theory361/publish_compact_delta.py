"""Root append-only compact geometry and full-question refinement publication."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json
from atlas_delta_adapter import canonical,digest_value
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,d):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(d,sort_keys=True,indent=2)+'\n')
proof='theory361-compact-adjudication.md';packet='campaign-code/theory361/compact-followup/manifest-v1.json';candidate=read('campaign-code/theory361/cone-cylinder-prospective-v1.json');a=read('theory361-commitment-adjudication.json');ctx=read('theory361-question-context.json')
by={f['facet_id']:f for f in a['new_parent_attached_facets']};definitions=[('t361-cm-elliptic-cube-map-resolution','Actual CM elliptic cube has resolved degree9 morphism to compact Fermat cubic;27 elliptic base curves/54 double points; eta=-1 gives Q-defined alternative.','Mark actual integral pushforward and exceptional contributions; degree9 not integral inverse; chosen K/CM markings and target distinct.'),('t361-elliptic-cone-compact-cycle-correspondence','Thirty actual elliptic cones give smooth ruled resolutions and compact loop-times-complete-P1 cycles; exceptional CM graph charts realize same line correspondence.','Exhibit actual loops and mark all ten compact coordinates/pairings and their index243 producer residuals; supply separate affine seam fillings.'),('t361-elliptic-cone-cylinder-pairing','Each actual compact cylinder image has rank2, Gram [[0,-2],[2,0]], saturation index1or2, hence3-saturated within its own rational span.','Compute relative marked positions/all-cone Smith image. Individual3-saturation does not imply sum3-saturation; possible2-index and affine boundary debt remain.')]
facets=[]
for fid,result,debt in definitions:
 old=by.get(fid)
 f=deepcopy(old) if old else dict(facet_id=fid,parents=candidate['parents'],guards=candidate['guards'],evidence=[pin('campaign-code/theory361/cone-cylinder-prospective-v1.json')])
 f.update(result=result,hypothesis=f.get('hypothesis',candidate['question']),remaining_obligation=debt,next_action=debt,status='integrated actual compact geometric operand; fullparent and marked/affine residuals pending',authority='root-adjudicated receiver-local written geometric/topological proof under explicit standard imports plus independent exact reconstruction',proof=pin(proof),independent_reviews=[pin(packet)],automatic_promotions=0,adjudicated_by='root',full_parent_closed=False,refines_historical_candidate=True,evidence=[pin(packet),pin('campaign-code/theory361/compact-followup/compact-construction-proof-v1.md'),pin('campaign-code/theory361/compact-followup/exact-receipt-v1.json')],watch_inputs=[proof,'theory361-commitment-adjudication-v2.json','theory361-question-context-v2.json','apoly/theory361_live_search_current.py','adjudication/theory361/manifest.json'])
 facets.append(f)
a['schema']='Theory361CompleteRootAdjudication-v2';a['previous']=pin('theory361-commitment-adjudication.json');a['new_parent_attached_facets']=[f for f in a['new_parent_attached_facets']if f['facet_id'] not in {x[0]for x in definitions}]+facets;a['compact_refinement']=pin(proof);a['independent_reviews'].append(pin(packet))
for r in a['rows']:
 fs=[f for f in facets if r['commitment_id']in f['parents']]
 if not fs:continue
 r['accepted_actual_math_facets']+=deepcopy(fs);r['prospective_facet_refinements']=deepcopy(fs);r['retained_facets'] += [f['facet_id']+': '+f['result']for f in fs];r['integrated_local_advances'] += [f['result']for f in fs];r['actual_new_advances'] += [f['result']for f in fs];r['new_facets_from_theory361'] += [f['facet_id']+': '+f['result']for f in fs];r['watch_inputs'] += [proof,packet];r['proofs'].append(pin(proof));r['next_action']='Consume actual resolveddegree9 CM map and rank2 cone cylinders/Gram−2J/individual3-saturation; '+ ' '.join(f['remaining_obligation']for f in fs)+' '+r['root_theory361_next_action'];r['root_theory361_next_action']=r['next_action'];r['remaining_full_question']=r['next_action']+' All originalcompletiontests and inherited facets remain pending beyond admittedscope.'
write('theory361-commitment-adjudication-v2.json',a)
ctx['schema']='Theory361RetainedQuestionContext-v2';ctx['previous']=pin('theory361-question-context.json');ctx['root_adjudication']=pin('theory361-commitment-adjudication-v2.json');ar={r['commitment_id']:r for r in a['rows']}
for r in ctx['rows']:
 full=ar[r['commitment_id']];r['root_disposition_path']='theory361-commitment-adjudication-v2.json';r['retained_facets']=full['retained_facets'];r['retained_guards']=full['retained_guards'];r['compact_geometric_refinements']=full.get('prospective_facet_refinements',[]);r['actual_local_facets']=list(dict.fromkeys(r['actual_local_facets']+[f['facet_id']for f in r['compact_geometric_refinements']]))
write('theory361-question-context-v2.json',ctx)
parent='atlas-deltas/theory361/atlas/manifest.json';m=read(parent);old=fast_materialize(parent);cols=('nodes','edges','higher_cells','proof_routes','residual_signatures');new={c:[]for c in cols}
for f in facets:
 slug=f['facet_id'].removeprefix('t361-');nid='t361-compact-'+slug
 new['nodes'].append(dict(id=nid,name=f['result'],rank=1,lineage='theory361',carrier='actual compact Fermat cubic/elliptic ruled correspondence',evidence=pin(proof),authority=f['authority'],guards=f['guards'],automatic_promotions=0,semantic_executable=False,full_parent_closed=False))
 new['edges'].append(dict(id='t361-cm-refinement-'+slug,source=nid,target=f['facet_id'],kind='additive-actual-geometric-refinement-of-frozen-prospective',evidence=pin(proof),automatic_promotions=0)) if f['facet_id']in {r['id']for r in old['nodes']} else None
 for p in f['parents']:new['edges'].append(dict(id='t361-cm-parent-'+slug+'-'+p,source=nid,target='t361-question-'+p,kind='actual-compact-operand-with-marked-and-affine-guards',evidence=pin(proof),automatic_promotions=0))
 new['proof_routes'].append(dict(id='T361-COMPACT-ROUTE-'+slug,carrier=proof,evidence=pin(proof),alternate_routes_retained=True,automatic_promotions=0))
 new['residual_signatures'].append(dict(id='T361-COMPACT-RESIDUAL-'+slug,carrier=nid,observer='markedcompact and nativeaffine comparison',kernel=f['remaining_obligation'],status='open',automatic_promotions=0))
overlay=deepcopy(m['top_level_overlay']);overlay.update(identifier='Coh_poly/Theory361-compact-discovery/v2',parent=parent,current_root_adjudication=pin('theory361-commitment-adjudication-v2.json'),current_original_question_context=pin('theory361-question-context-v2.json'),compact_geometric_adjudication=pin(proof),global_counts={c:len(old[c])+len(new[c])for c in cols})
target={**overlay,**{c:old[c]+new[c]for c in cols}};ds={};cs={}
for col in cols:
 p='atlas-deltas/theory361-compact/atlas/'+col+'.jsonl';q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();raw=''.join(canonical(dict(collection=col,ordinal=len(old[col])+i,payload=r))+'\n'for i,r in enumerate(new[col])).encode();q.write_bytes(raw);ds[col]=dict(path=p,file_sha256=sha256(raw).hexdigest(),record_count=len(new[col]));cs[col]=dict(parent_length=len(old[col]),delta_length=len(new[col]),target_length=len(target[col]),target_collection_digest=digest_value(target[col]))
p='atlas-deltas/theory361-compact/atlas/manifest.json';write(p,dict(format_version=2,parent_manifest=parent,parent_manifest_sha256=pin(parent)['sha256'],parent_semantic_digest=digest_value(old),top_level_overlay=overlay,deltas=ds,collections=cs,target_semantic_digest=digest_value(target)))
assert digest_value(fast_materialize(p))==digest_value(target)
write('theory361-compact-publication.json',dict(schema='Theory361CompactPublication-v1',parent=pin(parent),current=pin(p),new_counts={c:len(new[c])for c in cols},global_counts=overlay['global_counts'],root_adjudication=pin('theory361-commitment-adjudication-v2.json'),question_context=pin('theory361-question-context-v2.json'),compact_facets=facets,automatic_promotions=0))
# Written schemas: actual geometry is proved, no executable marking supplied.
gparent='atlas-deltas/theory361/grammar-manifest.json';og=reconstruct_grammar(gparent);gs=[]
for f in facets:gs.append(dict(id='P'+str(len(og)+len(gs)+1),name='Theory361[WrittenCompact-'+f['facet_id']+']',arity=0,input_sorts=[],output_sort='Theory361WrittenCompact-'+f['facet_id'],guards=f['guards']+[f['remaining_obligation']],semantic_executable=False,executor=None,evidence=proof,receipt=pin(proof),native_binding='none; written actualgeometry with missingmarkednativeadapter',status='root-reviewed scoped actualcompactoperand',automatic_promotions=0))
gp='atlas-deltas/theory361-compact/grammar.jsonl';q=R/gp;raw=''.join(canonical(dict(ordinal=len(og)+i,payload=r))+'\n'for i,r in enumerate(gs)).encode();assert not q.exists();q.write_bytes(raw)
write('atlas-deltas/theory361-compact/grammar-manifest.json',dict(format_version=2,kind='grammar-delta',parent_manifest=gparent,parent_manifest_sha256=pin(gparent)['sha256'],parent_length=len(og),parent_target_digest=digest_value(og),delta_path=gp,delta_sha256=sha256(raw).hexdigest(),delta_length=len(gs),target_length=len(og)+len(gs),target_digest=digest_value(og+gs)))
for i,f in enumerate(facets,41733):
 ep='evidence/Theory361-work-'+str(i)+'-v1.json';wp='work-'+str(i)+'.md';write(ep,dict(schema='Theory361WorkEvidence-v1',work=i,title=f['result'],source=pin(proof),main_review=pin(proof),authority='recoveryaddress notadditionalindependenttheorem',automatic_promotions=0));assert not (R/wp).exists();(R/wp).write_text('# Work '+str(i)+' — '+f['result']+'\n\n[Rootadjudication]('+proof+'). [Evidence]('+ep+'). Preserve field, marking, compact-to-open guards and full residuals.\n')
print('PASS actualcompactappend:3nodes',len(new['edges']),'edges3routes3residuals3writtenschemas3works; full63contextV2 preserved')

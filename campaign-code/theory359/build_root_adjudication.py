"""Root receiver-local disposition, not an automatic theorem promoter."""
import json
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,v):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);raw=json.dumps(v,indent=2,sort_keys=True)+'\n'
 if q.exists() and q.read_text()!=raw:raise ValueError('refuse changed existing artifact: '+p)
 q.write_text(raw)
a=read('campaign-code/theory359/corpus/advisory-by-question.json')
s=read('campaign-code/theory359/corpus/selected-source-pins.json')
by_source={r['source_id']:r for r in s['sources']}
# Preserve physical-source range bytes locally. A selected passage is not a full source proof.
source_refs={}
for src in s['sources']:
 path=(R/src['path']).resolve();raw=path.read_bytes()
 assert sha256(raw).hexdigest()==src['sha256']
 lines=raw.splitlines(keepends=True);passages=[]
 for k,span in enumerate(src['fresh_selected_read_spans']):
  fragment=b''.join(lines[span['start_line']-1:span['end_line']])
  assert sha256(fragment).hexdigest()==span['sha256']
  p='campaign-code/theory359/source-excerpts/'+src['source_id']+'-'+str(k)+'.tex'
  q=R/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(fragment)
  passages.append({**pin(p),'source_line_start':span['start_line'],'source_line_end':span['end_line']})
 source_refs[src['source_id']]={'source_id':src['source_id'],'physical_source':src,'selected_passages':passages,'authority':'selected source-scoped premise or research lead; complete theorem not imported'}
write('theory359-source-context-manifest.json',{'schema':'Theory359SelectedSourceContext-v1','automatic_promotions':0,'sources':list(source_refs.values()),'full_source_proofs_verified':False})
rows=[];contexts=[]
period_parents={'poly-affine-period-compactification','poly-snc-integral-weight-comparison','affine-pochhammer-full-period-producer','compiler-cm-primitive-field-extension','hodge-kuga-satake-tensor','retained-splitting-parallel-transfer'}
metric_parents={'object-jacobian-metric-gamma-rdic','poly-affine-metric-distortion','poly-log-metric-cell-adapter','gamma-diffuse-torus-subordination','rdic-normalized-diffuse-gamma','foxh-positive-heat-producer','ricci-normalized-spectral-trace-choice','semigroup-difference-regularity','gamma-stein-jump'}
work_parents={'work2-original-nonuniform-radius','exterior-schreyer-general-transfer','t356-source-filtration','ordered-circuit-work2-relift','group-tree-path-presentation','poly-work2-polynomial-extension'}
for r in a['rows']:
 cid=r['commitment_id'];old=r['full_original_question_record'];proofs=['theory359-source-adjudication.md','theory359-source-context-manifest.json'];advances=[]
 r['source_ids']=list(dict.fromkeys(r['source_ids']+[x['source_id'] for x in s['sources'] if cid in x['parent_associations']]))
 if cid in period_parents:
  proofs.append('theory359-period-adjudication.md');advances.append('Actual elliptic tubes add20 distinct missing producer directions: primitive40 alone and primitive44 with oldtori; exact44x120 regular-form period matrix. Missing16generic+24surface producers and full84 integralweight/deck comparison remain. CMboundary is actual but supplies no rational surface/KS maps. Source norm-quotient correction is narrowly quarantined.')
 if cid in metric_parents:
  proofs.append('theory359-metric-moment.md');advances.append('Full actual local SNC angular Gram/inverse, fixed-volume closed energy domain and two-sided eigenvalue comparison are constructed. Original Gamma Hilbert trace iff u>3, Schattenp iffup>3; negative moments iff0<s<u/2. Localcarrier/finite native point budgets and invariant state versus Hilbert trace remain explicit; globaladdressed metric/optimalentropy/FoxH/Linfinity analytic maps are unsupplied.')
 if cid in work_parents:
  proofs.append('theory359-work2-adjudication.md');advances.append('New aligned positive-star amplitudes recover independently and sharp optimum S/8 holds with all85 constraints. Actual F14→Z4 relationmodule rank13, integral Koszul resolution and chosen54word higher maps retain originalC4=0 and separate completions. Arbitraryrank84 optimization, integral exterior generalization, original H-series/weightedA filtration, ordered circuit and Stokes/attachment obligations remain.')
 if cid in {'hermitian-integral-saturation','retained-splitting-parallel-transfer','compiler-global-retained-choice','hodge-cubic329-producer-growth','cubic329-planes-away-directrix'}:
  proofs.extend(['theory359-field-measure-adjudication.md','theory359-descent-adjudication.md']);advances.append('Actual characteristic2 fourfold full891 geometricplane lattice rank23/discriminant4 with unresolvedindex1or2; actual coefficientGalois norm/descent gives rank12 fixed cycles and halfprojector obstruction surviving saturation. Full-plane-fixture quotientZ2 is not universal for every native supplied basis; no characteristic0 producer or markedstandingtarget follows.')
 if cid in {'t356-source-inseparable','object-variety-law-adapter','376-object-retained-transition','t356-source-cube-prior','prismatic-filtered-native-receiver','compiler-multi-rees-degeneration'}:
  proofs.append('theory359-field-measure-adjudication.md');advances.append('Actual nonzero inseparable Milnorproduct and degree-dependent inverse, actual direct cubeprior metric/dyadicmass, or native finiteGramthickness supply precisely typed local probes. Their field, coefficient, law, conditioning, semilinear and sheaf boundaries remain separate.')
 if cid=='categorical-moment-floer-adapter':
  proofs.append('theory359-metric-moment.md');advances.append('Actual intrinsic cotangent neighborhood has exact radiusLagrangian, no-containeddisks, exactmoment actiongraph and eightcritpoint integralMorse ranks1,3,3,1. This intrinsic form differs from fullambientGram; cyclictrimodule/Floer orientation/globalclosedambient supportadapter remains.')
 facets=[f for f in a['new_or_reopened_cross_lineage_facets'] if cid in f['parents']]
 proofs=list(dict.fromkeys(proofs))
 rows.append({'commitment_id':cid,'question':old['question'],'completion_test':old['completion_test'],'original_registered_next_action':r['original_registered_next_action'],'opening_record':old,'source_finding':r['fresh_source_receiver_finding'],'receiver_local_adjudication':r['receiver_mismatch_and_concrete_falsifier_or_next_construction'],'actual_new_advances':advances,'source_ids':r['source_ids'],'accepted_cross_facets':facets,'new_or_reopened_facet':r['new_or_reopened_facet'],'outcome':'partial','adjudicated_by':'root','automatic_promotions':0,'authority':'root-reviewed actual scoped proofs plus independently reconstructed computation where present; selected source-premise/guard elsewhere','full_parent_closed':False,'remaining_full_question':old['remaining_full_question'],'next_action':r['receiver_mismatch_and_concrete_falsifier_or_next_construction'],'proofs':[pin(p) for p in proofs],'source_context_refs':[source_refs[x] for x in r['source_ids']]})
 contexts.append({'commitment_id':cid,'question':old['question'],'original_registered_next_action':r['original_registered_next_action'],'source_ids':r['source_ids'],'source_context':[source_refs[x] for x in r['source_ids']],'root_disposition_path':'theory359-commitment-adjudication.json','literal_receiver_inference':False})
write('theory359-commitment-adjudication.json',{'schema':'Theory359FullQuestionRootAdjudication-v1','opening_scope':pin('campaign-code/theory359/execution-scope.json'),'source_advisory':pin('campaign-code/theory359/corpus/advisory-by-question.json'),'adjudicated_by':'root','automatic_promotions':0,'full_question_count':63,'full_parent_closures':0,'rows':rows})
write('theory359-question-context.json',{'schema':'Theory359RetainedQuestionContext-v1','automatic_promotions':0,'semantic_executable':False,'rows':contexts})
print('PASS63 root dispositions,',len(source_refs),'physical source identities verified and selected passages frozen')

from pathlib import Path
import json,gzip,hashlib,collections,datetime,copy
P=Path(__file__).parent;G=P.parent/'geometry';ROOT=Path.cwd()
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(ROOT))if p.is_absolute()and p.is_relative_to(ROOT)else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def write(name,x):(P/name).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def norm(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=pin(x['path']);assert p['sha256']==x['sha256']and p['bytes']==x['bytes'];return dict(x,**p)
  return{k:norm(v)for k,v in x.items()}
 if isinstance(x,list):return list(map(norm,x))
 return x
qual={
 't383-CM11-cubic-integral-divisor-products':'Accept rank10 and rank60 unit Smith lattices in the retained actual local marking. Equality with the full integral invariant kernel imports the completed actual Frobenius-weight dimension. A²(4,2) and A³(2,1,1) remain separately pending; no all-power or physical marking claim. The independent sparse Bezout certificate is a concrete successor algorithm.',
 't383-integral-binomial-bar-degree3-and-DGA-guard':'Accept free integral cohomology through total weight3 and the nonideal/cubic-weight denominator obstructions. This is the truncated polynomial subcomplex, not the full arbitrary-degree continuous bar or a Nygaard/Cartier object. Higher Frobenius homotopies and multiplicative filtered comparison remain pending.',
 't383-six-line-K3-resolved-product-correspondence':'Accept the actual twelve-blowup degree6 morphism and codimension2 abelian H2 correspondence nonzero on H2,0. The integral non-sign cokernel is killed by6; its invariant factors remain uncomputed. Full-SO antecedent fails, so no prescribed KS tensor follows. Poincare signs and target normalization remain explicit. K3 H1 is zero and the new tensor is not a four-H1 CM15/19 seed.',
 't383-cubic329-conic-pencil-residual-degree3':'Accept the proper integral degree3 residual R=2h²−S, using the literal no-plane input and degree-one incidence. Its AJ class stays in the old span. The full P2 conic family is a Fano surface rather than a divisor. New support does not close producer-span growth.',
 't383-supported-affine-pole-Rees-and-central-integrality':'Accept the characteristic-zero pointed-Weierstrass flat family and the changed two-component torus degeneration. The numeric fixtures are declared curves, not an unprovided native marking. Full boundary has logκ1. No proper marked specialization square or extension of the inverse elliptic response at the central fibre is supplied.',
 't383-genus2-two-node-torsion-and-fibre-Chow-test':'Accept the literal irreducible two-node family, commuting local modifications and multiplicities over the unlabelled squared-parameter base. The smooth-fibre equation only forces zero-section coefficient15 in the proposed relation; it is not Chow independence, full boundary localization, or the genus10 marking.',
 't383-original-circle-compact-evaluation-components':'Accept the exhibited regular compact disk components and their oriented evaluation tori with the declared background/spin/local-system conventions. The induced degree+1 convention does not compute the relative determinant sign between components or identify the source brane. Distinct energies prevent these two terms canceling each other at nonzero level; other components and the full MC/quilt calculation remain pending.',
 't383-literal-character-centering-prime19':'Accept the stated genus2 scalar-character cocycle, weighted center and19-adic denominator, with uniform norm7 control. The measure, coefficient lattice and nontrivial character are part of the input; no harmonic or permutation-module centering theorem is imported.',
 't383-binomial-to-actual-X3-integral-DGA-map':'Accept the actual strict integral unital map to original X3 cellular cochains with H image(4,6,4) and80 missing puncture classes. It fails strict multiplication2 equivariance. This does not rule out a chain homotopy, which must use the actual X3 power map and contractions. No geometric morphism or native operator identification follows.'}
records=[];candidates=read(G/'candidate-records-v1.json')
for r in candidates['scoped']:
 records.append({'id':r['id'],'verdict':'QUALIFY','decision':'accept-scoped-with-mandatory-qualifications','qualification':qual[r['id']],'authority':'independently reconstructed exact computation and/or receiver-local written proof with named inherited geometric inputs; not formally verified','accepted_existing_bindings':r['existing_bindings'],'accepted_existing_facets':r['existing_facets'],'whole_parent_closed':False,'automatic_promotions':0})
pending=[]
for r in candidates['pending']:
 pending.append({'id':r['id'],'verdict':'ADMIT-AS-PENDING-QUESTION','decision':'retain-source-scoped-missing-producer','qualification':r['remaining_operand'],'status':'pending','whole_parent_closed':False,'automatic_promotions':0})
rows=json.loads(gzip.decompress((G/'592-binding-coverage-v1.json.gz').read_bytes()))['rows'];families=read(G/'family-applications-v1.json')['families'];familyout=[]
prism={'CM11-full-Frobenius-and-rational-fatness','full-derived-and-coefficient-map','native-fullrank-history-phase-and-retained-map'}
extra={
 'CM11-full-Frobenius-and-rational-fatness':qual['t383-CM11-cubic-integral-divisor-products']+' '+qual['t383-integral-binomial-bar-degree3-and-DGA-guard'],
 'CM15-Albanese-class-and-actual-map-test':'The exact source needs the common principal cover, actual Betti eigenspaces and a nonzero cup matrix. Formal tensors and congruence candidates do not supply them. All old switches, directions and integral gluing remain.',
 'CM19-new-fivebranch-quotient-Prym':'The H2 graph cannot be retyped as fourH1. The exhibited elliptic types are Q(sqrt(-3)), not the retained CM19 type. Require the actual nonproduct producer and all mixed directions.',
 'all-order-original-ruled-invariant-jets':'Weighted generic scaling has Jacobian s^5 and loses inverse cotangent data at s=0. Neither it nor a declared spin component supplies the native metric, forcing, observer or full jet map.',
 'nontrivial-compact-moment-and-response':qual['t383-original-circle-compact-evaluation-components'],
 'cubic-Fano-incidence-and-index3':qual['t383-cubic329-conic-pencil-residual-degree3'],
 'nonseparating-rigidified-gluing-and-extension':qual['t383-genus2-two-node-torsion-and-fibre-Chow-test'],
 'order3-centering-retains-integral-choice':qual['t383-literal-character-centering-prime19'],
 'ordered-cover-exceptional-H1':qual['t383-six-line-K3-resolved-product-correspondence'],
 'new-moment-logCY-source-variance':qual['t383-supported-affine-pole-Rees-and-central-integrality'],
 'full-derived-and-coefficient-map':'Retain the full nilpotent map and source coefficient variance. The linear quotient is not a DGA. The actual X3 map is non-equivariant and misses80 classes. It supplies no Cartier/prismatic realization.',
 'native-fullrank-history-phase-and-retained-map':'A strict cochain map is not the missing original operation/history/state/core map; native ports remain zero. Every original charge, tie fibre, observer and coefficient guard remains operative.',
 'integral-boundary-and-original-marked-geometry':'A proper-to-affine morphism is constant, but a correspondence after removing boundary remains a new question. Rank coincidence with the new K3/Prym tensor cannot replace the full original84/95 marked boundary cone and physical periods.'}
for name,f in families.items():
 inds=[i for i,r in enumerate(rows)if r['probe_family']==name];q=extra[name]
 if name in prism:q+=' G11 source/ordinary-limit conclusions are conditional on separate root-prismatic review; this review certifies only the formal T1² twist distinction. Derived Rlim and completed exchange remain pending.'
 familyout.append({'family':name,'decision':'accept-guarded-family-application-with-review-qualifications','binding_count':len(inds),'binding_ordinals':inds,'qualification':q,'remaining_operand':f['remaining_operand'],'full_parent_closed':False,'facet_closed':False,'automatic_promotions':0})
write('coverage-family-review-v1.json',{'schema':'Theory383GeometryCoverageFamilyReview-v1','counts':dict(families=13,bindings=592,facets=200,parents=16,context_occurrences=1415,literal_source_actions=12,completed_binding_inputs=50,new_completed_scoped_inputs=8),'frozen_payload':pin(G/'full-assigned-inputs-v1.json.gz'),'families':familyout,'mathematical_families_not_binding_count':True,'automatic_promotions':0})
actions=[]
for r in read(G/'12-literal-source-action-passes-v1.json')['rows']:
 d={'inventory_ordinal':r['inventory_ordinal'],'commitment_id':r['commitment_id'],'decision':'accept-substantive-source-to-receiver-probe-keep-pending','actual_receiver_test':r['source_action_outcome']['actual_receiver_test'],'remaining_operand':r['source_action_outcome']['remaining_operand'],'exact_source_pins':r['exact_source_line_pins'],'source_action_closed':False,'source_theorem_promoted':False,'automatic_promotions':0}
 if r['inventory_ordinal']==9:d['qualification']='Root-prismatic source identification and ordinary limit are conditional on their separate review; this review checks the formal twist composition and independent nilpotent endpoint-loss hostile only.'
 actions.append(d)
write('source-review-v1.json',{'schema':'Theory383GeometrySourceReview-v1','input_audit':pin(P/'input-audit-v1.json'),'literal_excerpt_count':23,'actions':actions,'CM15_CM19_questions':pending,'all_source_actions_pending':True,'source_proximity_is_not_authority':True,'automatic_promotions':0})
services=[]
for s in read(G/'proposed-checked-services-v1.json')['services']:
 s=norm(copy.deepcopy(s));s['dependencies']=([pin(Path('campaign-code/theory361/run-python.sh')),pin(Path('campaign-code/theory358/run-python.sh'))]if s['environment']=='sage'else[])
 s['authority']='Independently reviewed separately callable bounded checked instance; root admission and common runtime validation pending.'
 s['semantic_executable']=False;s['capability']='checked-instance';s['native_composable']=False;s['native_source_port']=False;s['automatic_promotions']=0;s['registered']=False
 s['evidence'] += [pin(P/'review.md'),pin(P/'fresh-public-calls-v1.json'),pin(P/'independent-small-v1.json')]
 s['guards']=['Only the exact stated finite receiver/schema is checked. The written geometry proof supplies construction, smoothness, flatness and source-adapter hypotheses; successful output is not an automatic theorem promotion.','Direct child parsers reject duplicate fields; a separately parsing public dispatcher may canonicalize with last-key-wins. This receipt does not assert a stronger public transport guarantee.','Native composition and full parent completion remain absent.']
 s['root_adjudication_required']=True
 services.append(s)
write('proposed-checked-services-reviewed-v1.json',{'schema':'Theory383GeometryReviewedCheckedServices-v1','services':services,'independent_review_complete':True,'root_adjudicated':False,'automatic_promotions':0})
write('bounded-review-attempts-v1.json',{'schema':'Theory383GeometryReviewBounds-v1','attempts':[{'algorithm':'full transposed Smith','matrix':[2520,150],'wall_bound_seconds':180,'exit_code':124,'mathematical_conclusion':None},{'algorithm':'55 sparse unit pivots then transposed Smith on remaining2062x95 matrix','wall_bound_seconds':60,'exit_code':124,'mathematical_conclusion':None}],'successful_replacement':pin(P/'independent-cm11-v1.json'),'replayed_certificate':pin(P/'certificate-replay-v1.json'),'larger_primary_blocks_run_by_review':False,'successor_inputs':['A²(4,2): construct and certify with sparse integral unit/Bezout elimination','A³(2,1,1): independently construct and certify with the same exact method'],'automatic_promotions':0})
write('review-v1.json',{'schema':'Theory383GeometryReview-v1','baseline':'520e1d881b154f6eb9346ecc8641a5f84261555d','input_seals':[pin(G/'primary-seal-v1.json')],'overall':'accept-nine-scoped-records-with-mandatory-qualifications-and-three-guarded-checker-contracts; retain-two-producer-questions','records':records,'pending_questions':pending,'services':[{'id':s['id'],'decision':'accept-sealed-v1-guarded-entrypoint','implementation':s['implementation'],'native_composable':False,'automatic_promotions':0}for s in services],'major_qualifications':['No Hodge/KS target closure; full-SO antecedent fails on actual K3.','No native ports or parent closures; all old literal markings and requirements retained.','G11 root source and ordinary limit require the separate prismatic review.','Sparse integral Bezout method is an independently replayed successor input, not completion of either larger stopped block.'],'independent_checks':[pin(P/n)for n in ['independent-cm11-v1.json','certificate-replay-v1.json','independent-small-v1.json','fresh-public-calls-v1.json','input-audit-v1.json']],'coverage':pin(P/'coverage-family-review-v1.json'),'source_review':pin(P/'source-review-v1.json'),'review_proof':pin(P/'review.md'),'reviewed_services':pin(P/'proposed-checked-services-reviewed-v1.json'),'effort':{'unit':'estimated substantive research/implementation effort','total':6.25,'paper_to_execution':2.25,'basis':'Source adapter reconstruction, actual K3 algebraic transfer and original receiver guards count; record assembly and waiting do not.'},'source_files_and_sealed_artifacts_verified':True,'root_adjudicated':False,'automatic_promotions':0})
files=[pin(q)for q in sorted(P.iterdir())if q.is_file()and q.name!='seal-v1.json'];assert all(q['bytes']<100000000 for q in files)
write('seal-v1.json',{'schema':'Theory383GeometryReviewSeal-v1','status':'SEALED-INDEPENDENT-REVIEW','files':files,'file_count':len(files),'new_scoped_records_reviewed':9,'pending_questions_retained':2,'services_reviewed':3,'bindings_qualified':592,'families_qualified':13,'source_actions_reviewed':12,'automatic_promotions':0,'root_adjudicated':False})
print('SEALED',len(files),'files')

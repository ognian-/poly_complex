from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib
D=Path('campaign-code/theory412/geometry')
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
@lru_cache(None)
def pin(p):
 p=Path(p);assert not p.is_absolute();b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,ptr):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def save(n,o):(D/n).write_text(json.dumps(o,indent=2)+'\n')
P=read('campaign-code/theory412/opening-continuity/geometry-portfolio-v1.json');inputs=P['complete_inputs'];O=P['literal_binding_obligations'];ords=set(P['ordinal_list']);B=read(inputs['complete_binding_handoff']['path'])['rows'];T=read(inputs['complete_receiver_routing']['path'])['rows'];C=read(inputs['complete_context_inventory']['path'])['contexts'];assert len(C)==5353
records={};rp={}
for lane in ['geometry','analytic','integral-history','root/marking']:
 p=f'campaign-code/theory412/{lane}/proposed-records-v1.json'
 for i,r in enumerate(read(p)['records']):records[r['ordinal']]=r;rp[r['ordinal']]=ref(p,f'/records/{i}')
X={
 't366-all84-modular-initial-rays':'The new dual-release Work2 branch and exact two-parameter rectangle test all81 sectors and80 secondary gaps on the actual weighted receiver. They enlarge the local chamber, but do not classify the full84-period fan, mixed signs or general multistar corrections.',
 't404-discussion-k3-original-marking-finite-matrix':'The actual all-order original-a conic lift and finite ample-marked NS monodromy now exist. The original transported Pham/Betti-to-geometric rational bridge and full134 higher comparison still require their actual matrix; local flat-class continuation does not produce it.',
 't371-nonlinear-volume-flow-native-chain-forcing-observer':'The actual cubic prescribed-force ansatz is obstructed, while the fixed finite-table adder and retained-prefix logarithm execute a different arithmetic receiver. Neither supplies the original recorder-to-chain-to-force-to-observer seams, viscosity and solution-class map.',
 't371-frontier-positive-characteristic-cubic-coefficient-recursion':'The new signed PBW fourth repair uses an integral LEFT module and the filtered peer uses Frobenius-twisted coefficients in characteristic3. These exact coefficient-specific results do not supply the original formal cubic recursion with its denominator units, lower coefficients and real/positive syntax.',
 't374-GF4-Milnor-DR-coefficient-separator-remaining-operand':'Actual negative cotangent classes now enter the characteristic3 conjugate graded divided powers, and all six AS3 modeled decks are excluded. Neither is the original GF4 Milnor-to-deRham/native map; coefficient change and derived shift cannot be replaced by scalar regrading.',
 't404-discussion-k3-eight-section-conic-realization':'The fixed Hodge40/actual catalog-cycle construction remains a completed input. The root new36-divisor principal-function lattice has22 saturated relations and extends function effectivity on its declared domain. It does not reopen the completed40-class existence or automatically extend arbitrary higher correspondence composition.',
 't361-actual-deck-crossed-carrier-seams':'Actual Dirichlet cuts give head-modular UCP maps preserving the original form domain, and the normal tagged expectation has45 range factors. The original deck-crossed state/expectation/generator-domain seam still requires its own full action and tail covariance; the changed smoothing is not original-H commutation.',
 't368-later-Nielsen-marked-connection-fullmetric-Gamma-intertwiner':'The new graph variational metric is an exact degree-one quotient on four seam periods; it is not the original degree-three Work2 tensor. The cable memory and head-covariant UCP maps retain history/domain data but do not turn a Nielsen word diagram into an isometry of the full scalar metric or Gamma clock.',
 't371-native-Work2-retained-nearest-integer-ties':'The new exact Work2 chamber retains all81 competing integer sectors and strict secondary gaps. It neither merges the two tie-side histories nor chooses a canonical continuous/odd native section at a boundary; the next simultaneous primal wall is recorded.',
 't373-native81-average-least3-no-integral-equivariant-split-residual':'The actual graph quotient and Work2 chamber calculations preserve integral cycle variance and retained choices. They do not supply an equivariant integral section for the full81 deck action; cohomology transport still uses the dual transpose and rational state/core comparison remains separately marked.',
 't369-additive-bar-augmentation-fails-normal-group-trace-binding':'The new actual UCP map is state preserving and head modular on a declared geometric domain. It is not the forbidden additive-bar augmentation as a normal group-trace map; unit, normality, original E and full generator-domain comparison must be checked on that separate source.',
 't375-native-fixed-puncture-invariant-law-obstruction-remaining-operand':'The new two-parameter Work2 rectangle and next dual-release branch enlarge an actual compact chamber. They do not classify every four-period minimizing orbit or supply covariantly varying-profile/subgroup-invariant laws with full retained readout/history.',
 't376-native-anisotropic-choice-fibres-remaining-operand':'The exact two-parameter chamber and original graph quotient metric retain anisotropic weights and choices. They do not yield the generic full84/minimax selector, every minimizer orbit, or the original nonlinear operation/state/reference map.',
 't376-native-arbitrary-four-period-grid-entropy-remaining-operand':'New Work2 KKT chambers keep all integer-sector competitors, but their finite parameter rectangle does not classify every native minimizing representative or covariantly varying puncture profile. Original metric, reference state and EML/Fold/RDIC histories remain distinct.',
 't376-native-degree-two-alternating-rank-choice-entropy-remaining-operand':'The actual graph-cycle metric is symmetric and degree one, while the original six-period alternating subgroup is degree two. The new chamber and retained-memory construction cannot identify those tensors or supply the missing beyond-mod3 subgroup/minimum-orbit classification.'}
rows=[];peeronly=[]
F=read(D/'family-results-v1.json')['families']
for i in O['mandatory_literal_binding_indices']:
 b=B[i];t=T[i];assert b['current_array_index']==i
 for j in b['all_context_indices']:
  assert 0<=j<len(C);assert(C[j]['commitment_id'],C[j]['facet_id'])==(b['commitment_id'],b['facet_id'])
 os=t['current_changed_producer_test_ordinals'];own=[o for o in os if o in ords];peer=[o for o in os if o not in ords];assert set(os)<=set(records)
 fam=sorted({f for o in own for f in records[o]['family_ids']})
 if not own:
  assert b['facet_id']in X,b['facet_id'];comparison=X[b['facet_id']]
 else:
  comparison=' '.join(F[k]['result']+' Guard: '+F[k]['falsifier'] for k in fam)
 row=dict(binding_index=b['binding_index'],current_array_index=b['current_array_index'],commitment_id=b['commitment_id'],facet_id=b['facet_id'],all_context_indices=b['all_context_indices'],context_inventory=inputs['complete_context_inventory'],global_context_positions_verified=True,full_inherited_binding=ref(inputs['complete_binding_handoff']['path'],f'/rows/{i}'),exact_route=ref(inputs['complete_receiver_routing']['path'],f'/rows/{i}'),original_question=b['original_question'],original_completion_test=b['original_completion_test'],current_receiver_passes=[rp[o]for o in own],actual_current_peer_producers=[rp[o]for o in peer],receiver_local_predicate_comparison=comparison,remaining_clause_refs=[dict(record=rp[o],field='remaining_operand')for o in os],retained_reopening_conditions=b['reopening_conditions'],current_qualifications=inputs['mandatory_current_receiver_qualifications'],completed_clause_inputs_preserved=True,full_original_predicate_closed=False,independent_execution_credit=0,peer_only_historical_owner=not own,root_adjudicated=False,automatic_promotions=0)
 rows.append(row)
 if not own:peeronly.append(row)
assert len(rows)==1028 and len(peeronly)==25
save('complete-literal-passes-v1.json',dict(schema='Theory412GeometryCompleteLiteralPasses-v1',rows=rows,opening_selector=pin('campaign-code/theory412/opening-continuity/geometry-portfolio-v1.json'),context_count=5353,automatic_promotions=0));index={r['current_array_index']:j for j,r in enumerate(rows)}
for n,ks,schema in [('literal-binding-handoff-v1.json','owned_literal_binding_indices','Owned'),('watched-producer-passes-v1.json','watched_literal_binding_indices','Watched')]:
 save(n,dict(schema='Theory412Geometry'+schema+'LiteralPasses-v1',rows=[dict(binding_index=B[i]['binding_index'],current_array_index=i,commitment_id=B[i]['commitment_id'],facet_id=B[i]['facet_id'],full_current_pass=ref(D/'complete-literal-passes-v1.json',f'/rows/{index[i]}'))for i in O[ks]],automatic_promotions=0))
save('historical-peer-only-passes-v1.json',dict(schema='Theory412GeometryHistoricalPeerOnlyPasses-v1',rows=peeronly,independent_execution_credit=0,automatic_promotions=0))
facets={r['facet_id']for r in rows};V=read(inputs['complete_literal_variants']['path'])['rows'];vrows=[]
for i,v in enumerate(V):
 if v['facet_id']not in facets:continue
 matches=[j for j,r in enumerate(rows)if r['facet_id']==v['facet_id']]
 vrows.append(dict(variant_index=i,exact_original_variant=ref(inputs['complete_literal_variants']['path'],f'/rows/{i}'),literal_question=v['literal_question'],literal_completion_test=v['literal_completion_test'],exact_remaining_literal_clauses=v['exact_remaining_literal_clauses'],actual_receiver_comparisons=[ref(D/'complete-literal-passes-v1.json',f'/rows/{j}')for j in matches],all_variants_preserved=True,completed_clause_inputs_preserved=True,full_original_predicate_closed=False,independent_execution_credit=0))
save('literal-variant-handoff-v1.json',dict(schema='Theory412GeometryLiteralVariants-v1',rows=vrows,automatic_promotions=0))
save('late-peer-producer-precedence-v1.json',dict(schema='Theory412GeometryLatePeerProducerPrecedence-v1',prior_geometry_records=pin(D/'proposed-records-v1.json'),producer=pin('campaign-code/theory412/integral-history/mixed-elliptic-glue-v1.json'),proof=pin('campaign-code/theory412/integral-history/derivations-v1.md'),completed_new_inputs='Exact mod2/mod3 congruences define the full mixed image, index36, connected-cover polarization(1,1,1,3,12). Actual saturated Eplus and primitive-six intersection is the full Eplus[2], order4.',operative_residual='The geometry v1 phrase mixed2-primary gluing remains refers now precisely to the named2-torsion graph/marking, descent and monodromy. Do not reassert intersection order or congruence image as missing.',affected_ordinals=[r['ordinal']for r in read(D/'proposed-records-v1.json')['records']if'mixed'in r['family_ids']],independent_execution_credit=0,automatic_promotions=0))
save('literal-coverage-validation-v1.json',dict(schema='Theory412GeometryLiteralCoverage-v1',mandatory=1028,historical_owned=609,current_watched=419,peer_only_historical=25,literal_variants=len(vrows),complete_context_inventory=5353,represented_context_indices=len({j for r in rows for j in r['all_context_indices']}),all_context_positions_verified=True,exact_all_current_peer_records=True,no_fabricated_own_execution=True,automatic_promotions=0))
print(dict(literals=len(rows),peeronly=len(peeronly),variants=len(vrows),contexts=len({j for r in rows for j in r['all_context_indices']})))

from pathlib import Path
import json,hashlib,gzip
BASE=Path('campaign-code/theory368/postchange')
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def dig(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
captured=json.loads((BASE/'surprise-reader-captured-scope-v1.json').read_text())
# Honor the bounded first snapshot: do not silently include newly completed requests.
scope=[]
for r in captured['source_scope']:
 raw=Path(r['raw']['path']);b=raw.read_bytes();assert hashlib.sha256(b).hexdigest()==r['raw']['sha256']
 x=json.loads(gzip.decompress(b))['actual_query'];m=x['reviewed_metadata_families']
 scope.append({**r,'complete_metadata_pool_digest':m['pool_digest'],'complete_metadata_pool_canonical_digest':dig(m['full_scored_metadata']),'query_digest':m['query_digest'],'policy_digest':m['policy_digest'],'source_index_digest':m['source_index_digest'],'visibility':m['visibility'],'literature_arm_limit':'Captured matches only; unreturned eligible literature rows unavailable in this artifact.'})
primary=[
 ('2609.22898v1','Campanato spaces via quantum semigroups',['Guixiang Hong','Yuanyuan Jing','Ping Li'],'../poly-assist/sources/arxiv/2609.22898v1/source/semigroupCampanatospaces2.tex','3cce36244d1011850c8d787db2c610707c8ad21f952aa064f4aa23f5fc9cce7b',[{'start_line':120,'end_line':433},{'start_line':194,'end_line':211}],['../poly-assist/sources/arxiv/2609.22898v1/metadata.json']),
 ('2609.34822v1','Algebraically and geometrically minimal DG-models of diagrams of spaces',['Nikita Golub'],'../poly-assist/sources/arxiv/2609.34822/source/DG-models_paper.tex','afc1743b928b96f325a6a6b61d27f1777edf626db6f2a2203f9e0b7fa6b76a4c',[{'start_line':80,'end_line':158},{'start_line':1052,'end_line':1198}],['../poly-assist/sources/arxiv/2609.34822/metadata.md']),
 ('2609.29967v1','Groupoidal polygraphic homology',['Léonard Guetta','François Métayer'],'../poly-assist/sources/arxiv/2609.29967v1/source/main.tex',None,[{'start_line':24,'end_line':34}],['../poly-assist/sources/arxiv/2609.29967v1/metadata.json'])]
sources=[]
for pid,title,authors,path,expected,anchors,metas in primary:
 p=pin(path)
 if expected:assert p['sha256']==expected
 sources.append({'paper_id':pid,'title':title,'authors':authors,'primary_pin':p,'metadata_pins':[pin(s)for s in metas],'selected_primary_ranges_actually_read':anchors,'reading_scope':'Fresh selected-hypothesis/proof passage reading; not a whole-paper reread; imported dependencies unverified.'})
sources[-1]['additional_primary_pins']=[pin('../poly-assist/sources/arxiv/2609.29967v1/source/'+p)for p in ['intro.tex','comparison.tex','polhom.tex']]
sources[-1]['selected_additional_ranges_actually_read']=[{'path':'intro.tex','start_line':75,'end_line':127},{'path':'comparison.tex','start_line':48,'end_line':70},{'path':'comparison.tex','start_line':273,'end_line':306},{'path':'polhom.tex','start_line':432,'end_line':441}]
# Actual versions supplied by the frozen metadata, not an unverified current web version.
assert json.loads(Path(primary[0][-1][0]).read_text())['version']==1
assert '[v1]' in Path(primary[1][-1][0]).read_text()
assert json.loads(Path(primary[2][-1][0]).read_text())['version']==1
adju=json.loads((BASE/'root-science-adjudication-v2.json').read_text())
parents=json.loads(Path('campaign-code/theory368/execution-scope-v1.json').read_text())['questions']
parentids={q['commitment_id']for q in parents}
newfs=json.loads((BASE/'continuity-draft-all-new-facets-v3.json').read_text())['facets'];facetids={f['facet_id']for f in newfs}
leads=[{
 'id':'t368-surprise-original-Gamma-Campanato-geometric-regularity-separator',
 'source':sources[0],'lines':['Gamma','RDIC','Fox-H','object-per-dimension','poly logarithmic metric','Ricci spectral'],
 'parent_ids':['semigroup-difference-regularity','poly-log-metric-cell-adapter','object-jacobian-metric-gamma-rdic','rdic-normalized-diffuse-gamma'],
 'existing_facet_ids':['t368-Gamma-L2-allorder-difference-domain','t368-contact-nilmanifold-exact-Gamma-fulltensor-heat-adapter'],
 'inherited_facet_ids':['t360-original-clock-two-sided-mellin','t366-smooth-dense-germ-operation-observer'],
 'new_trigger':'Actual compact marked nilmanifold heat/Gamma receiver and all-order L2 difference-domain theorem now exist. The precise clock has logarithmic high-frequency growth, rather than heat/Poisson scaling.',
 'bounded_receiver_local_result':'Actual bounded continuous base Fourier f with coefficients exp(-sqrt(log n))/n belongs to every operator-norm original-Gamma generator-power domain and every paper-defined original-Gamma Campanato space, but to no positive spatial Hölder class. A second L2-all-power operand is unbounded and fails the von Neumann algebra input.',
 'guard':['Same contact N, metric g1, absolute heat units, scalar normalized Haar state; original angular/deck 81-coefficient receiver is different.','Clock time u is distinct from Ricci geometric time.','All-semigroup Campanato/Lipschitz equivalence requires bounded weak-star analyticity/sectorial resolvent bounds, 2-positivity, contractivity; those global analytic bounds are not proved for original Gamma here.','Complete row/column equivalence additionally needs matrix-level complete positivity and controlled constants; a scalar operand proves no arbitrary noncommuting result.','Original Gamma clock is unchanged; no replacement by Poisson, changed mean-finite law, sampler, Fox-H gamma quotient, or entropy optimum.'],
 'successor_first_construction':{'action':'On the fixed actual Gamma receiver prove or falsify the bounded weak-star analytic derivative estimate sup_(u>0)||u L T_u||_(Linf->Linf)<infinity; pin explicit sector/resolvent constants if proved. In parallel publish the exhibited clock-vs-spatial regularity separator as a reviewed written contract, and test bounded noncommuting finite-mode inputs before any diffuse full-matrix adapter.','cap':'First one named nilmanifold metric g1, one clock, derivative order1, explicit finite-mode hostile sequence; no source-wide imported theorem audit.','falsifier':'Unbounded growth of the derivative operator norm on retained finite Fourier/normal inputs refutes that analytic gate; the explicit f already refutes any cast to positive spatial Hölder regularity.','unclosed_parent':'A norm-domain receiver or one regularity separator does not close original native regularity, entropy, Fox-H or object/metric adapters.'},
 'source_theorem_authority':'source-scoped assertion; source statement has reported algebraic/constant/endpoint defects retained in earlier reading',
 'mathematical_advisory_authority':'Written receiver-local derivation; independently structured finite probes elsewhere do not formalize its analytic argument.'
},{
 'id':'t368-surprise-character-power-square-derived-simple-probe',
 'source':sources[1],'lines':['original poly','object-per-dimension','retained choices','geometric compiler','Work2','fold derived coherence'],
 'parent_ids':['retained-splitting-parallel-transfer','compiler-global-retained-choice','poly-work2-polynomial-extension','group-tree-path-presentation'],
 'existing_facet_ids':['t368-power-parity-sign-local-system-variance','t368-original-sign-derived-coefficient-comparison'],
 'inherited_facet_ids':['t365-original-native-coefficient-twist-question','t365-full-native-twisted-cohomology-question','t367-faithful-receiver-ring-return-and-equivariant-normalization'],
 'new_trigger':'Actual signed coefficient changes, individual native cell power maps and original integral derived reduction are now supplied. Their complete finite composition diagram can be constructed without assuming a common sign character.',
 'bounded_receiver_local_result':'Fresh independent code checks7290 chain identities and2430 signed-composition identities on all1215 original cells: F2(target sign) after F2(target trivial)=F4(target sign), for sign axes0 and3.',
 'guard':['Chain variance from pulled-back character to target; cochain arrows reverse. Even powers change sign coefficients to trivial.','Integral coefficients, seam carries, all original degree0..3 cells and no auxiliary degree4 cell.','A single sign-cochain summand is not a unital DGCA: its cup square has trivial coefficients.','Source rational-space theorem requires pointed objectwise simply connected finite-rational-type spaces, characteristic zero, finite good EI index category and tensor-injectivity; original X and Q do not satisfy the simply-connected hypothesis.','Objectwise cohomology/constant coefficient checks cannot certify the whole diagram; no automatic Sullivan or Hodge cast.'],
 'successor_first_construction':{'action':'Materialize the actual two-times-two character-indexed power square and its mapping-cone/total-complex rows over Z and Q; probe every simple system on that finite square and retain the original signed kernel/cokernel and nonunit data. Keep this a finite derived-chain construction until actual DGCA/space hypotheses are supplied.','cap':'Exactly the m2,m2,m4 square, two literal characters and original degrees0..3; reconstruct one complete cone/Smith invariant rather than an arbitrary minimal-model campaign.','falsifier':'Any dF/commutation mismatch rejects the square; ignoring the even-power character change fails the literal source/target type. A claimed direct Sullivan cast already fails its hypothesis.','unclosed_parent':'Composition identities do not close all-power Smith laws, full splitting fibres, original DGA action, native geometric realization, fold history or any standing target.'},
 'source_theorem_authority':'source-scoped general criterion; no imported minimal-model existence/classification reconstructed',
 'mathematical_advisory_authority':'Independently checked exact finite receiver identities, advisory pending root reconstruction.'
},{
 'id':'t368-surprise-enriched-Q-character-polygraphic-resolution-separation',
 'source':sources[2],'lines':['original poly','Work2','group theory','higher homotopy','geometric compiler','object-per-dimension'],
 'parent_ids':['group-tree-path-presentation','poly-work2-polynomial-extension','compiler-general-higher-fillers','exterior-schreyer-general-transfer','openai312-elementary-expansion'],
 'existing_facet_ids':['t368-enriched-Q-universal-higher-module','t368-Q-pinch-four-extension-obstruction'],
 'inherited_facet_ids':['theory359-actual-chosen-work2-module-higher-koszul','t364-native-graph-Heisenberg-higher-receiver','t365-original-native-coefficient-twist-question'],
 'new_trigger':'An actual continuous Q->X producer, full Q universal group-ring resolution and a nonzero fourth-cell attaching obstruction now exist. This makes source polygraphic comparison susceptible to an actual coefficient/truncation hostile rather than a generic analogy.',
 'bounded_receiver_local_result':'At graph characters1 and torus character(1,1,-1), exact singleton-pivot reconstruction gives d-ranks1/572/1141/570. Full K(F570 x Z3,1) has H3=(Z/2)^570, while actual truncated Q has H3=Z^570. The retained original attaching factor -(a3-1)Bv becomes2Bv; ordinary augmentation sees0.',
 'guard':['Exact actual graph/Koszul basis and graph-first signs; no division by2.','Full group classifying receiver and truncated actual Q remain different; no fourth original Q cell manufactured.','2^81 is an index only in the base-changed free universal-cycle module in its retained Bv basis, not the full signed cellular kernel.','Source theorem covers derived polygraphic homology of ordinary categories/groupoids with stated k range and constant integral coefficients. Its local-coefficient extension needs a separate proof.','Left/right module variance, cofibrant resolutions, chosen generators and homotopy comparison triangle are retained.','No faithful Heisenberg->F570 x Z3 group map, general strict higher-category homotopy equivalence, boundary/building/arithmeticity map, or original affine V realization.'],
 'successor_first_construction':{'action':'Construct one named bar/polygraphic-to-graph/Koszul comparison for the full G=F570 x Z3 receiver with the retained sign character; compute its augmentation/sign specialization and its restriction to Q, exposing the omitted degree4 image and an actual higher comparison/prism.', 'cap':'One character, one named graph generator and complete degree0..4 formulas plus structural multiplicity570; no full general polygraphic theorem or native all-model adapter.','falsifier':'Any comparison boundary/sign failure rejects it; matching constant homology while identifying H3(Q;chi)=Z^570 with H3(K(G,1);chi)=(Z/2)^570 is immediately false.','unclosed_parent':'This cannot close full original cubical higher maps, arbitrary integral exterior transfer, elementary coherator operations, faithful nonabelian target or standing Discrete-Lie.'},
 'source_theorem_authority':'source-scoped constant-coefficient derived comparison; imported model-structure/naturality dependencies unverified',
 'mathematical_advisory_authority':'Independent exact coefficient basis support reconstruction; original universal-module producer is prior root authority, specialized consequences remain advisory.'
}]
for l in leads:
 assert set(l['parent_ids'])<=parentids
 assert set(l['existing_facet_ids'])<=facetids
 l.update({'automatic_promotions':0,'broad_parent_closed':False,'requires_root_adjudication':True,'persistent_attachment_recommendation':'Attach concrete construction/test and hostile to the listed existing current facets and parent questions; carry full unsatisfied operands into the successor. Do not create a generic unowned literature backlog item.'})
metadata_pins=[]
for cid in ['semigroup-difference-regularity','retained-splitting-parallel-transfer','poly-work2-polynomial-extension']:
 p=Path('campaign-code/theory368/scope-design/runs/metadata-arm-v1/queries/parent')/(cid+'.json.gz');a=json.loads(gzip.decompress(p.read_bytes()))
 metadata_pins.append({'parent_id':cid,'raw_pin':pin(p),'full_eligible_count':a['proposal']['eligible_pool_count'],'full_eligible_canonical_digest':dig(a['proposal']['full_eligible_metadata']),'full_Source_called':a['full_Source_called'],'constructor_choice_still_separate':a['constructor_choice_still_separate']})
packet={
 'schema':'Theory368FreshOrthogonalSurpriseReaderAdvisory-v1','authoritative':False,'adjudicated_by':None,'automatic_promotions':0,
 'bounded_pass_completed':True,'lead_count':3,
 'reviewed_scope':{'receipt_bound_source_queries':len(scope),'captured_unique_literature_rows':len(captured['captured_literature_rows']),'raw_metadata_row_occurrences':sum(s['metadata_eligible_count']for s in scope),'source_queries':scope,'captured_inventory':pin(BASE/'surprise-reader-captured-scope-v1.json'),'scope_guard':'The57 query snapshot excludes all latercompleted branches. Each raw metadata eligible pool was decoded and inspected for source/receiver crossings; the714 captured literature rows are the union of returned matches, not the complete library eligible pool. No unreturned literature theorem or source was inferred.','selection':'At most3 new directions after comparison against all44 current root scientific components; named primary hypotheses read and receiver changes identified.'},
 'root_science_comparison':{'pin':pin(BASE/'root-science-adjudication-v2.json'),'component_count':adju['component_count'],'no_duplicate_root_discovery':'The new results are the clock-vs-spatial regularity separator, actual signed composition square, and changed-character Q/full-group difference. Existing L2 domain, individual signed maps and universal Q proof are explicit inputs rather than rediscoveries.'},
 'preconstructor_metadata':metadata_pins,
 'chronology':'Original parent metadata questions predate constructors; actual full Source branches and this surprise-specific lead interpretation postdate the new receiver constructions. No retroactive first-origin claim.',
 'leads':leads,'written_probe':pin(BASE/'surprise-reader-receiver-local-probes-v1.md'),
 'exact_probe':pin(BASE/'surprise-reader-exact-probe-receipt-v2.json'),
 'probe_code':pin(BASE/'surprise-reader-exact-probe-v2.py'),
 'preserved_failed_probe':pin(BASE/'surprise-reader-probe-construction-correction-v1.json'),
 'search_observation':{'claim':'Usable mathematical candidates were returned, but lexically close hits must be separated by exact mathematical receiver.','example':'The positive-heat Fox-H original question also returned Fox-Milnor knot-factorization mechanisms from2609.34522. That is a lexical collision, not evidence for the original probability clock.','limits':'No backend completeness failure or full-library absence follows from capped returned literature arms; no mathematical-family independence inferred from the number714.'},
 'standing_clients_no_change':[{'client':c,'status':'No target-producing arrow or guarded deep trigger constructed by this reader; existing hard-gate ledger unchanged.'}for c in ['Hodge','Discrete-Lie','Categorical-Kahler','Condensed-perfectoid']],
 'trajectory_grouping':'The signed-square and sign-Koszul probes share coefficient-aware mathematics and must not be counted as independent training confirmations of the original root power/Q inputs. Campanato scalar examples are one family. This reader trains no model and promotes no atlas entry.',
 'runtime_safety':'No Source import/owner, no live-runtime or global/default/Git mutation; mirrors read-only; only surprise-reader-* artifacts in existing postchange directory.'
}
(BASE/'surprise-reader-final-advisory-v1.json').write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','leads':3,'queries':len(scope),'metadata_occurrences':packet['reviewed_scope']['raw_metadata_row_occurrences'],'captured_literature_rows':len(captured['captured_literature_rows']),'packet':pin(BASE/'surprise-reader-final-advisory-v1.json')}))

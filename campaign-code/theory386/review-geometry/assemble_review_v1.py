from pathlib import Path
import json,gzip,hashlib,datetime
P=Path(__file__).resolve().parent;G=P.parent/'geometry';ROOT=P.parents[2]
def get(p):
 p=Path(p);return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):(P/n).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
C=get(G/'candidate-records-v1.json')['rows'];A=get(G/'compact-assignment-v1.json');B=get(G/'all592-binding-passes-v1.json.gz')['rows'];F=get(G/'all200-facet-passes-v1.json.gz')['rows'];families=get(G/'receiver-family-probes-v1.json')['rows'];actions=get(G/'all12-literal-source-action-passes-v1.json')['rows'];tests=get(G/'all16-successor-test-outcomes-v1.json')['rows']
quals=[
 'Every actual coefficient and exterior column independently rebuilt; integer MW=I and (AW)M=A prove saturation. Hodge-torus/principal marking inherited. Third block, not all powers.',
 '6480 independently reconstructed signed edge equations and1296 ordinary third equations. Only edge geometry; not signed full higher-cell or complete trilinear bar comparison.',
 'Historical Theory374 source-adapted reference parity independently checked; forced zero is exact. Odd-odd replacement is only a candidate and has no certified nonzero projected gradient.',
 'Written Kodaira/Serre and rational H1 trace argument applies to smooth ample cyclic covers of this surface. No claim about all nonample covers or all nonproduct surfaces.',
 'All33880 RREF substitutions independently checked. Exclusion is exactly the finite {-1,0,1} rational family; no independent Hodge target follows.',
 'Historical unequal-width moment rectangle permits the global first-phase section; integral columns zero and(0,1,0,1) prove primitive torus kernel. Source injection fails; no disk cancellation.',
 'Actual rigidified separating family and product theta square2; true half-integer wall. Nonseparating conductor/theta carrier and unmarked6/marked15 maps remain separate.',
 'Both strict transforms independently reconstructed; fibrewise Cartier sequence proves flatness. Cusp H1=0 means Betti/topological; coherent h1(O)=1.',
 'Actual branch-star invariant lattice independently reconstructed. Target discriminant81 remains source-classification input; degree6 push-pull plus order81 determines exponent3. No entrywise K3 matrix.',
 'Exact mixed coefficient identity and Ext2 count independently reconstructed. Nonsplit family is a written general-section existence construction, without a chosen section matrix, full Mukai target, cap-trace or controlled Ext calculation.',
 'Independent group-ring and full saved integral-matrix tests give rank4, least denominator6. Proper algebraic graphs give abelian surface; no gauge equality or marked Gale target.',
 'Full bounded free complex and ring-linear homotopy obstruction are valid; thus derived classes are distinct. Public direct CLI passes fresh changed/identity/hostile tests; external timeout required.',
 'All7462 planes and112 lines independently enumerated, full Gram and nine dual cosets rebuilt. Even anisotropic full-rank lattice equals geometric NS on this characteristic3 K3 only.',
 'Coefficient recursion independently solved to order12; critical constant rejects linear RHS. Actual Kummer roots/cocycles independently reconstructed for q4,q16 and changed q64. Target is etale mu3, not deRham or crystalline.'
]
extra_guards={0:['Current accepted finite blocks include the new(4,2); old residual text referring to only two blocks is historical.'],7:['H1=0 is Betti/topological; the cuspidal cubic retains coherent h1(O)=1.'],8:['Artebani–Sarti classification and historical fixed-locus application are source-scoped necessary inputs, not newly proved in this review.'],9:['Todd normalization leaves the mixed N-degree2 tensorH2(B) component unchanged but affects higher Mukai data.'],11:['Five-second contract field is a budget, not an internal timeout alarm; external harness10 must enforce time.']}
records=[]
for i,(c,q)in enumerate(zip(C,quals)):
 auth='independently-reconstructed-scoped-written-proof-with-exact-computational-ingredients'
 if i in [3,5,6]:auth='independently-reconstructed-scoped-written-geometric-argument'
 if i==8:auth='independently-reconstructed-integral-calculation-with-source-scoped-target-discriminant'
 if i==9:auth='independently-reconstructed-component-calculation-and-written-parameter-family-existence'
 records.append(dict(id=c['id'],verdict='QUALIFY',decision='accept-scoped-with-mandatory-qualifications',admissible=True,authority=auth,qualification=q,reviewed_statement=c['statement'],retained_residual=c['remaining_operand'],remaining_operand=c['remaining_operand'],reviewed_current_guards=c['guards']+extra_guards.get(i,[]),parents=c['parents'],watched_facets=c['watched_facets'],accepted_existing_bindings=c['receiver_targets'],proof_sections=c['proof_sections'],full_parent_closed=False,native_ports=0,automatic_promotions=0))
checks=[pin(P/n)for n in ['input-audit-v1.json','independent-lattices-v1.json','independent-cells-v1.json','independent-small-math-v1.json','service-review-v1.json']]
# Family memberships overlap; retain the full union and disclose overlap explicitly.
fr=[]
for i,r in enumerate(families):
 fs=[f for f in F if any(x['json_pointer']==f'/rows/{i}'for x in f['new_family_refs'])];bs=sorted(set(b for f in fs for b in f['bindings']))
 fr.append(dict(family=r['family'],decision='accept-scoped-shared-family-and-bounded-receiver-guard-passes',binding_count=len(bs),binding_ordinals=bs,facet_ids=[f['facet_id']for f in fs],qualification=quals[i]+' Every original receiver still needs its own coefficient, degree, support, marking and native comparison. Family reuse is not an independent experiment.',remaining_operand=r['precise_residual'],full_parent_closed=False,facet_closed=False,automatic_promotions=0))
assert sorted(set(b for r in fr for b in r['binding_ordinals']))==list(range(592))
facet_reviews=[];overrides=[]
for f in F:
 ids=[int(x['json_pointer'].split('/')[-1])for x in f['new_family_refs']]
 qual='Accept only the displayed shared-family application and bounded receiver mismatch; retain every original/context guard and precise historical residual. No original receiver map follows.'
 fid=f['facet_id'];current=f['remaining_operand']
 if ('Gamma' in fid and 'CM11' not in fid and 'integral-Gamma2'not in fid)or any(x in fid for x in ['jet','metric','EML']):
  qual+=' The nearby CM/brane/finite-field family is not a direct Gamma-DAG, full historical371 jet or metric construction. Bind any current peer producer only after its independent review; preserve original chart, derivative, coefficient, full-tail and native signatures.'
 if 0 in ids and 'beyond these two' in current:
  current='The new(4,2) joins the two predecessor integral CM11 blocks. A marked target map, all other multidegrees and a general integral straightening argument remain open.'
  overrides.append(dict(facet_id=fid,binding_ordinals=f['bindings'],historical_residual=f['remaining_operand'],current_reviewed_residual=current,reason='Append-only update for newly accepted third block; historical text preserved.'))
 if 7 in ids:qual+=' Any claim of lost cusp H1 concerns Betti H1; coherent h1(O) remains1.'
 facet_reviews.append(dict(ordinal=f['ordinal'],facet_id=fid,bindings=f['bindings'],literal_original_operand=f['literal_original_operand'],literal_original_guards=f['literal_original_guards'],family_indices=ids,qualification=qual,retained_historical_residual=f['remaining_operand'],current_reviewed_residual=current,new_precise_residuals=f['new_precise_residuals'],comparison_proves_original_receiver_map=False,full_parent_closed=False))
write('coverage-family-review-v1.json',dict(schema='Theory386GeometryCoverageFamilyReview-v1',counts=dict(bindings=592,facets=200,parents=16,literal_actions=12,contexts=1415,assigned_tests=16),frozen_payload=pin(G/'seal-v1.json'),full_assignment=pin(G/'compact-assignment-v1.json'),full_binding_passes=pin(G/'all592-binding-passes-v1.json.gz'),families=fr,facet_reviews=facet_reviews,family_memberships_overlap=True,full_coverage_not_independent_training_samples=True,nearby_mismatch_passes_are_not_direct_facet_constructions=True,root_signed_curve_supplement_not_independently_reviewed_here=True,root_adjudication_required=True,automatic_promotions=0))
write('root-coverage-overrides-v1.json',dict(schema='Theory386GeometryCurrentResidualQualifications-v1',rows=overrides,common_qualifications=['Cusp Betti H1 vanishes but h1(O)=1.','CM11 now has three accepted finite blocks; general all-power proof remains open.','Nearby-family mismatch passes do not construct Gamma normalization or historical371 jet/metric maps.','Root signed-curve retraction and peer jet/analytic producers require their own independent reviews.'],primary_history_unchanged=True,automatic_promotions=0))
# Independent literal source action adjudication, preserving full literal actions as data.
sq={
0:'Actual cubic class and ordered target degree remain missing; source generic-SO and fixed-tensor normalizations not supplied by the finite plane census.',
1:'A producer search is not an independently defined Hodge target; no source-cycle span membership is accepted without its actual receiver.',
2:'The source double-octic hypotheses and ordered exceptional multiplicities are not verified by the separate Rees/K3 examples; full marked global diagram pending.',
9:'Retain the opposite-left Cartier coefficient ring, full two-term resolution and actual comparison maps. Changed commutative-ring ghosts illustrate missing data without realizing that source construction.',
10:'Retain Picard19/non-CM input, all ordered factors, full Mukai component, source Ext bound, cap-trace and marked specialization. Abstract K3 index and algebraic degree4 family each lack this full package.',
11:'Actual ambient homology injection fails. Source sphere/energy/odd-degree conditions and the different moment-source transported bounding cochain remain distinct; no response functor obtained.',
31:'Compact rank16/14 tensors do not realize the original affine84/95 coefficient-indexed mixed cone. Preserve original weight shifts, residues, orientations and full boundary support.',
35:'Flat modified cubic has nonintegral exceptional directions and Betti H1 loss; it fails the original logCY/open-boundary antecedent. Oriented support inclusion does not reverse.',
36:'Actual separating rigidified family is valid; its global product theta square2 says nothing about nonseparating conductor descent or universal six/fifteen classes.',
37:'New q3,r2 Hermitian receiver has independently verified integral saturation. The general source p-primary bound and other parameters stay separate; no Frobenius/native marking obtained.',
41:'Proper primitive6 projector is rational with denominator6. Actual metric harmonic, basepoint, cellular and measure-centered gauges are distinct; higher Gale map missing.',
42:'CM11,CM15,CM19 preserve distinct fields, types and targets. Retained CM15 reference is forced zero; corrected odd input remains candidate. New ample CM19 covers still have zero odd cups.'}
sources=[]
for a in actions:
 sources.append(dict(inventory_ordinal=a['inventory_ordinal'],commitment_id=a['commitment_id'],literal_action=a['literal_action'],original_action_ref=a['full_action_ref'],source_read_indices=a['source_read_indices'],reviewed_result=a['actual_own_parent_application'],qualification=sq[a['inventory_ordinal']],remaining_operand=a['actual_own_parent_receiver'],literal_action_completed=False,full_parent_closed=False,source_theorem_automatically_imported=False,automatic_promotions=0))
# New independent source read ranges necessary for the exact parity argument.
mp=Path('../openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/04-theta.tex')
lines=mp.read_bytes().decode().splitlines();extra=[]
for start,end in [(694,769),(773,908)]:
 text='\n'.join(lines[start-1:end]);extra.append(dict(source=pin(mp),start_line=start,end_line=end,excerpt=text,sha256=hashlib.sha256(text.encode()).hexdigest(),reviewed_result='First-gradient parity and explicit mixed T2 product/alternation; no nonvanishing for the four-coset replacement.'))
write('source-review-v1.json',dict(schema='Theory386GeometryLiteralSourceReview-v1',actions=sources,primary_external_reads=pin(P/'input-audit-v1.json'),independent_extra_reads=extra,Kummer_primary_reference=dict(url='https://stacks.math.columbia.edu/tag/03PK',lemma='59.28.1',reviewed_implication='For3 invertible and Pic(Spec Fq)=0, Kummer identifies Fq*/cubes with H1_et(mu3).'),read_only_corpus=True,new_source_theorem_imported=False,automatic_promotions=0))
tr=[]
for t in tests:
 fi=int(t['new_family_ref']['json_pointer'].split('/')[-1])
 tr.append(dict(test_id=t['test_id'],ordinal=t['ordinal'],full_test_ref=t['full_test_ref'],reviewed_candidate=C[fi]['id'],reviewed_outcome=t['outcome'],qualification=quals[fi],remaining_operand=t['remaining_operand'],full_parent_closed=False,automatic_promotions=0))
write('all16-test-review-v1.json',dict(rows=tr,count=16,automatic_promotions=0))
write('paper-execution-effort-v1.json',dict(estimated_substantive_effort=12,protected_paper_to_execution=4,unit='Conservative estimated relative active research/implementation units, not wall-clock/CPU.',implementation=[dict(task='Independent source-compatible actual Hermitian finite geometry and dual-coset implementation',units=1.5),dict(task='Coefficient-by-coefficient nilpotent recursion and actual Kummer roots with changed q64 control',units=1),dict(task='Source-motivated marked derived-ghost CLI full-output/hostile transport reconstruction',units=1.5)],excluded=['source reading','coverage administration','CM11/K3 certificate verification','unchanged inherited proof replay','signed-edge checking unrelated to a literal source action','review writing'],protected_fraction=1/3,native_composable_constructors=0,separately_callable_public_services=1,written_results=True,concurrency='All four team slots occupied; this bounded skeptical review was run in the assigned fresh subagent.',automatic_promotions=0))
write('proposed-checked-services-reviewed-v1.json',dict(services=[dict(service_id='t386-geometry-marked-derived-ghost-v1',decision='admissible-direct-CLI-pending-root-dispatcher-admission',primary_contract=pin(G/'public-services-v1.json'),independent_transport_review=pin(P/'service-review-v1.json'),qualification='Actual bounded marked complex only; use external timeout10, retain max_bytes4096 and all exact keys. No native port or formal-Lie realization.',automatic_promotions=0)],native_ports=0,automatic_promotions=0))
write('review-v1.json',dict(schema='Theory386GeometryIndependentReview-v1',baseline=pin(ROOT/'theory386-baseline.json'),input_seals=[pin(G/'seal-v1.json')],overall='ACCEPT-SCOPED-WITH-MANDATORY-QUALIFICATIONS',records=records,independent_checks=checks,proof=pin(P/'review.md'),coverage_review=pin(P/'coverage-family-review-v1.json'),source_review=pin(P/'source-review-v1.json'),all16_tests=pin(P/'all16-test-review-v1.json'),mandatory_corrections=['Specify Betti H1=0 and coherent h1(O)=1 for the cuspidal degeneration.','Use external timeout10; max_seconds5 is not enforced internally.','Recognize the new CM11(4,2) third finite block in current residuals while preserving old two-block history.','Treat nearby-family Gamma/jet/metric applications as guarded mismatch passes, not direct constructions; independently review any actual peer/root producer.'],root_cross_line_qualification='No adjudication of root signed-cycle supplement or peer analytic/jet code is implied. Preserve historical371 receiver guards and all actual original target maps.',root_adjudicated=False,automatic_promotions=0))
write('seal-v1.json',dict(schema='Theory386GeometryIndependentReviewSeal-v1',status='COMPLETE-ADVISORY-REVIEW',campaign='theory386',lane='review-geometry',sealed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),primary_seal=pin(G/'seal-v1.json'),files=[pin(p)for p in sorted(P.iterdir())if p.is_file()and p.name!='seal-v1.json'],record_count=14,checked_service_count=1,coverage=dict(bindings=592,facets=200,parents=16,literal_actions=12,contexts=1415,tests=16,shared_families=14),independent_exact_reconstruction=True,root_authority_mutated=False,primary_files_modified=False,automatic_promotions=0,native_ports=0,whole_parent_closures=0,estimated_substantive_effort=12,protected_paper_to_execution=4))
print('SEALED',len(records),'candidates,',len(tr),'tests,',len(sources),'literal source actions')

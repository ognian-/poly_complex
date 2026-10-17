"""Assemble candidate mathematical records and exact continuity joins; no promotion."""
from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
def save(n,x):
 p=D/n;raw=(json.dumps(x,indent=2)+'\n').encode();p.write_bytes(gzip.compress(raw,mtime=0)if p.suffix=='.gz'else raw)
V=read('campaign-code/theory430/opening-engineering/projection-v1/root-view-v1.json')
common=['The named receiver, coefficient ring, branch, orientation and actual comparison maps govern the result.','Independent review and root admission remain required. No general Hodge claim, external novelty certification, formal proof or native composition follows.','A completed local operand does not close its broader parent.']
specs=[
('original-CM3-geometric-marked-H1',[83,88,89],
 'Original rank4 lattice with the specified CM3 complex structure; E3 and the elliptic factor of Jac(C15)',
 'A determinant-minus1 integral basis identifies the chosen original carrier with E3 squared. The Gamma-normalized geometric arc marking gives explicit integral rank2 original-to-C15 Jacobian H1 maps, their cohomology transposes and exact transfer scale5. A changed Eisenstein-linear combination is separately callable.',
 ['cm-carrier-probe-output-v1.json','cm3-curve-maps-output-v1.json','cm3-service-validation-v1.json'],['cm_carrier_probe_v1.py','cm3_curve_maps_v1.py','cm3_h1_service_v1.py'],'cm-geometric-maps-derivation-v1.md',
 ['Chosen new Hodge structure and affine translation are explicit; polarization type(1,6) and reversed real orientation retained.','The primitive CM15 projector kills these maps. H3 is not identified with H1 and fullQ8 equivariance is not asserted.'],
 'Literal original-to-C49 full98 marking, desired primitive CM15 producer and broader geometric/cochain comparisons remain.',
 'Compose the new C49 elliptic quotient with this marked original source and compute its literal98-coordinate transfer; preserve the zero primitive-CM15 component.'),
('CM15-integral-character-and-doubled-carrier',[83,88,89],
 'Gal(Q(zeta15)/Q) infinity-type lattice and doubled original compact rank8 lattice with new mixed complex structure',
 'Adding the minus15 quadratic type raises the donor character rank4 to5 but leaves an exact index2 obstruction to the primitive CM15 type. Twice the target type has an explicit four-donor/Tate identity. A single Hamilton carrier cannot supply minus15; the doubled literal lattice supplies a polarized E(discriminantminus60)^4 carrier and an explicit elliptic model.',
 ['cm-carrier-probe-output-v1.json','cm3-curve-maps-output-v1.json'],['cm_carrier_probe_v1.py','cm3_curve_maps_v1.py'],'cm-geometric-maps-derivation-v1.md',
 ['An infinity-type identity is not a geometric tensor or an algebraic cycle.','The elliptic order has discriminantminus60; maximal orderminus15 is distinct.','The new mixed complex structure does not preserve the deleted subtori of the old open product UxU.'],
 'Actual tensor construction, index2 lifting, primitive CM15 marking and a topology-compatible open receiver remain.',
 'Construct the four-factor tensor on the actual doubled compact carrier and test the index2 lift without replacing its chosen CMtype or open topology.'),
('C49-CM3-common-correspondence',[83,88,89],
 'Actual smooth projective C49, its D7 quotient, E3 and C15',
 'The explicit rational functions X=p,Y=(v4+6v2-3)/((v2+1)w-8v) define C49-to-E3 degree24 and D7-to-E3 degree4 maps. Their common elliptic factor gives a nonzero C49xC15 divisor correspondence and a new original-CM3-to-Jac(C49) route.',
 ['c49-cm3-map-probe-output-v1.json'],['c49_cm3_map_probe_v1.py'],'cm-geometric-maps-derivation-v1.md',
 ['The factor is phi-minus, while the retained S8-derived D7 part is phi-plus; the old S8 obstruction remains.','Affine graph equations require projective closure; integral image primitivity is not asserted.','No full98 homology matrix or primitiveCM15 component is supplied.'],
 'Full marked transfer and its polarization, other C49 factors and actual target-class composition remain.',
 'Build the full98 homology map and compare the phi-minus CM3 factor with the retained phi-plus S8 envelope; construct further D4/D5 maps separately.'),
('C49-normalized-Frobenius-lead',[83,88,89],
 'Tame normalized D4/D5 cubic covers over finite fields at p7 and13',
 'Exact normalized point counts through extension degree5 give reducible elliptic-factor Weil polynomials at both primes. The proposed absolute-simplicity route fails its entry hypothesis and a possible finer characteristic-zero split becomes a new guarded lead.',
 ['c49-frobenius-probe-output-v1.json'],['c49_frobenius_probe_v1.py'],'c49-frobenius-derivation-v1.md',
 ['Finite-field computational candidate pending independent normalization review.','Two primes do not prove a characteristic-zero isogeny split or identify twists or markings.','The separate D7 phi-minus map does not explain the D4 phi-plus factor.'],
 'Characteristic-zero quotient maps/correspondences and complete polarization/marking comparison remain.',
 'Find an explicit D4 or D5 elliptic quotient or correspondence, verify its differential and degree, then compare the marked S8 envelope.'),
('original-DGR-polarized-comparison',[83,88,89],
 'The chosen original CM3 polarized surface and smooth a0 DGR compactifications over C',
 'The original Hermitian matrix has determinant6 and global minimum3. Eisenstein reduction proves uniqueness at these invariants, identifying it abstractly as a polarized surface with the established DGR E(j0)^2 compactification. Its degree12 embedding has six sections; at least three quadratic sections are not products of linear sections.',
 ['dgr-hermitian-probe-output-v1.json','source-cache-additions-v1.json'],['dgr_hermitian_probe_v1.py'],'dgr-polarized-comparison-derivation-v1.md',
 ['Abstract polarized isomorphism up to line-bundle translation; no literal DGR coordinate or integral marking map is supplied.','The DGR divisor complement is not the original81-puncture complement.','Established source equations and general theorem are not repository novelty.'],
 'Explicit DGR-to-original coordinate/period/marking comparison, source-ideal transcription and quadratic-section compiler remain.',
 'Transcribe and verify one smooth AppendixC ideal, construct its two elliptic projections and literal H1 marking, and retain all three extra quadratic sections; assess the a-nonzero deformation separately.'),
('full-plane-pairing-inverse-and-Haar',[77,79,88],
 'The rational module generated by the actual512 ordered octic family planes on |s|,|t|<1',
 'The exact projector G/64 gives the full pairing-to-equation inverse w=q/64, with verified containment, reduced degree1 supports and denominator bound64 times the input denominator. Triple finite Haar details diagonalize the actual343-dimensional primitive cup form. All36 old cycle inputs are checked modulo the cup kernel.',
 ['plane-inverse-validation-v1.json'],['plane_pairing_inverse_v1.py','validate_plane_inverse_v1.py'],'plane-pairing-inverse-derivation-v1.md',
 ['The plane ranks344/343 and projector identity are inherited429 inputs, not new rank discoveries.','Input must belong to the declared plane-generated class module; arbitraryH4 class identification is not inferred.','Signed rational coefficients, chosen root branches and non-unimodular Haar lattice retained.','No integral saturation, original24/Pham map, full Chow equivalence or infiniteRDIC operator comparison follows.'],
 'Integral marking/optimal denominator, root monodromy saturation and the four constant CM classes outside this plane span remain.',
 'Compute the integral sublattice and original24/Pham comparison; separately identify the new degree128 surface producers with the four nonplane CM classes.'),
('full-plane-typed-trajectory',[87],
 'Two separately callable checkers: full512 plane-pairing inverse followed by declared fiber/root action',
 'A strict typed two-child pipeline expands the earlier six-sector constructor to the full primitive plane-generated module, preserves exact cup values and retains a useful first-stage nonprimitive construction when the second stage refuses. Four positives and14 hostile cases pass with an equal two-checker symbolic baseline.',
 ['../trajectory/evaluation-v1.json'],['../trajectory/plane_pipeline_v1.py','../trajectory/evaluate_v1.py'],'plane-pairing-inverse-derivation-v1.md',
 ['One mathematical family and zero training samples; no learned gain, RL readiness or positive whole-lineage generalization.','The frozen429 temporal example is a real regression input; CM3 whole-lineage refusal is a boundary test.','Separately callable composition is not native Source execution.'],
 'Public registration and runtime validation, positive cross-lineage typed composition and learned-ranking evidence remain.',
 'Consume final public execution and extend the typed construction only across a newly reviewed literal receiver comparison.')]
records=[]
for key,ords,receiver,statement,evidence,code,proof,guards,residual,nexttest in specs:
 records.append(dict(id='t430-root-'+key,mathematical_family=key,consumed_test_ordinals=ords,actual_receiver=receiver,statement=statement,construction=statement,record_kind='guarded-computational-lead'if 'Frobenius'in key else'scoped-result',authority_class='candidate-receiver-local-written-and-exact-computational',evidence=[pin((D/p).resolve())for p in evidence],code=[pin((D/p).resolve())for p in code],proof=pin(D/proof),guards=guards+common,remaining_operand=residual,next_exact_test=nexttest,full_parent_closed=False,broader_parent_closed=False,full_original_predicate_closed=False,semantic_executable=False,native_ports=0,native_composable=False,automatic_promotions=0,root_adjudicated=False))
save('proposed-records-v1.json',dict(schema='Theory430RootDistinctCandidates-v1',records=records,automatic_promotions=0))
rp=D/'proposed-records-v1.json';tests=[]
for t in V['tests']:
 o=t['ordinal'];inds=[i for i,r in enumerate(records)if o in r['consumed_test_ordinals']]
 tests.append(dict(t,substantive_current_pass=[ref(rp,'/records/'+str(i))for i in inds],changed_result=' '.join(records[i]['statement']for i in inds),remaining_operand=' '.join(records[i]['remaining_operand']for i in inds),next_exact_test=' '.join(records[i]['next_exact_test']for i in inds),original_question_completion_retained=True,original_compound_predicate_executed=False,full_parent_closed=False,automatic_promotions=0))
save('per-test-results-v1.json',dict(schema='Theory430RootCompleteTests-v1',tests=tests,automatic_promotions=0))
oldfamilies=read('campaign-code/theory429/root/interface-family-probes-v1.json')['families']
comparisons=[
 'Full512 rational plane-pairing inverse and actual finiteHaar cup diagonal now provide explicit ideal/denominator data, but do not supply original24/Pham or saturation. OriginalCM3 maps provide a genuine different integralH1 marking with Gamma phase; the peer transports full84 and the cochain cup homotopy. These new receivers do not equate H1,H3 and fourfoldH4.',
 'Original lattice now maps algebraically to C15 elliptic factor and to a distinct phi-minus factor of C49; C49xC15 graph exists. PrimitiveCM15 remains zero and rank5/index2 tensor obstruction persists. Abstract DGR polarized identity offers equations but no literal mark. Fullplane inverse does not reconstruct the four CM classes outside that span; peerdegree128 ideals need target comparison.',
 'Milne complex-torus and infinity-type mechanisms execute on literal original matrices and exact character lattice. Voight local embedding guard has independentmod8 proof; DGR source has actual Hermitian comparison. HoweZhu simplicity entry fails after exact normalized finite-field factorizations; no char0split is promoted. Every inherited source hypothesis remains at its address.',
 'Fullplane inverse/action composition executes4positive14hostile cases with equal2-checker symbolic baseline, frozen429temporal and CM3wrong-lineage refusal. All original grammar/native/learned-predicates remain distinct; public current backend integration still required.'
]
frows=[dict(id=f['id'],changed_producer_comparison=comparisons[i],historical_interface=ref('campaign-code/theory429/root/interface-family-probes-v1.json','/families/'+str(i)),original_full_predicate_executed=False,registered_missing_producer='All literal original completions and absent comparisons retained',automatic_promotions=0)for i,f in enumerate(oldfamilies)]
save('interface-family-probes-v1.json',dict(schema='Theory430RootInterfaceInvestigations-v1',families=frows,automatic_promotions=0))
overlay=read('campaign-code/theory425/review-continuity-semantic/all2272-literal-applicability-overlay-v3.json')['rows'];byid={(r['commitment_id'],r['facet_id']):r for r in overlay};fi={r['id']:i for i,r in enumerate(frows)}
literal=[]
for r in V['literal_obligations']:
 old=byid[(r['commitment_id'],r['facet_id'])];literal.append(dict(**r,binding_index=old['historical_binding_index'],changed_producer_applicability=ref(D/'interface-family-probes-v1.json','/families/'+str(fi[old['interface_family']])),registered_missing_producer_obligation=r['facet_id'],all_original_questions_and_completions_retained=True,original_full_predicate_executed=False,full_parent_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('literal-results-v1.json',dict(schema='Theory430RootLiteralApplicability-v1',rows=literal,automatic_promotions=0))
for kind,key,idfield in [('source','current_source_consumers','source_id'),('discovery','current_discovery_consumers','discovery_id'),('discussion','current_discussion_consumers','persistent_question_id')]:
 rows=[]
 for r in V[key]:
  o=r['consumer_test_ordinal'];completed=kind=='discovery'and r.get('question_closed',False)
  rows.append(dict(identity=r[idfield],consumer_test_ordinal=o,exact_inherited_consumer=r,actual_current_consumer_pass=ref(D/'per-test-results-v1.json','/tests/'+str(V['ordinals'].index(o))),question_closed=completed,scoped_completion_preserved=r.get('scoped_completion')if completed else None,completed_operand_replayed=False,original_source_action_executed=False,independent_execution_credit=0,automatic_promotions=0))
 save(kind+'-consumer-results-v1.json',dict(schema='Theory430RootConsumerPass-v1',rows=rows,automatic_promotions=0))
questions=[dict(id=r['id']+'-next',question=r['next_exact_test'],tests=r['consumed_test_ordinals'],producer=ref(rp,'/records/'+str(i)),question_closed=False,automatic_promotions=0)for i,r in enumerate(records)]
questions += [dict(id='t430-DGR-extra-quadratic-section-compiler',question='Implement all24 sections of2L on the actual DGR/originalCM3 polarized surface, preserving the at least3 sections absent from Sym²H0(L); test whether these extra sections repair a geometric compiler generation failure.',tests=[38,60,68,83,87,88,89],producer=ref(rp,'/records/4'),question_closed=False,automatic_promotions=0),dict(id='t430-original-C49-C15-common-elliptic-marking',question='Compute the literal originalrank4-to-C49rank98 H1 map via the actualdegree24 CM3 quotient and compare its graph correspondence with C15degree5, retaining phi-minus versus S8phi-plus and the zero primitiveCM15 projection.',tests=[17,38,60,68,83,88,89],producer=ref(rp,'/records/2'),question_closed=False,automatic_promotions=0),dict(id='t430-CM15-index2-character-lift',question='Can the squared primitive CM15 infinity type realized by the new four-donor/Tate identity be lifted to an actual primitive type through a new geometric cover or tensor construction? Retain exactindex2 obstruction and doubledcompact/open-product distinction.',tests=[17,38,60,68,83,88,89],producer=ref(rp,'/records/1'),question_closed=False,automatic_promotions=0)]
save('new-discovery-questions-v1.json',dict(schema='Theory430RootDiscoveryQuestions-v1',questions=questions,automatic_promotions=0))
save('coverage-v1.json',dict(schema='Theory430RootCoverage-v1',ordinals=V['ordinals'],tests=len(tests),literal_bindings=len(literal),interface_families=len(frows),distinct_records=len(records),discovery_consumers=len(V['current_discovery_consumers']),source_consumers=len(V['current_source_consumers']),discussion_consumers=len(V['current_discussion_consumers']),completed_operands_preserved=V['completed_scoped_operands'],automatic_promotions=0))
print(json.dumps(dict(status='CANDIDATE-PACKET',records=len(records),tests=len(tests),literal=len(literal),questions=len(questions))))

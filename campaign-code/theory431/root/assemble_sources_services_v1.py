"""Current source applications and candidate checked services; root admission later."""
from build_packet_v1 import D,ROOT,pin,save,read
sources=[]
def source(id,url,anchors,claim,application,evidence,guards,status='receiver-local-source-application'):
 sources.append(dict(id=id,url=url,anchors=anchors,source_content=claim,receiver_application=application,
  source_to_execution=[pin((D/x).resolve())for x in evidence],guards=guards,status=status,
  authority='Candidate source-window and receiver-local written/exact application, pendingindependentreview',automatic_promotions=0))
source('semmel-vanstraten-1211.6200v2-DGR','https://arxiv.org/abs/1211.6200',['printed2981curve,2983image,2984sections,2985Prym,2986quartic'],
 'Actual genus4 cyclic curve, primitive two-form space, abelian(1,6)embedding and a quartic associated with extra lines.',
 'Universal explicit degree3 elliptic maps, exceptionalconstantBchart, exact primitive differentials; repaired fullgradedring criterion on namedfibers.',
 ['../..//theory430/root/dgr-source/semmel-van-straten-1211.6200v2.pdf','dgr-flex-and-section-ring-v1.md','dgr-flex-universal-output-v1.json','dgr-multiplication-output-v1.json','dgr-flex-service-validation-v1.json'],
 ['Classical flex/3torsion construction and sourcegeometry are not external novelty claims.','Source-image hypotheses and four-profile executable boundary are explicit; originalsurfacecoordinates remain.'])
source('milne-elliptic-curves-2-2021','https://www.jmilne.org/math/Books/EC2.pdf',['II5torsion pp65–67','printed221/PDF226 exterior-square Weil-pairing determinant'],
 'Elliptic torsion has rank2 modulo3, with Galois determinant governed by roots of unity through the Weil pairing.',
 'Actual C49 equations generate a full3torsion field overC(E3), giving SL2F3 and an unramifiedQ8 quotient of the retained tower.',
 ['sources/milne-provenance-v1.json','sources/milne-Weil-read-window-v2.json','c49-level3-output-v2.json','c49-level3-derivation-v1.md','c49-phi-torsion-output-v1.json'],
 ['Complex functionfield, not arithmeticGaloisgroup overQ.','Inherited actualdegree4/24 andgenus49 inputs retained; original98mark missing.'])
source('stacks-08A2-regularity','https://stacks.math.columbia.edu/tag/08A2',['Lemmas33.35.10–11'],
 'Regularity propagates and gives surjectivity of multiplication by degree1 sections.',
 'Actual R1R2rank54 and abeliansurface3-regularity give the full degree1/2 generated sectionring; exact deficitaction then determines the conductor under sourceimagehypotheses.',
 ['sources/stacks-08A2-regularity.html','dgr-flex-and-section-ring-v1.md','dgr-multiplication-output-v1.json'],
 ['Named smoothsourcefibers andcomplete linear sectionbasis required.','No automatic idealimage or uniformparameterclaim.'])
source('biroth-integrable-moduli-2019','https://d-nb.info/1200661478/34',['printed71–77 Proposition5.35,Example5.37,Corollary5.38','printed78–80 Theorem5.39'],
 'Quarticgenerator complements are retained; saturation may change under specialization; DGRj0 moduli locus is necessary and component/coordinatecomparison remains unresolved.',
 'Historical comparison qualifies the new DGRfullring/image claims and preserves uniformspecialization/Heisenbergcoordinate obligations.',
 ['sources/biroth-integrable-2019.pdf','sources/supplemental-source-provenance-v1.json','dgr-flex-and-section-ring-v1.md'],
 ['Comparison-only source read; no new source execution credit or inferred generic-to-all-fibers ideal equality.'],status='comparison-only-guard')
source('milne-CM-v010-2020','https://www.jmilne.org/math/CourseNotes/CM.pdf',['I2Propositions2.2,2.4,2.6,2.8','I4CMtori andDefinition4.10'],
 'CMendomorphisms, rational Hodge tensor representations and integral infinity types retain their character and variance conventions.',
 'Actual four-donor graph projector realizes rank8 squaredcharacter in64-dimensional tensor; all embeddings show h22zero and preserve theindex2obstruction.',
 ['sources/milne-CM-read-window-v1.json','cm15-tensor-projector-output-v1.json','cm15-tensor-and-plane-integral-v1.md'],
 ['Algebraic donorprojector is not algebraicity of the comparison toCM15 or a tensor square root.','Chosen CM/rationalbases do not identify originalgeometricmarks or open topology.'])
source('villaflor-loyola-1812.03964v5-conic-periods','https://arxiv.org/abs/1812.03964',['Inherited exact512linear-cycle cup receiver from429–430'],
 'Linear-cycle intersection formula gives the retained literal plane cup matrix.',
 'New exact integerSmith form of the actual512matrix distinguishes coefficientpairing torsion from rationalHaar diagonal and ambientlattice saturation.',
 ['plane-integral-smith-output-v1.json','cm15-tensor-and-plane-integral-v1.md'],
 ['Sourcecupformula andrationalranks are inherited.','No ambientH4torsion, integralgeometric saturation or original24/Pham identification.'])
save('source-execution-v1.json',dict(schema='Theory431RootSourceExecution-v1',sources=sources,automatic_promotions=0,root_adjudicated=False,novelty_boundary='Classical source mechanisms, actual new receiver applications, and comparison-only guard reads are counted separately.'))
contracts=[]
def service(id,impl,schema,out_schema,receiver,positive,changed,evidence,deps,records,guards,statuses=['PASS']):
 contracts.append(dict(id=id,implementation=pin(impl),input_schema=schema,output_schema=out_schema,receiver=receiver,
  positive=pin(positive),changed=pin(changed),evidence=[pin(x)for x in evidence],dependencies=[pin(x)for x in deps],record_ids=records,
  guards=guards,environment='sage',arguments=['{input}'],max_input_bytes=4096,timeout_seconds=120,
  allowed_success_statuses=statuses,native_composable=False,automatic_promotions=0))
service('t431-DGR-flex-map-constructor-checked-v1',D/'dgr_flex_service_v1.py','Theory431DGRFlexInput-v1','Theory431DGRFlexOutput-v1','actual-DGR-genus4-curve-four-retained-fibers',D/'requests/dgr-flex-positive-v1.json',D/'requests/dgr-flex-changed-v1.json',[D/'dgr-flex-service-validation-v1.json'],[D/'dgr-flex-universal-output-v1.json',D/'dgr-flex-and-section-ring-v1.md'],['t431-root-DGR-explicit-flex-elliptic-maps'],['Four exactprofiles, retainedalgebraiccoefficients andmapindices.','Actualcurve maps anddifferentials, nooriginalsurfacecoordinates ormarking.'])
T=ROOT/'campaign-code/theory431/trajectory';deps=[ROOT/p['path']for p in read(T/'implementation-pins-v1.json')['dependencies']]+[T/'implementation-pins-v1.json']
service('t431-DGR-map-period-pipeline-checked-v1',T/'dgr_pipeline_v1.py','Theory431DGRPipelineInput-v1','Theory431DGRPipelineOutput-v1','actual-DGR-genus4-curve-four-retained-fibers',T/'requests/positive.json',T/'requests/changed-exceptional.json',[T/'evaluation-v2.json'],deps,['t431-root-DGR-typed-map-period-trajectory'],['Exactactualprofile/rootorder/target/differentialcomparison, two separatelycallablechildren.','ChildREFINE is a valid usefulpartial construction, not a completedperiodororiginalmark result.','One mathematicalfamily andzero trainingsamples; no nativeSource orlearnedgain.'],['PASS','REFINE'])
save('candidate-contracts-v1.json',dict(schema='Theory431RootCandidateServiceContracts-v1',contracts=contracts,automatic_promotions=0,root_adjudicated=False))
print('source applications',len(sources),'actual execution',sum(s['status']!='comparison-only-guard'for s in sources),'candidate services',len(contracts))

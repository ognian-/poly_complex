from build_packet_v1 import D,ROOT,pin,save,read
sources=[]
def source(id,url,anchors,claim,application,evidence,guards,status='receiver-local-source-application'):
 sources.append(dict(id=id,url=url,anchors=anchors,source_content=claim,receiver_application=application,source_to_execution=[pin((D/x).resolve())for x in evidence],guards=guards,status=status,authority='Candidate exact source-window and receiver-local written/computational application, pending independent review',automatic_promotions=0))
source('degtyarev-shimada-1405.4683v3','https://arxiv.org/abs/1405.4683',['Cor1.6,Theorems2.1–2.2,proof4.6; published2016 comparison'],
 'Fixed separated-binary planes span a primitive geometric lattice; actual oriented plane–Pham intersections are explicit.',
 'Actual signed octic coordinate adapter, full16807marked inverse, integral degree mod8, concrete plane equations and local ambient primitivity.',
 ['sources/degtyarev-shimada-provenance-v1.json','sources/published-comparison-fetch-v1.json','pham-integral-constructor-v1.md','pham-cycle-validation-v1.json'],
 ['Fixed512pairing only; original24 and all-pairing Hodge/saturation remain.','Barred-ring printed index caveat is bypassed by the explicit affine presentation and independent source.'])
source('aljovin-movasati-villaflor-1711.02628v2','https://arxiv.org/abs/1711.02628',['source main.tex lines600–699, affine Pham basis and period matrix'],
 'Affine Fermat homology has the explicit five-index Pham basis, with integral Hodge and linear-cycle lattices distinguished.',
 'Independently fixes the16807affine marking domain of the actual inverse and prevents an extra projective relation being imposed on affine homology.',
 ['sources/aljovin-movasati-villaflor-provenance-v1.json','sources/aljovin-movasati-villaflor-1711.02628v2.tex','pham-integral-constructor-v1.md','pham-cycle-validation-v1.json'],
 ['One shared Pham reconstruction family, no duplicate execution example credit.','No full octic Hodge generation or original24 map.'])
source('milne-elliptic-curves-2-2021','https://www.jmilne.org/math/Books/EC2.pdf',['II6pp69–71;III3pp95–99'],
 'Elliptic isogeny degree composition, complex lattice/differential realization and endomorphism order are retained.',
 'Explicit3then5isogeny maps and exact differential realize the actual principal order-minus60 sqrt(-15) graph, checked for both signs.',
 ['sources/milne-EC-CM-read-window-v1.json','cm15-graph-output-v1.json','cm-graph-service-validation-v1.json','cm15-graph-derivation-v1.md'],
 ['Chosen actual principal embedding and all three differential factors are required.','Classical CM realization, not primitive CM15 cycle algebraicity or index2 repair.'])
source('2609.34042-central-lift','https://arxiv.org/abs/2609.34042',['source paper.tex634–641'],
 'A quotient identity leaves two central lifts, distinguished by an actual faithful central witness.',
 'Comparison qualifies the actual C49 h-function lift; no mapping-class relation or integral98matrix is imported.',
 ['sources/central-lift-read-window-v1.json','q8-deck-derivation-v1.md','q8-deck-output-v1.json'],
 ['Comparison-only guard, no source execution credit.','Source genus2 mapping-class hypotheses differ from actualC49 function fields.'],status='comparison-only-guard')
save('source-execution-v1.json',dict(schema='Theory432RootSourceExecution-v1',sources=sources,automatic_promotions=0,root_adjudicated=False,novelty_boundary='Known source theorems, actual equation/mark adapters and comparison-only readings are distinct. Shared Pham sources are one mathematical family.'))
contracts=[]
def service(id,impl,schema,out,receiver,pos,changed,evidence,deps,records,guards,env='python',bound=1048576,statuses=['PASS']):
 contracts.append(dict(id=id,implementation=pin(impl),input_schema=schema,output_schema=out,receiver=receiver,positive=pin(pos),changed=pin(changed),evidence=[pin(x)for x in evidence],dependencies=[pin(x)for x in deps],record_ids=records,guards=guards,environment=env,arguments=['{input}'],max_input_bytes=bound,timeout_seconds=120,allowed_success_statuses=statuses,native_composable=False,automatic_promotions=0))
service('t432-Pham-integral-cycle-constructor-checked-v1',D/'pham_cycle_constructor_v1.py','Theory432PhamCycleInput-v1','Theory432PhamCycleOutput-v1','actual-central-octic-DS-Pham-fixed512',D/'requests/pham-plane-origin-v1.json',D/'requests/pham-signed-integral-v1.json',[D/'pham-cycle-validation-v1.json'],[D/'pham-integral-constructor-v1.md'],['t432-root-Pham-marked-integral-cycle-constructor'],['Full geometric mark/degree and coefficient mode required; original24 comparison is separate.','Signed equations are not effectivity or Chow equivalence.'])
service('t432-CM15-explicit-donor-graph-checked-v1',D/'cm15_graph_service_v1.py','Theory432CMGraphInput-v1','Theory432CMGraphOutput-v1','principal-order-minus60-donor-embedding-c=-sqrt5-i*sqrt15',D/'requests/cm-graph-plus-v1.json',D/'requests/cm-graph-minus-v1.json',[D/'cm-graph-service-validation-v1.json'],[D/'cm15-graph-output-v1.json',D/'cm15-graph-derivation-v1.md'],['t432-root-CM15-explicit-order-minus60-graph'],['Exact principal order-minus60 field embedding and sign.','Literal endomorphism graph does not repair primitiveCM15, h22zero or characterindex2.'],env='sage',bound=4096)
T=D.parent/'trajectory';deps=[ROOT/p['path']for p in read(T/'implementation-pins-v1.json')['dependencies']]+[T/'implementation-pins-v1.json']
service('t432-Pham-equations-pairing-pipeline-checked-v1',T/'pham_pipeline_v1.py','Theory432PhamPipelineInput-v1','Theory432PhamPipelineOutput-v1','actual-central-octic-DS-Pham-fixed512',T/'requests/positive-v1.json',T/'requests/signed-integral-v1.json',[T/'evaluation-v1.json'],deps,['t432-root-Pham-equations-pairing-trajectory'],['Two exact children with explicit central-fiber geometric label adapter.','Useful partial preserves signed equations without inferring absence of an effective representative.','One family, no learned gain or native composition.'],bound=1100000,statuses=['PASS','REFINE'])
save('candidate-contracts-v1.json',dict(schema='Theory432RootCandidateServiceContracts-v1',contracts=contracts,automatic_promotions=0,root_adjudicated=False))
print('sources',len(sources),'services',len(contracts))

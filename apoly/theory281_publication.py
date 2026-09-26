"""Main-only append-only publication after independent receiver reviews."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory280_live_search_current import CURRENT as PARENT
from theory281_live_search_current import CURRENT

MAIN='theory281-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'retain coefficient, carrier, domain, action, orientation, grading and native realization',
 'source similarity and matching sorts do not bind records to native inputs',
 'finite checks, written proofs, source authority and formal kernels remain distinct']
COMP=json.loads(r'''[["hodge","Explicit compact chamber cycles and actual Hodge periods","theory281-hodge.md","theory281-hodge-review.json",["Hodge","Chow","poly"],"Actual product pullback/intersection trace and projective cycle span remain."],["solid","Native scalar field and exact jet inverse criterion","theory281-solid.md","theory281-solid-review.json",["condensed","factorization","p-adic"],"Full native End, higher maps, scalar centrality and geometric perfectoid realization remain."],["spectral","Native dihedral trace, finite quotients and heat Mellin law","theory281-spectral.md","theory281-spectral-review.json",["discrete-Lie","spectral","RDIC","Fox-H","fold"],"Higher-rank/nonamenable/building receivers and general determinant approximation remain."],["AC","Paid Pareto certificate archive and resource-cap selection","theory281-ac-proof.md","theory281-ac-review.json",["Andrews-Curtis","Work2","automata"],"No generic success gain, difficult AC instances and deeper coordinate recognition remain."],["mellin","Two-parameter Gamma confluence and actual contour-wall forcing","theory281-mellin.md","theory281-mellin-review.json",["Fox-H","EML","factorization","fold"],"General collisions and pinching contours need separate receivers."],["corpus","Source-scoped compact period construction and relative support","theory281-corpus.md","theory281-corpus.json",["literature","Hodge"],"Sources do not automatically evaluate the actual target intersection."],["search","Scoped producer premise obstruction question experiment","theory281-search.md","theory281-search-review.json",["reflection","mechanism-search"],"Small source-role library is not whole-atlas semantics or a constructor binding."],["native","Supplied finite dihedral exact trace constructor","theory281-native.md","theory281-native-review.json",["spectral","search"],"Literal bounded family only; no inferred group action or source binding."],["formal","Involution Laplacian Newton and resource kernels","theory281-formal.md","theory281-formal.json",["formalization"],"Deep analytic geometric and native-category arguments remain written mathematics."],["halo","Fresh blind and conditioned four-client halo","theory281-conditioned-halo.md","theory281-conditioned-halo.json",["benchmarks"],"Inherited fifteen global obligations remain open."],["policy","Grouped construction trajectories and readiness","theory281-policy.md","theory281-policy.json",["trajectory-policy"],"No trained-policy or independent holdout gain."]]''')
WORKS=json.loads(r'''[["Pinned successor and inherited obligations","theory281-plan.md"],["Fresh blind four-client sentinel","theory281-blind-halo.md"],["Closed compact chamber cycle","theory281-hodge.md"],["Actual two-coordinate beta periods","theory281-hodge.md"],["Compact dual representatives and remaining intersection debt","theory281-hodge.md"],["Derived completion of native torsion towers","theory281-solid.md"],["Integral associate for 2-adic power series","theory281-solid.md"],["Finite-cell cofiber and scalar fraction field","theory281-solid.md"],["Nonlifting inverses and growth separator","theory281-solid.md"],["Scalar jet units and restricted centralizer","theory281-solid.md"],["Actual nonabelian group-ring Laplacian","theory281-spectral.md"],["Finite dihedral quotient determinants and exact moments","theory281-spectral.md"],["Heat and spectral-density exponents beyond trace rank","theory281-spectral.md"],["Native heat-Mellin gamma-ratio receiver","theory281-spectral.md"],["Retained multi-component abelian comparisons","theory281-spectral.json"],["Paid failed prefixes and cap-aware alternatives","theory281-ac-proof.md"],["Finite Pareto archive theorem","theory281-ac-proof.md"],["Frozen generic AC panel and hostile cap recoveries","theory281-ac.md"],["Independent collision parameters and stable Newton basis","theory281-mellin.md"],["Actual germ matching across discriminant","theory281-mellin.md"],["Contour wall and inhomogeneous correction","theory281-mellin.md"],["Independent review and main admission","theory281-main-integration.md"],["Read-only corpus and historical reopening","theory281-corpus.md"],["Selective reusable Lean kernels","theory281-formal.md"],["Matched source-kind search and reserved adjudication","theory281-search.md"],["Supplied native probes and hard rejection","theory281-native.md"],["Conditioned halo and unchanged global debts","theory281-conditioned-halo.md"],["Grouped policy and readiness evaluation","theory281-policy.md"],["Append-only atlas grammar and coordinates","theory281-main-integration.md"],["Current endpoint and manual validation","theory281-native.md"],["Synthesis and strongest successor","theory281.md"]]''')
SCHEMAS=json.loads(r'''[["CompactChamberPeriod",["ActualSmoothAffineReceiver","ClosedCharacterChamberCycle","InvertibleResiduePeriodMatrix"],"ExplicitCompactDualRepresentatives","hodge"],["NativeScalarField",["FaithfulCompletedScalarAction","NativeDerivedCompleteCofiber","IntegralAssociateConstruction"],"FaithfulNativeFractionFieldAction","solid"],["ScalarJetInverse",["NativeFieldAction","FiniteJordanScalarPolynomial"],"NativeScalarJetUnitCriterion","solid"],["DihedralHeatMellin",["ActualDihedralGroupRingBoundary","CanonicalPositiveTrace","KernelSubtractedHeat"],"GuardedNativeGammaRatioTransform","spectral"],["PaidParetoArchive",["SameSourceTargetNativeCertificates","ExactResourceVectors","FiniteResourceBox"],"FiniteArchiveOptimalFeasibleCertificate","AC"],["TwoParameterGammaConfluence",["GuardedThreeGammaPolePacket","UniformSeparatingContour","NewtonDividedDifferenceBasis"],"SameGermTwoParameterConfluence","mellin"],["ContourWallCorrection",["AdmissibleOrientedContourPair","ActualCrossedPoles","VanishingHorizontalEnds"],"ResidueCorrectedActualGerm","mellin"],["ScopedReadingRoles",["FrozenSourceQuestion","SourceReviewedRoleAnnotations","MatchedBoundedPortfolio"],"RoleScopedReadingFeedback","search"],["DihedralTraceExact",["DihedralTraceInput"],"DihedralTraceCertificate","native"]]''')

SCOPED_GUARDS=json.loads(r'''{"CompactChamberPeriod":["same actual affine X and rational projector e; not a general projective Hodge theorem","closed compact real chamber chain, addressed diagonal actions and actual residue forms","compact currents interpreted through Poincare duality; product restriction needs a legitimate transverse representative"],"NativeScalarField":["same native E,U,V,W and reflector Q from Theory280","exact iota, stable cofibers and limits; Q kills finite R-cells","integral associate c(0)=2^v, actual unit comparison E/c to U/c","constructed Frac(Z2[[t]]) subfield only, not full End or Q2((t))"],"ScalarJetInverse":["same coherent field action and Jordan jet X_r, integer r>=1","unit iff scalar constant nonzero; centralizer only in supplied scalar matrices"],"DihedralHeatMellin":["Gamma=infinite dihedral, b=(1-r)^a(1-s), integer a>=1","canonical normalized von Neumann trace, reduced kernel-subtracted heat","strip0<Re(z)<1/(2a); not group L2 Betti number or general determinant approximation"],"PaidParetoArchive":["same literal ordered rank-two source and target, fully paid fourteen native moves","completed replayed certificates only; stopped prefixes not solutions","finite archive and exact A,B,W; bounded producer complete only without budget-skipped candidates"],"TwoParameterGammaConfluence":["Gamma(s)Gamma(s-epsilon)Gamma(s-delta)Gamma(a-s)","5/4<Re(a)<2, abs(epsilon),abs(delta)<1/8, initial abs(Im(L))<2pi","upward initial Re(s)=1/2, actual germ and Newton basis retained"],"ContourWallCorrection":["actual pole separation and convergence required, not formal same ODE","wall pilot real0<delta<1/16<epsilon<1/8, upward1/16 and1/2 contours","sum confluent residues if poles coincide; no contour through poles"],"ScopedReadingRoles":["ten scoped role annotations only; unknown records remain unreviewed","all obstructions/questions remain visible, no semantic map from source-kind score"],"DihedralTraceExact":["literal integer n=3..32, a=1..4, moment_order=0..4, coefficient Z","exact finite trace formula, no automatic source binding or analytic-limit execution"]}''')

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,_,_,_ in COMP}|{r for _,_,_,r,_,_ in COMP}
    paths|={MAIN,'theory281-current-config.json','theory281-search-manual-snapshot.md','theory281-search-probes.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    outputs={};works=[]
    for n,(title,p) in enumerate(WORKS,39155):
        ep=f'evidence/Theory281-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory281WorkEvidence-v1','work':n,'title':title,'source':pin(p),
          'main_adjudication':pin(MAIN),'authority':'fine-grained recovery address; not an additional theorem','automatic_promotions':0})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{p}]({p}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate derivations.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    new={c:[] for c in COLS}
    def node(slug,title,p,**kw):
        rid='t281-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory281',
          'carrier':p,'receiver':title,'evidence':pin(p),'status':'main-adjudicated scoped record',
          'fiber':{'carrier':p,'grading':'address rank, not chain degree or trace dimension'},
          'semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,p):
        new['edges'].append({'id':'t281-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(p),'guards':GUARDS,'automatic_promotions':0})
    center=node('theory','Effective native mechanisms and measured information',MAIN)
    for slug,title,p,r,lines,debt in COMP:
        rid=node(slug,title,p,scoped_receipt=pin(r),mathematical_lineages=lines);edge(slug,rid,center,p)
        new['proof_routes'].append({'id':'T281-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':p,'receiver':title,'evidence':pin(p),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T281-RESIDUAL-'+slug,'carrier':rid,'observer':'named receiver-local residual',
          'kernel':debt,'zero_means':'named native obligation actually proved','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,p in json.loads(r'''[["t280-hodge","t281-hodge","actual-compact-representatives","theory281-hodge.md"],["t280-solid","t281-solid","native-scalar-localization","theory281-solid.md"],["t280-spectral","t281-spectral","actual-nonabelian-receiver","theory281-spectral.md"],["t280-AC","t281-AC","paid-resource-alternatives","theory281-ac-proof.md"],["t280-mellin","t281-mellin","two-parameter-collision","theory281-mellin.md"],["t281-spectral","t281-mellin","actual-heat-Mellin-transform","theory281-spectral.md"],["t281-native","t281-spectral","supplied-finite-quotient","theory281-native.md"],["t280-search","t281-search","scoped-source-kind-reading","theory281-search.md"]]'''):edge(slug,a,b,p)
    for slug,inc,p in [('component-residual',['spectral','native','formal'],'theory281-spectral.md'),
      ('paid-coordinates',['AC','formal'],'theory281-ac-proof.md'),
      ('actual-cycle-source',['hodge','corpus','halo'],MAIN),
      ('confluent-extension',['mellin','formal'],'theory281-mellin.md')]:
        new['higher_cells'].append({'id':'t281-cell-'+slug,'rank':2,'incidence':['t281-e-'+s for s in inc],
          'evidence':pin(p),'guards':GUARDS,'status':'guarded relation diagram, not cross-receiver equality'})
    comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    grammar=[]
    for name,ins,out,target in SCHEMAS:
        p=comp[target][0];exe=name=='DihedralTraceExact'
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory281['+name+']','arity':len(ins),
          'input_sorts':ins,'output_sort':out,'guards':GUARDS+SCOPED_GUARDS[name],'status':'reviewed supplied instance' if exe else 'main-reviewed mathematical schema',
          'semantic_executable':exe,'executor':'dihedral-trace-exact' if exe else None,'evidence':p,'receipt':pin(p),
          'native_binding':'explicit literal bounded input only; no source casting','automatic_promotions':0})
    specs=json.loads(r'''[["dihedral-common",["1/2",2],["kernel mass","reduced determinant"],"spectral","NativeDihedralInvariantPair",{"coefficient":"R","group":"infinite dihedral","a":"integer>=1","not_group_betti":true}],["dihedral-heat",["1/(2a)","Gamma(1/(2a))/(2*pi*a*4^((a+1)/(2a)))"],["heat exponent","heat coefficient"],"spectral","NativeHeatAsymptotic",{"coefficient":"R","a":"integer>=1","kernel_subtracted":true}],["dihedral-moments",[4,12,40],["first moment a=1","first moment a=2","first moment a=3"],"spectral","ParameterResolvedTraceMoment",{"coefficient":"Z","group":"infinite dihedral","moment":1}],["AC-cap",[2,2,0],["hostile cap recoveries","generic successes per arm","generic gain"],"AC","BoundedPaidPortfolioOutcome",{"coefficient":"Z","generic_cases":32,"cap_controls":2,"generic_speedup":false}],["gamma-basis",["exp(-(epsilon+delta)*L)",2,3],["Wronskian","independent parameters","triple Jordan length"],"mellin","GuardedNewtonConfluence",{"coefficient":"C","parameter_disk":"abs(epsilon),abs(delta)<1/8"}],["native-dihedral",[6,560,9834496],["rank","second moment","pseudodeterminant"],"native","FiniteDihedralExactFingerprint",{"coefficient":"Z","n":7,"a":2,"moment_order":2}]]''')
    coords=[]
    for slug,values,labels,target,kind,scope in specs:
        p,r=comp[target];shape=[len(values)]
        typed={'carrier':'Theory281/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope}
        row={'schema':'Theory281Coordinate-v1','id':'coord-t281-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named guarded quantities, not value-only equivalence','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity or symbolic formula','provenance':{**pin(r),'argument':pin(p),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,r,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t281-'+target,r)
    pc=read(PARENT['coordinates']);cp='theory281-coordinate-delta.jsonl';raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory281CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory281/grammar.jsonl';raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']};assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory281-native-response/v1',parent=PARENT['atlas'],work=39154+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory281/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory281_live_search_current.py',
        'immutable_configuration':pin('theory281-current-config.json'),'manual_snapshot':pin('theory281-search-manual-snapshot.md'),
        'native_objects':pin('theory269-native-objects.json'),'reading_contracts':pin('theory273-reading-library-v1.json'),
        'default_review_registry':CURRENT['registry'],'supplied_native_rules':84,'supplied_native_interfaces':90,
        'literal_catalogue_objects':54,'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39155,'last':39154+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory281-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory281-corpus.json'),'authority':'selected source scope, not whole-paper certification'})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory281/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),
      'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory281-publication.json']=json_data({'schema':'Theory281Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'new_counts':overlay['new_counts'],'work_count':len(WORKS),'coordinate_count':cm['target_count']},flush=True)

if __name__=='__main__':build()

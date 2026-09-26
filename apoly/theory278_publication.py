"""Main-owned typed, append-only mathematical publication after local review."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory277_live_search_current import CURRENT as PARENT
from theory278_live_search_current import CURRENT

MAIN='theory278-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local admission',
 'preserve carrier, coefficient, native realization, domain, grading and variance',
 'source similarity and reading roles are not native object bindings',
 'proofs, hostiles and alternate paths retained; no global conjecture discharge']
COMP=[
  [
    "hodge",
    "Actual global/local Milnor and two-coordinate cycle receiver",
    "theory278-hodge.md",
    "theory278-hodge-review.json",
    [
      "Hodge",
      "Chow",
      "fold"
    ],
    "Actual two period coordinates, full support kernel, second block and projective infinity remain."
  ],
  [
    "solid",
    "Pure-denominator native companions and derived intertwiners",
    "theory278-solid.md",
    "theory278-solid-review.json",
    [
      "condensed",
      "factorization",
      "automata"
    ],
    "Arbitrary primitive arithmetic decomposition and geometric perfectoid realization remain."
  ],
  [
    "recurrence",
    "Mixed arithmetic place through a native Prüfer comparison",
    "theory278-solid.md",
    "theory278-solid-review.json",
    [
      "p-adic",
      "condensed",
      "fold"
    ],
    "Selected mixed polynomial only; full endomorphism and composition algebras remain."
  ],
  [
    "spectral",
    "Real-weight A2 law and incidence-resolved rank-two arrangements",
    "theory278-spectral.md",
    "theory278-spectral-review.json",
    [
      "RDIC",
      "Fox-H",
      "Coxeter",
      "object-per-dimension"
    ],
    "No general arrangement gamma quotient or nonabelian building theorem."
  ],
  [
    "covers",
    "Infinite Haar law versus matrix-sensitive finite torus fold",
    "theory278-spectral.md",
    "theory278-spectral-review.json",
    [
      "fold",
      "L2",
      "spectral"
    ],
    "Finite aliasing is not infinite determinant approximation; matrix not degree is retained."
  ],
  [
    "corpus",
    "Twisted TS source and a local Hilbert-numerator falsifier",
    "theory278-corpus.md",
    "theory278-corpus.json",
    [
      "Hodge",
      "literature"
    ],
    "Selected passages only; no full source theorem certification."
  ],
  [
    "search",
    "Reviewed mechanism-to-constructor portfolios",
    "theory278-search.md",
    "theory278-search-review.json",
    [
      "reflection",
      "multiscale",
      "meta-grammar"
    ],
    "Manual curation exposed known recipes; no independent discovery or default policy promotion."
  ],
  [
    "native",
    "Supplied exact torus-fold constructor",
    "theory278-native.md",
    "theory278-native-review.json",
    [
      "search",
      "spectral",
      "fold"
    ],
    "Bounded integral inputs only; no runtime proof of infinite analytic law."
  ],
  [
    "formal",
    "Finite normalized-trace fold and missing-fibre kernels",
    "theory278-formal.md",
    "theory278-formal.json",
    [
      "formalization",
      "fold"
    ],
    "Analytic, solid and mixed-Hodge arguments are not Lean formalizations."
  ],
  [
    "halo",
    "Fresh blind and conditioned four-client packets",
    "theory278-conditioned-halo.md",
    "theory278-conditioned-halo.json",
    [
      "benchmarks"
    ],
    "All15 hard gates remain open."
  ],
  [
    "policy",
    "Grouped trajectory exports and readiness assessment",
    "theory278-policy.md",
    "theory278-policy.json",
    [
      "trajectory-policy"
    ],
    "No independent learned holdout; training remains disabled."
  ]
]

WORKS=[
  [
    "Pinned fourth autonomous successor",
    "theory278-plan.md"
  ],
  [
    "Fresh blind four-client sentinels",
    "theory278-blind-halo.md"
  ],
  [
    "Proper weighted exhaustion and infinity control",
    "theory278-hodge.md"
  ],
  [
    "Algebraic nearby-cycle comparison",
    "theory278-hodge.md"
  ],
  [
    "Shifted and twisted Thom–Sebastiani receiver",
    "theory278-hodge.md"
  ],
  [
    "Same-cycle symmetries and two Hodge coordinates",
    "theory278-hodge.md"
  ],
  [
    "Independent Hodge and source review",
    "theory278-hodge-review.md"
  ],
  [
    "Pure-denominator integral resolution comparison",
    "theory278-solid.md"
  ],
  [
    "Irreducible and repeated companion actions",
    "theory278-solid.md"
  ],
  [
    "Derived polynomial intertwiners",
    "theory278-solid.md"
  ],
  [
    "Mixed all-index recurrence and nonvanishing",
    "theory278-solid.md"
  ],
  [
    "Native Prüfer comparison and selected arithmetic place",
    "theory278-solid.md"
  ],
  [
    "Independent native arithmetic review",
    "theory278-solid-review.md"
  ],
  [
    "Positive real-weight Mellin law",
    "theory278-spectral.md"
  ],
  [
    "Rank-two divisor and Haar-density response",
    "theory278-spectral.md"
  ],
  [
    "Infinite and finite torus-fold separation",
    "theory278-spectral.md"
  ],
  [
    "Independent exact spectral reconstruction",
    "theory278-spectral-review.md"
  ],
  [
    "Supplied torus-fold finite constructor",
    "theory278-native.md"
  ],
  [
    "Read-only corpus and orthogonal falsifier",
    "theory278-corpus.md"
  ],
  [
    "Three finite-fold Lean kernels",
    "theory278-formal.md"
  ],
  [
    "Frozen portable mechanism experiment",
    "theory278-search-design.md"
  ],
  [
    "Source-gated constructor probes",
    "theory278-search.md"
  ],
  [
    "Main fixed-queue adjudication",
    "theory278-search-adjudication.md"
  ],
  [
    "Maintained operational search manual",
    "theory278-search-manual-snapshot.md"
  ],
  [
    "Grouped trajectories and learning readiness",
    "theory278-policy.md"
  ],
  [
    "Conditioned standing clients",
    "theory278-conditioned-halo.md"
  ],
  [
    "Main authority and admission",
    "theory278-main-integration.md"
  ],
  [
    "Fourth-campaign synthesis and successor",
    "theory278.md"
  ]
]

SCHEMAS=[
  [
    "WeightedMilnorComparison",
    [
      "ActualWeightedPolynomial",
      "ProperRadialCriticalLevelProof",
      "AlgebraicNearbyPullback"
    ],
    "EquivariantGlobalLocalMHS",
    "theory278-hodge.md"
  ],
  [
    "SameCycleSymmetryReceiver",
    [
      "ProperSignedCycleMaps",
      "EquivariantTwistedTS",
      "FiniteSymmetryCharacters"
    ],
    "TwoHodgeCoordinatesNotValues",
    "theory278-hodge.md"
  ],
  [
    "PureDenominatorCompanion",
    [
      "IntegralPolynomial",
      "PureDenominatorPrimeGuards",
      "IntegralResolutionMaps"
    ],
    "CoherentNativeCompanion",
    "theory278-solid.md"
  ],
  [
    "DerivedCompanionMaps",
    [
      "TwoNativeCompanions",
      "RationalSylvesterReduction"
    ],
    "DerivedIntertwinerWithShiftedSummand",
    "theory278-solid.md"
  ],
  [
    "MixedPrueferPlace",
    [
      "MixedIntegralCoefficientAlgebra",
      "FiniteFreeLattice",
      "SpecifiedPrueferQuotient"
    ],
    "NativeQ2ActionWithSelectedInverseRoot",
    "theory278-solid.md"
  ],
  [
    "RealWeightedMellin",
    [
      "PositiveRealA2Weights",
      "NormalizedHaarTrace",
      "AnalyticContinuationProof"
    ],
    "RealWeightFoxHCollisionLaw",
    "theory278-spectral.md"
  ],
  [
    "RankTwoArrangementResponse",
    [
      "PrimitiveNonparallelCharacters",
      "PositiveWeights",
      "HaarJacobianAndLatticeIndex"
    ],
    "HeatExponentLogAndMetricCoefficient",
    "theory278-spectral.md"
  ],
  [
    "TorusFoldLaw",
    [
      "NonsingularIntegralMatrix",
      "NormalizedHaarProbability",
      "SpecifiedFiniteQuotient"
    ],
    "InfiniteLawWithFiniteImageResidual",
    "theory278-spectral.md"
  ],
  [
    "ReviewedMechanismProposal",
    [
      "ReviewedSourceMechanism",
      "ReceiverQualifiedQuestion",
      "ExplicitInputOrProducerDebt"
    ],
    "SourceGatedProposalNotBinding",
    "theory278-search.md"
  ],
  [
    "TorusFoldExact",
    [
      "TorusFoldInput"
    ],
    "TorusFoldExactCertificate",
    "theory278-native.md"
  ]
]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,r,_,_ in COMP}|{r for _,_,p,r,_,_ in COMP}
    paths|={'theory278-search-config.json','theory278-search-manual-snapshot.md','theory278-search-adjudication.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    outputs={};works=[]
    for n,(title,path) in enumerate(WORKS,39067):
        ep=f'evidence/Theory278-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory278WorkEvidence-v1','work':n,'title':title,
          'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
          'authority':'fine-grained recovery address; not an additional theorem'})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate proof paths.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS}
    def node(slug,title,path,**kw):
        rid='t278-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory278',
          'carrier':path,'receiver':title,'evidence':pin(path),
          'fiber':{'carrier':path,'grading':'address rank; not chain degree or trace rank'},
          'status':'main-adjudicated scoped record','semantic_executable':False,'automatic_promotions':0,**kw})
        return rid
    def edge(slug,a,b,path):
        new['edges'].append({'id':'t278-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0})
    center=node('theory','Native Hodge, arithmetic-place and real spectral response',MAIN)
    for slug,title,path,receipt,lines,debt in COMP:
        rid=node(slug,title,path,mathematical_lineages=lines,scoped_receipt=pin(receipt))
        edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T278-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':path,'receiver':title,'evidence':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T278-RESIDUAL-'+slug,'carrier':rid,
          'observer':'named receiver-local residual','kernel':debt,'zero_means':'native input supplied and checked',
          'status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,path in [
      ('t277-hodge','t278-hodge','actual-global-local-and-cycle-character','theory278-hodge.md'),
      ('t277-solid','t278-solid','pure-denominator-native-companion','theory278-solid.md'),
      ('t278-solid','t278-recurrence','mixed-pruefer-arithmetic-place','theory278-solid.md'),
      ('t277-spectral','t278-spectral','real-weight-and-arrangement-response','theory278-spectral.md'),
      ('t278-spectral','t278-covers','positive-law-and-finite-cover-residual','theory278-spectral.md'),
      ('t278-hodge','t278-corpus','shifted-twisted-TS-and-source-guard','theory278-corpus.md'),
      ('t278-native','t278-covers','supplied-finite-certificate-not-analytic-proof','theory278-native.md'),
      ('t277-search','t278-search','curated-mechanism-to-constructor','theory278-search-adjudication.md')]:edge(slug,a,b,path)
    for slug,parts,path in [
      ('native-action-and-cofiber',['solid','recurrence'],'theory278-solid.md'),
      ('root-law-and-cover',['spectral','covers','formal'],'theory278-spectral.md'),
      ('affine-response-source-guard',['hodge','corpus','halo'],MAIN)]:
        new['higher_cells'].append({'id':'t278-cell-'+slug,'rank':2,'incidence':['t278-e-'+p for p in parts],
          'evidence':pin(path),'guards':GUARDS,'status':'guarded relation diagram; no cross-receiver equality inferred'})
    grammar=[]
    for name,ins,out,path in SCHEMAS:
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory278['+name+']',
          'arity':len(ins),'input_sorts':ins,'output_sort':out,'guards':GUARDS,
          'status':'reviewed checked instance' if name=='TorusFoldExact' else 'main-reviewed mathematical proposal schema',
          'semantic_executable':name=='TorusFoldExact',
          'executor':'torus-fold-exact' if name=='TorusFoldExact' else None,'evidence':path,'receipt':pin(path),'automatic_promotions':0,
          'native_binding':'explicit literal bounded input required; no source-record casting'})
    specs=[
  [
    "affine-betti",
    [
      1,
      0,
      0,
      49,
      882
    ],
    [
      "H0",
      "H1",
      "H2",
      "H3",
      "H4"
    ],
    "hodge",
    "GradedBettiDimension",
    {
      "coefficient": "Q",
      "carrier": "actual H=-1",
      "not_cycle_values": True
    }
  ],
  [
    "cycle-receiver",
    [
      882,
      12,
      6,
      2
    ],
    [
      "full H4",
      "four symmetries",
      "kappa added",
      "Hodge type added"
    ],
    "hodge",
    "GuardedCycleReceiverDimension",
    {
      "coefficient": "Q",
      "same_cycle": True,
      "values_unevaluated": True
    }
  ],
  [
    "quartic-weights",
    [
      12,
      6
    ],
    [
      "weight1",
      "weight2"
    ],
    "hodge",
    "WeightGradedDimension",
    {
      "coefficient": "Q",
      "carrier": "two affine quartics; not compact genus9"
    }
  ],
  [
    "companion-ranks",
    [
      2,
      4,
      6
    ],
    [
      "r1",
      "r2",
      "r3"
    ],
    "solid",
    "NativeCompanionMultiplicity",
    {
      "coefficient": "Z",
      "polynomial": "(1-2z^2)^r",
      "not_pointset_dimension": True
    }
  ],
  [
    "mixed-place",
    [
      1,
      -1
    ],
    [
      "v2(alpha)",
      "v2(beta)"
    ],
    "recurrence",
    "ArithmeticPlaceValuation",
    {
      "coefficient": "Z",
      "polynomial": "2z^2-z+2",
      "native_L": "beta",
      "not_original_rational_half": True
    }
  ],
  [
    "arrangement-moments",
    [
      16,
      24
    ],
    [
      "standard A2",
      "third character (2,1)"
    ],
    "spectral",
    "FirstTraceMoment",
    {
      "coefficient": "Z",
      "weights": [
        1,
        2,
        1
      ],
      "normalization": "Haar probability"
    }
  ],
  [
    "critical-coefficient",
    [
      1,
      "1/sqrt(2)"
    ],
    [
      "standard A2",
      "third character (2,1)"
    ],
    "spectral",
    "RelativeLeadingHeatCoefficient",
    {
      "coefficient": "R",
      "weights": [
        1,
        2,
        1
      ],
      "same_exponent": "1/4",
      "same_log_degree": 1
    }
  ],
  [
    "fold-rank",
    [
      2,
      0
    ],
    [
      "identity",
      "diag(1,3)"
    ],
    "covers",
    "FiniteBoundaryRank",
    {
      "coefficient": "Q",
      "N": 3,
      "weights": [
        1,
        1,
        1
      ],
      "infinite_laws_equal": True
    }
  ],
  [
    "formal",
    [
      3
    ],
    [
      "general variable theorems"
    ],
    "formal",
    "FormalKernelCount",
    {
      "coefficient": "Z",
      "deep_geometry_formalized": False
    }
  ]
]
    coords=[];comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    for slug,values,labels,target,kind,scope in specs:
        path,receipt=comp[target]
        typed={'carrier':'Theory278/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope};shape=[len(values)]
        row={'schema':'Theory278Coordinate-v1','id':'coord-t278-'+slug,**typed,'shape':shape,
          'observer':kind,'normalization':'named guarded quantities; no value-only equivalence','exact':True,
          'guards':GUARDS,'authority':'main-adjudicated scoped quantities',
          'provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},'automatic_promotions':0,
          'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t278-'+target,receipt)
    pc=read(PARENT['coordinates']);cp='theory278-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory278CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
      'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
      'parent_count':pc['target_count'],'new_count':len(coords),'target_count':pc['target_count']+len(coords),
      'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,'automatic_promotions':0,'main_adjudicated':True}
    cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory278/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory278-native-real-response/v1',parent=PARENT['atlas'],
      work=39066+len(WORKS),grammar=CURRENT['grammar'],halo='halo-deltas/theory278/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory278_live_search_current.py',
        'immutable_configuration':pin('theory278-current-config.json'),'manual_snapshot':pin('theory278-search-manual-snapshot.md'),
        'mixed_arity':'reviewed mechanism experiment opt-in; default ranking unchanged','native_objects':pin('theory269-native-objects.json'),
        'reading_contracts':pin('theory273-reading-library-v1.json'),'default_review_registry':CURRENT['registry'],
        'supplied_native_rules':81,'supplied_native_interfaces':87,'literal_catalogue_objects':54,
        'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39067,'last':39066+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory278-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory278-corpus.json'),'authority':'source-scoped prerequisite and local consequence'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
  {
    "id": "T277-RESIDUAL-hodge",
    "scope": "actual global/local comparison and two-coordinate same-cycle receiver",
    "remaining": "evaluate both actual coordinates; Chow and projective endpoints remain",
    "evidence": "theory278-hodge.md"
  },
  {
    "id": "T277-RESIDUAL-recurrence",
    "scope": "pure-denominator companions and native mixed Pruefer place",
    "remaining": "general arithmetic place decomposition and geometric receiver remain",
    "evidence": "theory278-solid.md"
  },
  {
    "id": "T277-RESIDUAL-spectral",
    "scope": "real weights, rank-two arrangements and finite/infinite torus law",
    "remaining": "nonabelian/building receivers and general arrangement transforms remain",
    "evidence": "theory278-spectral.md"
  },
  {
    "id": "T277-RESIDUAL-search",
    "scope": "reviewed known mechanisms activate three supplied constructor families",
    "remaining": "missing producers and semantic slot failures; no autonomous novelty",
    "evidence": "theory278-search-adjudication.md"
  }
]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory278/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory278-publication.json']=json_data({'schema':'Theory278Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'new':overlay['new_counts'],'grammar_added':len(grammar),'coordinates_added':len(coords)},flush=True)

if __name__=='__main__':build()

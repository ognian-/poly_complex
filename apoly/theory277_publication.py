"""Main-owned typed, append-only mathematical publication after local review."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory276_live_search_current import CURRENT as PARENT
from theory277_live_search_current import CURRENT

MAIN='theory277-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local admission',
 'preserve carrier, coefficient, native realization, domain, grading and variance',
 'source similarity and reading roles are not native object bindings',
 'proofs, hostiles and alternate paths retained; no global conjecture discharge']
COMP=[
  [
    "hodge",
    "Actual residual normalization and proper product-curve correspondence",
    "theory277-hodge.md",
    "theory277-hodge-review.json",
    [
      "Hodge",
      "Chow",
      "fold"
    ],
    "Ambient nonvanishing, full Gysin kernel, same-cycle vanishing-cycle comparison and projective infinity remain."
  ],
  [
    "solid",
    "Native nilpotent arithmetic jets and coherent extensions",
    "theory277-solid.md",
    "theory277-solid-review.json",
    [
      "condensed",
      "fold",
      "factorization"
    ],
    "No geometric perfectoid realization; underlying object equivalence does not preserve the coherent jet."
  ],
  [
    "recurrence",
    "Primitive polynomial rationality and derived equivariant mapping complexes",
    "theory277-solid.md",
    "theory277-solid-review.json",
    [
      "condensed",
      "p-adic",
      "automata"
    ],
    "General primitive irreducible native classification and underlying prime-support nonisomorphism remain."
  ],
  [
    "spectral",
    "Weighted A2 group boundary with exact beta and Mellin law",
    "theory277-spectral.md",
    "theory277-spectral-review.json",
    [
      "Coxeter",
      "RDIC",
      "Fox-H",
      "factorization"
    ],
    "Positive integer weights and specified group receiver; no general arrangement or nonabelian theorem."
  ],
  [
    "covers",
    "Equal-cover invariants separate from collision-resolved spectral response",
    "theory277-spectral.md",
    "theory277-spectral-review.json",
    [
      "fold",
      "L2",
      "spectral"
    ],
    "A law identity is not an operator factorization; finite determinant excludes kernel."
  ],
  [
    "corpus",
    "Read-only source challenge and orthogonal reopening",
    "theory277-corpus.md",
    "theory277-corpus.json",
    [
      "Hodge",
      "literature",
      "ETP"
    ],
    "A source Thom-Sebastiani mechanism needs an actual same-cycle/global comparison."
  ],
  [
    "search",
    "Unary-canonical reading portfolios and exact detector probes",
    "theory277-search.md",
    "theory277-search-review.json",
    [
      "reflection",
      "multiscale",
      "meta-grammar"
    ],
    "Reading annotations are not semantic receiver filtering or native bindings; no automatic policy promotion."
  ],
  [
    "native",
    "Supplied weighted-root exact finite constructor",
    "theory277-native.md",
    "theory277-native.json",
    [
      "search",
      "spectral",
      "factorization"
    ],
    "Literal bounded inputs only; no runtime analytic proof or arbitrary record-to-port binding."
  ],
  [
    "formal",
    "Three variable-level nilpotent and wall Lean kernels",
    "theory277-formal.md",
    "theory277-formal.json",
    [
      "formalization"
    ],
    "Deep native, geometric and analytic theorems remain written/source-scoped proofs."
  ],
  [
    "halo",
    "Fresh blind and conditioned four-client packets",
    "theory277-conditioned-halo.md",
    "theory277-conditioned-halo.json",
    [
      "benchmarks"
    ],
    "All15 standing hard gates remain open."
  ],
  [
    "policy",
    "Canonical grouped trajectory readiness",
    "theory277-policy.md",
    "theory277-policy.json",
    [
      "trajectory-policy"
    ],
    "No independent temporal/whole-lineage learned evaluation; training remains disabled."
  ]
]

WORKS=[
  [
    "Pinned third autonomous successor",
    "theory277-plan.md"
  ],
  [
    "Fresh blind four-client interface questions",
    "theory277-blind-halo.md"
  ],
  [
    "Actual residual surface normalization",
    "theory277-hodge.md"
  ],
  [
    "Product of curves and addressed quotient cover",
    "theory277-hodge.md"
  ],
  [
    "Proper graph correspondence on the full affine receiver",
    "theory277-hodge.md"
  ],
  [
    "Independent Hodge review and ambient debt",
    "theory277-hodge-review.md"
  ],
  [
    "Nilpotent Bezout inverse and actual resolution maps",
    "theory277-solid.md"
  ],
  [
    "Coherent arithmetic Jordan jets",
    "theory277-solid.md"
  ],
  [
    "Primitive content exactly controls rationality",
    "theory277-solid.md"
  ],
  [
    "Derived maps and nonsplit equivariant extensions",
    "theory277-solid.md"
  ],
  [
    "Split factor decomposition after rationalization",
    "theory277-solid-review.md"
  ],
  [
    "Weighted integral root boundary",
    "theory277-spectral.md"
  ],
  [
    "Dixon moments and positive beta coupling",
    "theory277-spectral.md"
  ],
  [
    "Exact Fox-H packet and collision wall",
    "theory277-spectral.md"
  ],
  [
    "Independent spectral review and cover separator",
    "theory277-spectral-review.md"
  ],
  [
    "Supplied exact root constructor",
    "theory277-native.md"
  ],
  [
    "Read-only corpus and orthogonal reopening",
    "theory277-corpus.md"
  ],
  [
    "Three reusable formal kernels",
    "theory277-formal.md"
  ],
  [
    "Frozen unary-canonical comparison",
    "theory277-search-design.md"
  ],
  [
    "Actual reading portfolio comparison",
    "theory277-search.md"
  ],
  [
    "Independent search review and main adjudication",
    "theory277-search-adjudication.md"
  ],
  [
    "Maintained search documentation",
    "theory277-search-manual-snapshot.md"
  ],
  [
    "Canonical trajectory and learning readiness",
    "theory277-policy.md"
  ],
  [
    "Conditioned benchmark obligations",
    "theory277-conditioned-halo.md"
  ],
  [
    "Main mathematical admission and authority boundaries",
    "theory277-main-integration.md"
  ],
  [
    "Synthesis and actual successor frontier",
    "theory277.md"
  ]
]

SCHEMAS=[
  [
    "ResidualNormalization",
    [
      "ActualResidualEquations",
      "IntegralFiniteExtension",
      "BirationalOpenComparison"
    ],
    "SameResidualNormalization",
    "theory277-hodge.md"
  ],
  [
    "ProperCurveProductPresentation",
    [
      "AddressedProductCover",
      "ProperGraphClosure",
      "GenericDegree"
    ],
    "ProperCycleCorrespondenceWithAmbientDebt",
    "theory277-hodge.md"
  ],
  [
    "NativeNilpotentJet",
    [
      "CoprimeRecurrence",
      "NilpotentBezoutInverse",
      "NativeCotensorResolution"
    ],
    "CoherentArithmeticJet",
    "theory277-solid.md"
  ],
  [
    "PrimitiveRationality",
    [
      "NonzeroIntegerPolynomial",
      "NativeProductCofiber",
      "AllPrimeReductionArgument"
    ],
    "RationalInvisibleObjectIffPrimitive",
    "theory277-solid.md"
  ],
  [
    "DerivedJetMaps",
    [
      "CoherentPolynomialActions",
      "NativeFreeResolution",
      "RationalNilpotentOperators"
    ],
    "DerivedIntertwinerFiber",
    "theory277-solid.md"
  ],
  [
    "WeightedRootMellin",
    [
      "PositiveIntegerRootWeights",
      "PositiveGroupTrace",
      "DixonBetaMeasureProof"
    ],
    "WeightedFoxHCollisionPacket",
    "theory277-spectral.md"
  ],
  [
    "EqualCoverSpectralSeparator",
    [
      "FixedRootIncidence",
      "EqualTotalWeights",
      "NativeTraceLaw"
    ],
    "NonredundantSpectralResponse",
    "theory277-spectral.md"
  ],
  [
    "UnaryCanonicalReading",
    [
      "OrderedDistinctRolePools",
      "UnaryOccurrenceQuotient",
      "ReceiverDebtAnnotations"
    ],
    "GuardedPortfolioNotBinding",
    "theory277-search.md"
  ],
  [
    "WeightedRootExact",
    [
      "WeightedRootInput"
    ],
    "WeightedRootExactCertificate",
    "theory277-native.md"
  ]
]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,r,_,_ in COMP}|{r for _,_,p,r,_,_ in COMP}
    paths|={'theory277-search-config.json','theory277-search-manual-snapshot.md','theory277-search-adjudication.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    outputs={};works=[]
    for n,(title,path) in enumerate(WORKS,39041):
        ep=f'evidence/Theory277-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory277WorkEvidence-v1','work':n,'title':title,
          'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
          'authority':'fine-grained recovery address; not an additional theorem'})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate proof paths.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS}
    def node(slug,title,path,**kw):
        rid='t277-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory277',
          'carrier':path,'receiver':title,'evidence':pin(path),
          'fiber':{'carrier':path,'grading':'address rank; not chain degree or trace rank'},
          'status':'main-adjudicated scoped record','semantic_executable':False,'automatic_promotions':0,**kw})
        return rid
    def edge(slug,a,b,path):
        new['edges'].append({'id':'t277-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0})
    center=node('theory','Residual curve correspondences, arithmetic jets and weighted spectral collisions',MAIN)
    for slug,title,path,receipt,lines,debt in COMP:
        rid=node(slug,title,path,mathematical_lineages=lines,scoped_receipt=pin(receipt))
        edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T277-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':path,'receiver':title,'evidence':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T277-RESIDUAL-'+slug,'carrier':rid,
          'observer':'named receiver-local residual','kernel':debt,'zero_means':'native input supplied and checked',
          'status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,path in [
      ('t276-hodge','t277-hodge','proper-residual-curve-correspondence','theory277-hodge.md'),
      ('t276-solid','t277-solid','native-arithmetic-cofiber','theory277-solid.md'),
      ('t277-solid','t277-recurrence','coherent-jet-and-derived-intertwiner','theory277-solid.md'),
      ('t276-spectral','t277-spectral','joint-dependence-changes-exponent','theory277-spectral.md'),
      ('t277-spectral','t277-covers','positive-law-and-finite-cover-residual','theory277-spectral.md'),
      ('t277-hodge','t277-corpus','global-gysin-versus-local-tube','theory277-corpus.md'),
      ('t277-native','t277-covers','supplied-finite-certificate-not-analytic-proof','theory277-native.md'),
      ('t276-search','t277-search','unary-canonical-slots-and-receiver-debt','theory277-search-adjudication.md')]:edge(slug,a,b,path)
    for slug,parts,path in [
      ('native-action-and-cofiber',['solid','recurrence','formal'],'theory277-solid.md'),
      ('root-law-and-cover',['spectral','covers'],'theory277-spectral.md'),
      ('affine-response-source-guard',['hodge','corpus','halo'],MAIN)]:
        new['higher_cells'].append({'id':'t277-cell-'+slug,'rank':2,'incidence':['t277-e-'+p for p in parts],
          'evidence':pin(path),'guards':GUARDS,'status':'guarded relation diagram; no cross-receiver equality inferred'})
    grammar=[]
    for name,ins,out,path in SCHEMAS:
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory277['+name+']',
          'arity':len(ins),'input_sorts':ins,'output_sort':out,'guards':GUARDS,
          'status':'reviewed checked instance' if name=='WeightedRootExact' else 'main-reviewed mathematical proposal schema',
          'semantic_executable':name=='WeightedRootExact',
          'executor':'weighted-root-exact' if name=='WeightedRootExact' else None,'evidence':path,'receipt':pin(path),'automatic_promotions':0,
          'native_binding':'explicit literal bounded input required; no source-record casting'})
    specs=[
  [
    "residual-cover",
    [
      4
    ],
    [
      "generic_cover_degree"
    ],
    "hodge",
    "ProperResidualCoverDegree",
    {
      "coefficient": "Q",
      "carrier": "actual K_s in affine endpoint",
      "ambient_nonvanishing": False
    }
  ],
  [
    "jet-order",
    [
      1,
      2,
      3
    ],
    [
      "r1",
      "r2",
      "r3"
    ],
    "solid",
    "CoherentNilpotenceOrder",
    {
      "coefficient": "Q",
      "receiver": "W_(a-bz)^r, gcd(a,b)=1,b>=2",
      "underlying_only": False
    }
  ],
  [
    "root-exponent",
    [
      "1/6",
      "1/6",
      "1/8"
    ],
    [
      "222",
      "321",
      "411"
    ],
    "spectral",
    "TraceSpectralExponent",
    {
      "coefficient": "Q",
      "positive_weights": True,
      "same_total": 6,
      "NS_normalization": "twice exponent"
    }
  ],
  [
    "root-log",
    [
      0,
      1,
      0
    ],
    [
      "222",
      "321",
      "411"
    ],
    "spectral",
    "LeadingHeatLogDegree",
    {
      "coefficient": "Z",
      "same_total": 6
    }
  ],
  [
    "root-moment",
    [
      90,
      120,
      168
    ],
    [
      "222",
      "321",
      "411"
    ],
    "spectral",
    "FirstTraceMoment",
    {
      "coefficient": "Z",
      "normalization": "Haar probability",
      "not_finite_N3_trace": True
    }
  ],
  [
    "cover-pdet",
    [
      531441,
      531441,
      531441
    ],
    [
      "222",
      "321",
      "411"
    ],
    "covers",
    "FiniteRootCoverPseudodeterminant",
    {
      "coefficient": "Z",
      "N": 3,
      "omit_kernel": True,
      "ordinary_determinant": 0
    }
  ],
  [
    "formal",
    [
      3
    ],
    [
      "general_variable_theorems"
    ],
    "formal",
    "FormalKernelCount",
    {
      "coefficient": "Z",
      "deep_geometry_formalized": False
    }
  ]
]
    specs.append(['cover-four-trace',[96,112,160],['222','321','411'],'covers',
      'FiniteRootCoverNormalizedTrace',{'coefficient':'Q','N':4,'normalization':'divide matrix trace by16',
        'same_rank_and_pdet':True,'independent_argument':'theory277-spectral-review.md'}])
    coords=[];comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    for slug,values,labels,target,kind,scope in specs:
        path,receipt=comp[target]
        typed={'carrier':'Theory277/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope};shape=[len(values)]
        row={'schema':'Theory277Coordinate-v1','id':'coord-t277-'+slug,**typed,'shape':shape,
          'observer':kind,'normalization':'named guarded quantities; no value-only equivalence','exact':True,
          'guards':GUARDS,'authority':'main-adjudicated scoped quantities',
          'provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},'automatic_promotions':0,
          'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t277-'+target,receipt)
    pc=read(PARENT['coordinates']);cp='theory277-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory277CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
      'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
      'parent_count':pc['target_count'],'new_count':len(coords),'target_count':pc['target_count']+len(coords),
      'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,'automatic_promotions':0,'main_adjudicated':True}
    cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory277/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory277-multiplicity-collision-receivers/v1',parent=PARENT['atlas'],
      work=39040+len(WORKS),grammar=CURRENT['grammar'],halo='halo-deltas/theory277/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory277_live_search_current.py',
        'immutable_configuration':pin('theory277-search-config.json'),'manual_snapshot':pin('theory277-search-manual-snapshot.md'),
        'mixed_arity':'unary-canonical opt-in pilot; default ranking unchanged','native_objects':pin('theory269-native-objects.json'),
        'reading_contracts':pin('theory273-reading-library-v1.json'),'default_review_registry':CURRENT['registry'],
        'supplied_native_rules':80,'supplied_native_interfaces':86,'literal_catalogue_objects':54,
        'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39041,'last':39040+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory277-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory277-corpus.json'),'authority':'source-scoped prerequisite and local consequence'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
      {'id':'T276-RESIDUAL-hodge','scope':'actual residual normalization, product-curve quotient and proper graph correspondence','remaining':'residual nonvanishing, full Gysin kernel and projective infinity','evidence':'theory277-hodge.md'},
      {'id':'T276-RESIDUAL-recurrence','scope':'coherent nilpotent jets, primitive-content rationality and derived equivariant maps','remaining':'primitive irreducible arithmetic classification and geometric receiver','evidence':'theory277-solid.md'},
      {'id':'T276-RESIDUAL-spectral','scope':'weighted A2 exact beta/Mellin law, collision resonance and equal-cover separator','remaining':'general arrangements and nonabelian receivers','evidence':'theory277-spectral.md'},
      {'id':'T276-RESIDUAL-search','scope':'prospective unary-canonical reading and actual bounded detector probes','remaining':'native binding and portfolio tradeoffs; no global recall theorem','evidence':'theory277-search-adjudication.md'}]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory277/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory277-publication.json']=json_data({'schema':'Theory277Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'new':overlay['new_counts'],'grammar_added':len(grammar),'coordinates_added':len(coords)},flush=True)

if __name__=='__main__':build()

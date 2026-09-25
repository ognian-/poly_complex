"""Main-owned append-only publication after mathematical and source admission."""
from copy import deepcopy
from hashlib import sha256
from math import comb
import gzip,json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory261_extensions import RULES
from theory261_live_search import CURRENT

PARENT={'atlas':'atlas-deltas/theory260/atlas/manifest-v2.json',
 'grammar':'atlas-deltas/theory260/grammar-manifest-v2.json',
 'coordinates':'theory260-coordinate-delta.json'}
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0','actual named objects and receiver-local hypotheses required',
 'source-role review is not mathematical reproof or generic port binding',
 'finite checks do not replace all-stage or geometric existence hypotheses',
 'retain coefficients, degree, branch, variance, orientation and native realization']

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def seal(v):return {**v,'digest':digest_value(v)}

def specs():
    out=[]
    for r in RULES:
        doc=('theory261-homotopy-roos.md' if 'roos' in r.name else
             'theory261-hodge-reopening.md' if 'unit' in r.name else
             'theory261-character-stabilizers.md' if r.name in ('lattice-stabilizer','stabilizer-equality')
             else 'theory261-cm-cycle-theorem.md')
        out.append({'slug':r.name,'title':r.name.replace('-',' '),
          'inputs':['T261['+x+']' for x in r.inputs],'output':'T261['+r.output+']',
          'evidence':doc,'authority':'main-scoped proof and bounded exact supplied-input implementation',
          'native_api':{'path':'apoly/theory261_extensions.py','rule':r.name,'entrypoint':'engine',
            'requires':'bound named input registry and exact reviewed goal; reviewer and evidence on execute'},
          'debt':'No generic atlas-to-input binding; executor bounds and exact carrier guards remain.'})
    for slug,title,inputs,output,doc,authority,debt in [
      ('cm-all-powers','Rational algebraic cycle span on every CM elliptic power',['E=C/(Z+iZ)','NaturalPowerAndCodimension'],
       'RationalHodgeClassesGeneratedByDivisorProducts','theory261-cm-cycle-theorem.md','main mathematical proof, classical special case',
       'No arbitrary abelian variety, integral Hodge theorem or Chow injectivity.'),
      ('split-trace-kernel','Split-object off-diagonal semiregularity obstruction',['SplitPerfectObject','NonzeroOffDiagonalExt2'],
       'SemiregularityKernelSubspace','theory261-hodge-reopening.md','main block-trace proof; native lower bound84 uses inherited Ext groups',
       'Does not determine nonsplit E11 Atiyah map or its residual21.'),
      ('relative-unit-boundary','Actual relative octic cycle with parameter-unit boundary',['T248RelativeCycleOnSpecifiedCover','InvertibleParameterOnPuncture'],
       'LabelledHigherChowLocalizationBoundary','theory261-hodge-reopening.md','main geometric construction from inherited native relative cycle',
       'Decomposable smooth-fibre boundary, not semistable collision or nonsplit spread.'),
      ('normal-function-separator','Natural hyperelliptic infinity marking has zero normal function',['T248SmoothQuotientCurve','TwoInfinityMarkings'],
       'ZeroPulledBackNormalFunction','theory261-hodge-reopening.md','main canonical-divisor computation',
       'Ambient rank theorem cannot be substituted for pullback rank.'),
      ('general-roos','All-degree corrected countable Roos contraction',['AllStageNormalizedContractions','CochainBondingMaps'],
       'ExplicitDerivedRoosSDR','theory261-general-roos-transfer.md','main algebraic proof and independent nonzero-sFs control',
       'Native completed/solid realization and nonsequential higher coherence remain absent.'),
      ('markman-contract','Source-scoped secant and semiregularity producer',['SourceCompatibleAbelianFamily','CyclicIsogenyDescentData','FullChernHodgeCondition'],
       'SourceScopedSemiregularAbelianObject','theory261-corpus-review.md','source-scoped Markman theorem only',
       'General twisted statement is conjectural; octic comparison is not supplied.'),
      ('mixed-tate-contract','Higher-Chow Strong Property with exact target',['MixedTateVarietyOverNumberField','ComplexEmbedding'],
       'SurjectionToWeightGradedBMHomology','theory261-corpus-review.md','source-scoped general theorem; native open-curve calibration separate',
       'Not all Deligne cohomology, not injectivity, not mixed Tateness of octics.'),
      ('lean-annihilator','Generated-subgroup annihilation kernel',['AdditiveHomomorphism','SameGeneratedSubgroup'],
       'SameAnnihilationCondition','env-lean/EnvLean/Theory261CharacterKernel.lean','Lean kernel verified algebraic statement',
       'No Lean formalization of the geometric all-powers or Roos theorem.')]:
        out.append({'slug':slug,'title':title,'inputs':inputs,'output':output,'evidence':doc,
                    'authority':authority,'native_api':None,'debt':debt})
    return out

def grammar():
    pg=PARENT['grammar'];old=reconstruct_grammar(pg);new=[]
    for s in specs():
        new.append({'id':'P'+str(len(old)+len(new)+1),'name':'Theory261['+s['slug']+']',
          'arity':len(s['inputs']),'input_sorts':s['inputs'],'output_sort':s['output'],
          'guards':GUARDS,'status':s['authority'],'residual':s['debt'],
          'semantic_executable':False,'executor':None,'manual_native_api':s['native_api'],
          'evidence':s['evidence'],'sort_authority':'declared native roles; no automatic binding'})
    raw=''.join(canonical({'ordinal':len(old)+i,'payload':r})+'\n' for i,r in enumerate(new)).encode()
    p='atlas-deltas/theory261/grammar.jsonl';install(p,raw)
    manifest={'format_version':2,'kind':'grammar-delta','parent_manifest':pg,
      'parent_manifest_sha256':file_sha(ROOT/pg),'parent_length':len(old),
      'parent_target_digest':digest_value(old),'delta_path':p,'delta_sha256':sha256(raw).hexdigest(),
      'delta_length':len(new),'target_length':len(old)+len(new),'target_digest':digest_value(old+new)}
    install(CURRENT['grammar'],json_data(manifest));return new

def coordinate(slug,carrier,kind,values,labels,doc,coefficient='Q',authority='main-proved exact'):
    typed={'carrier':carrier,'coefficient':coefficient,'coordinate_type':kind,'values':values,
           'axes':[{'name':'field','labels':labels}]}
    n={'schema':'Theory261Coordinate-v1','id':'coord-t261-'+slug,**typed,'shape':[len(values)],
      'observer':kind,'normalization':'explicit named basis or intrinsic dimensions as stated',
      'symmetry':[],'guards':GUARDS,'authority':authority,
      'provenance':{**pin(doc),'source_sha256':file_sha(ROOT/doc),'extractor':'Theory261 main reviewed coordinate'}}
    n.update(raw_value_hash=digest_value(values),shape_hash=digest_value(n['shape']),
      typed_value_hash=digest_value(typed),semantic_hash=digest_value({'typed':typed,'guards':GUARDS,'authority':authority}))
    return n

def coordinates():
    new=[]
    for n in range(1,5):
        new.append(coordinate('cm-E'+str(n),'E^'+str(n)+', E=C/(Z+iZ)','GradedRationalHodgeDimension',
          [comb(n,p)**2 for p in range(n+1)],[str(p) for p in range(n+1)],'theory261-cm-cycle-theorem.md'))
    new.extend([
      coordinate('split-Ext2','Theory125 split F_alt','SemiregularityKernelLowerBound',
        [300,84],['Ext2_dimension','kernel_lower_bound'],'theory261-hodge-reopening.md'),
      coordinate('central-boundary','Theory248 cover, points (0,i^j), j=0..3','LabelledParameterValuations',
        [1,1,1,1],['a=1','a=i','a=-1','a=-i'],'theory261-hodge-reopening.md','Z'),
      coordinate('dihedral-torsion','Raw versus even character lattice, same raw weights','FiniteResidualOrders',
        [2,1],['raw_lattice','even_lattice'],'theory261-character-stabilizers.md','Z'),
      coordinate('cube-projection','Functions on {0,1}^3 over Q; conditional expectation onto X0','ProjectionRankProfile',
        [8,2,6],['ambient_dimension','projection_rank','complement_rank'],'theory261-coordinate-corrections.md'),
      coordinate('cube-centered','Mean-zero functions on {0,1}^3 over Q','ProjectionRankProfile',
        [7,1,6],['ambient_dimension','projection_rank','complement_rank'],'theory261-coordinate-corrections.md')])
    new[-1]['corrects_prior_coordinate']='coord-t234-cube-response'
    new[-2]['corrects_prior_coordinate']='coord-t234-cube-response'
    # Literal values are preserved in a separate narrower-authority companion.
    rows=[json.loads(s) for s in gzip.decompress((ROOT/'adjudication/theory261/bulk-coordinate-review-v1.jsonl.gz').read_bytes()).splitlines()]
    for row in rows:
        if row['record_id']!='coord-t202-gauss-phase':continue
        old=row['selected_payload'];v=deepcopy(old)
        v.update(id='coord-t261-gauss-phase-approximate',schema='Theory261Coordinate-v1',
          authority='source-scoped numerical approximation, not exact complex coordinate',
          clarifies_prior_coordinate=old['id'],observer='Stored floating Gauss-phase approximations',
          guards=list(old.get('guards',[]))+GUARDS+['finite precision; exact root-of-unity value requires its own symbolic packet'],
          provenance={**pin('theory261-coordinate-corrections.md'),'source_sha256':file_sha(ROOT/'theory261-coordinate-corrections.md'),
            'extractor':'Theory261 authority-narrowing companion'},original_provenance=old['provenance'])
        v['original_hashes']={k:old[k] for k in ('raw_value_hash','shape_hash','typed_value_hash','semantic_hash')}
        typed={k:v[k] for k in ('carrier','coefficient','coordinate_type','values','axes')}
        v.update(raw_value_hash=digest_value(v['values']),shape_hash=digest_value(v['shape']),
          typed_value_hash=digest_value(typed),semantic_hash=digest_value({'typed':typed,'guards':v['guards'],'authority':v['authority']}))
        new.append(v)
    assert len(new)==10
    prior=load(PARENT['coordinates']);raw=''.join(canonical(r)+'\n' for r in new).encode()
    p='theory261-coordinate-delta.jsonl';install(p,raw)
    m=seal({'schema':'Theory261CoordinateDelta-v1','parent_delta':prior['jsonl'],
      'parent_count':prior['target_count'],'new_count':len(new),'target_count':prior['target_count']+len(new),
      'jsonl':p,'jsonl_sha256':sha256(raw).hexdigest(),'records':new,'automatic_promotions':0,'main_adjudicated':True})
    install(CURRENT['coordinates'],json_data(m));return new,m

def build():
    coverage=load('adjudication/theory261/coverage-v1.json')
    assert coverage['combined_reviewed']==139935 and coverage['new_incomplete']==0
    cfg=load('theory261-reviewed-inputs.json')
    assert cfg['main_source_review_complete']
    assert coverage['main_inputs']==pin('theory261-reviewed-inputs.json')
    assert coverage['combined_registry']==pin(CURRENT['registry'])
    for p in [cfg['main_review'],cfg['strict_native_memory_audit'],cfg['rejection_classification']]+cfg['inputs']:
        assert file_sha(ROOT/p['path'])==p['sha256'],p['path']
    for p in cfg['inputs']:
        assert file_sha(ROOT/p['main_review_argument'])==p['argument_sha256']
    assert load('theory261-conditioned-halo.json')['hard_obligations_discharged']==0
    for s in specs():assert (ROOT/s['evidence']).is_file()
    for p in ['theory261.md','theory261-search-findings.md','theory261-main-bulk-review.md',
      'theory261-coordinate-corrections.md','theory261-policy.md','theory261-conditioned-halo.md',
      'halo-deltas/theory261/manifest.json']+[f'work-{n}.md' for n in range(38455,38491)]:
        assert (ROOT/p).is_file(),p
    gr=grammar();coords,cm=coordinates();pa=PARENT['atlas'];old=fast_materialize(pa);new={c:[] for c in COLS}
    def node(slug,title,path,status):
        rid='t261-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory261','carrier':path,
          'receiver':title,'status':status,'fiber':{'carrier':path,'receiver':title,'authority':status,
          'coefficient':'explicit receiver-specific','domain':'named supplied objects',
          'grading':'address rank distinct from cochain degree, geometric dimension and trace rank'}})
        return rid
    center=node('theory','Object-bound discovery and native cycle generation','theory261.md','main scoped synthesis')
    extra=[('search','Object-bound whole-atlas search','theory261-search-findings.md','bounded supplied-input evidence'),
      ('bulk','Fifth disjoint source-role tranche','theory261-main-bulk-review.md','source interpretation, not theorem reproof'),
      ('coordinates','Semantic coordinate corrections','theory261-coordinate-corrections.md','main source adjudication'),
      ('policy','Object-bound trajectory export','theory261-policy.md','readiness evaluated; no training'),
      ('halo','Four-client conditioned halo','theory261-conditioned-halo.md','scoped native progress; hard gates unchanged')]
    entries=specs()+[{'slug':s,'title':t,'evidence':p,'authority':a,'debt':''} for s,t,p,a in extra]
    for s in entries:
        rid=node(s['slug'],s['title'],s['evidence'],s['authority'])
        new['edges'].append({'id':'t261-e-'+s['slug'],'source':rid,'target':center,
          'kind':'adjudicated-component-of','strength':s['authority'],'evidence':s['evidence'],'guards':GUARDS})
        new['proof_routes'].append({'id':'T261-ROUTE-'+s['slug'],'role':'retained-main-argument',
          'status':s['authority'],'carrier':s['evidence'],'receiver':s['title'],'evidence':s['evidence'],'automatic_promotions':0})
        if s['debt']:
            new['residual_signatures'].append({'id':'T261-RESIDUAL-'+s['slug'],'carrier':rid,
              'observer':'native mechanism boundary','kernel':s['debt'],'zero_means':'supply named receiver-local missing data',
              'status':'open','guards':GUARDS})
    for num in range(38455,38491):
        path=f'work-{num}.md';title=(ROOT/path).read_text().splitlines()[0].removeprefix('# ')
        rid=node('work-'+str(num),title,path,'evidence address; authority inherited')
        new['edges'].append({'id':'t261-e-work-'+str(num),'source':rid,'target':center,
          'kind':'work-record-provenance','strength':'address only','evidence':path,'guards':GUARDS})
    for parent,slug in [('t260-graph-tower','general-roos'),('t260-search','search'),
                        ('t248-client-relative','relative-unit-boundary'),('t248-client-semistable','punctured-line-unit'),
                        ('t256-client-octic','split-trace-kernel'),('t260-lean-transfer','lean-annihilator')]:
        new['edges'].append({'id':'t261-parent-'+slug,'source':parent,'target':'t261-'+slug,
          'kind':'guarded-successor-not-equivalence','strength':'main receiver-local comparison',
          'evidence':'theory261.md','guards':GUARDS})
    for name,slugs,doc in [('cycle-stabilizer',['cm-diagonal-weights','lattice-stabilizer','stabilizer-equality'],'theory261-cm-cycle-theorem.md'),
      ('relative-boundary',['relative-unit-boundary','punctured-line-unit','mixed-tate-contract'],'theory261-hodge-reopening.md'),
      ('coherent-transfer',['homotopy-roos-map','graph-roos-split','general-roos'],'theory261-general-roos-transfer.md')]:
        new['higher_cells'].append({'id':'t261-cell-'+name,'rank':2,'name':name,
          'incidence':['t261-e-'+s for s in slugs], 'evidence':doc,'guards':GUARDS,
          'status':'scoped mechanism diagram; source contract is not arbitrary native realization'})
    for c in coords:
        rid=node(c['id'],c['coordinate_type'],CURRENT['coordinates'],c['authority'])
        new['edges'].append({'id':'t261-e-'+c['id'],'source':rid,'target':'t261-coordinates',
          'kind':'typed-coordinate-address','evidence':CURRENT['coordinates'],'guards':c['guards']})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(load(pa)['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory261-object-bound-discovery/v1',parent=pa,work=38490,
      grammar=CURRENT['grammar'],halo='halo-deltas/theory261/manifest.json',
      review_registry={**pin(CURRENT['registry']),'count':139935,'authority':'source roles, not re-proved mathematics'},
      active_search={'entrypoint':'apoly/theory261_live_search.py','class':'AtlasObjectBoundSearch',
        'implementation_freeze':pin('theory261-search-freeze-v2.json'),
        'native_objects':pin('theory261-native-objects.json'),'all_atlas_records_are_composable':False,
        'default_review_registry':CURRENT['registry'],'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cm['jsonl'],'count':cm['target_count'],'parent_count':cm['parent_count']},
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']])
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        n=len(old[c]);raw=''.join(canonical({'collection':c,'ordinal':n+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory261/atlas/{c}.jsonl';install(p,raw)
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':n,'delta_length':len(new[c]),'target_length':n+len(new[c]),'target_collection_digest':digest_value(target[c])}
    am={'format_version':2,'parent_manifest':pa,'parent_manifest_sha256':file_sha(ROOT/pa),
      'parent_semantic_digest':digest_value(old),'collections':collections,'deltas':deltas,
      'top_level_overlay':overlay,'target_semantic_digest':digest_value(target)}
    install(CURRENT['atlas'],json_data(am));assert digest_value(fast_materialize(CURRENT['atlas']))==am['target_semantic_digest']
    install('theory261-publication.json',json_data(seal({'schema':'Theory261Publication-v1',
      **{k:pin(CURRENT[k]) for k in ('atlas','grammar','coordinates')},'automatic_promotions':0,
      'reviewed_source_roles':139935,'new_grammar':len(gr),'new_coordinates':len(coords)})))
    print(overlay['new_counts'])

if __name__=='__main__':build()

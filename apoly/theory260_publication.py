"""Main-owned append-only publication of scoped constructions and review roles."""
from copy import deepcopy
from hashlib import sha256
import gzip,json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory260_planner import RULES
from theory260_search import PARENT,CURRENT

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0','actual supplied inputs and receiver-local checks required',
 'source-role coverage is not theorem reproof or record-to-port binding',
 'finite Set and rational algebra do not supply derived enriched or geometric realization',
 'retain alternative proof paths, negative controls, coefficients, variance and bounds']
def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def seal(v):return {**v,'digest':digest_value(v)}

def refine_axis(record, refinement):
    """Clarify an existing axis or append its explicitly reviewed missing axis."""
    axis=refinement['axis'];labels=refinement['reviewed_labels']
    if axis!=1 or len(labels)!=2 or not all(isinstance(row,list) and len(row)==2 for row in record['values']):
        raise ValueError('this clarification requires the reviewed two-field row shape')
    if axis==len(record['axes']):record['axes'].append({'name':'field','labels':list(labels)})
    elif axis<len(record['axes']):record['axes'][axis]['labels']=list(labels)
    else:raise ValueError('cannot invent intervening coordinate axes')

def verify():
    cfg=load('theory260-reviewed-inputs.json');cov=load('adjudication/theory260/coverage-v1.json')
    assert cfg['main_source_review_complete'] is True and cov['combined_reviewed']==111948
    assert cov['new_incomplete']==0 and cov['main_inputs']['sha256']==file_sha(ROOT/'theory260-reviewed-inputs.json')
    for p in [cfg['main_review'],cfg['strict_native_memory_audit']]+cfg['inputs']:
        assert file_sha(ROOT/p['path'])==p['sha256']
    for p in cfg['inputs']:assert file_sha(ROOT/p['main_review_argument'])==p['argument_sha256']
    assert cov['combined_registry']==pin(CURRENT['registry'])
    assert load('theory260-conditioned-halo.json')['hard_obligations_discharged']==0

def specs():
    rows=[]
    for r in RULES:
        evidence=('theory260-arrow-reflection-theorem.md' if 'reflect' in r.name or r.name=='reindexed-homology'
          else 'theory260-receiver-mathematics.md' if r.name in ('filtered-associated-graded','implicit-polynomial-jet',
                  'formal-derivative','multiplicative-descent','graded-equation')
          else 'theory260-equipment-mathematics.md' if r.name in ('poset-quotient-functor','action-category',
                  'category-to-point','finality','companion','coend-composition','representability','preservation-profile')
          else 'theory260-search-findings.md')
        rows.append({'slug':r.name,'title':r.name.replace('-',' '),'inputs':['T260['+x+']' for x in r.inputs],
          'output':'T260['+r.output+']','evidence':evidence,
          'authority':'main-proved finite supplied-input mechanism with exact implementation; not Lean unless separately identified',
          'guards':['the bounded program validates all intermediate payloads','actual source/target objects must match',
                    'negative, rejected and budget-stopped outcomes have distinct scopes'],
          'native_api':{'path':'apoly/theory260_planner.py','entrypoint':'execute','primitive_rule':r.name,
            'invocation':'execute(validated_plan, candidate_id, reviewer=..., evidence=..., checker_budget=...)',
            'requires':'plan generated from explicit reviewed input objects; no arbitrary derived input certificates'},
          'debt':'No generic atlas binding; only the frozen rule library participates in constructor composition.'})
    for name,title,inputs,output,guard in [
      ('filtered-map-composition','Functorial associated-graded maps',['ComposableFilteredQMaps'],'ExactGradedCompositionWitness','same middle filtered presentation'),
      ('formal-jet-substitution','Zero-constant reparameterization of formal jets',['SimpleRootPolynomial','ZeroConstantSeries'],'ComposedFormalJet','finite truncation; no analytic continuation'),
      ('multiplicative-product','Multiplication of graph holonomy coordinates',['TwoQStarGraphCocycles'],'ProductHolonomyCoordinates','same graph, oriented incidences and deterministic forest'),
      ('graph-cochain-transfer','Coefficient-natural graph-map transfer with naturality defects',['TwoFiniteGraphs','IntegralCochainMap'],'TransferredMapHomotopyAndCompatibilityDefects','integral map checked; not an inferred graph morphism')]:
        kind={'filtered-map-composition':'filtered_map_composition','formal-jet-substitution':'formal_jet_reparameterization',
          'multiplicative-product':'multiplicative_cocycle_product','graph-cochain-transfer':'graph_cochain_transfer'}[name]
        rows.append({'slug':name,'title':title,'inputs':inputs,'output':output,'guards':[guard],
          'evidence':'theory260-receiver-mathematics.md','authority':'main-proved finite receiver, exact Python checks',
          'native_api':{'path':'apoly/theory260_receivers.py','entrypoint':'construct','kind':kind},
          'debt':'Actual supplied input packet required; not automatically lowered from global atlas records.'})
    for name,title,inputs,output,doc,authority,guard,debt in [
      ('graph-tower','Graph-changing tower with a compatible integral SDR',['TowerOfGraphCochainMaps','AllBondingsCommuteWithI_P_S'],
       'OrdinaryAndRoosDerivedLimitSplit','theory260-receiver-mathematics.md','main mathematical proof with source-authorized countable Roos model',
       'compatibility for every bonding map; countable Ab model; not merely finite prefix','Homotopy-coherent nonsplit towers and completed solid realization remain open.'),
      ('arrow-equivalence','Natural double-cone comparisons for elementary A2 reflection',['CochainArrow','ObjectwiseQuasiIsomorphismLocalization'],
       'DerivedArrowEquivalence','theory260-arrow-reflection-theorem.md','main mathematical proof; native bounded Q instances',
       'objectwise localization, not a strict inverse in the ordinary arrow category','General admissible-cut chain-valued functors need branching and overlap coherence.'),
      ('multirepresentable-cut','Separated cut incidence is a coproduct of representables',['FinitePosetIdealFilterCut','UniqueMinimalPredecessor'],
       'FiniteFamilyRepresentabilityWitness','theory260-multirepresentable-cut.md','main elementary mathematical proof and exact branching pilot',
       'positive row is covariant B; variance conversion to Bop explicit','Native general family representation and coherence executor not yet supplied.'),
      ('enriched-comparison','Source-scoped weak enriched comparison theory',['MonoidalModelCategory','ProjectiveDiagramModels','LocallyFibrantCofibrantCategories'],
       'SourceScopedQuillenEquipmentContract','theory260-corpus-review.md','source-scoped only',
       'derived representability and replacements; Theorem A additionally terminal unit','No global atlas equipment, enriched replacements, or chain-complex terminal-unit shortcut.'),
      ('oplax-guard','Oplax reflector retains a noninvertible unit',['FilteredIndex','ColimitPreservingContravariantDiagram'],
       'SourceScopedOplaxReflector','theory260-corpus-review.md','source-scoped only',
       'stage colimits exist and transitions preserve them; correct variance','No general infinity-categorical section executor or native completed comparison.'),
      ('lean-transfer','Universal algebraic transfer composition and homotopy invariance',['RingContractionIdentity','CycleAndAnnihilationEquations'],
       'TransferCompositionAndHomotopyInvariance','env-lean/EnvLean/Theory260TransferComposition.lean','Lean kernel verified noncommutative-ring identities',
       'formalization assumes contraction equations; does not construct them','No formalization of general spectral, derived-category or geometric theorems.')]:
        rows.append({'slug':name,'title':title,'inputs':inputs,'output':output,'evidence':doc,
          'authority':authority,'guards':[guard],'native_api':None,'debt':debt})
    return rows

def grammar():
    pg=PARENT['grammar'];parent=reconstruct_grammar(pg);new=[]
    for s in specs():
        new.append({'id':f'P{len(parent)+len(new)+1}','name':'Theory260['+s['slug']+']',
          'arity':len(s['inputs']),'input_sorts':s['inputs'],'output_sort':s['output'],
          'guards':GUARDS+s['guards'],'status':s['authority'],'residual':s['debt'],
          'semantic_executable':False,'executor':None,'evidence':s['evidence'],
          'manual_native_api':s['native_api'],'sort_authority':'declared receiver roles; explicit checked-input programs only'})
    assert len({r['id'] for r in parent+new})==len(parent)+len(new)
    raw=''.join(canonical({'ordinal':len(parent)+i,'payload':r})+'\n' for i,r in enumerate(new)).encode()
    m={'format_version':2,'kind':'grammar-delta','parent_manifest':pg,'parent_manifest_sha256':file_sha(ROOT/pg),
      'parent_length':len(parent),'parent_target_digest':digest_value(parent),'delta_path':'atlas-deltas/theory260/grammar.jsonl',
      'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(new),'target_length':len(parent)+len(new),'target_digest':digest_value(parent+new)}
    install(m['delta_path'],raw);install(CURRENT['grammar'],json_data(m));return new

def coordinates():
    path='adjudication/theory260/bulk-coordinate-review-v1.jsonl.gz'
    rows=[json.loads(x) for x in gzip.decompress((ROOT/path).read_bytes()).splitlines()];out=[]
    for r in rows:
        if not r['advisory_refinements']:continue
        old=r['selected_payload'];n=deepcopy(old)
        n.update(id='coord-t260-'+old['id'].removeprefix('coord-'),schema='Theory260Coordinate-v1',
          clarifies_prior_coordinate=old['id'],observer=r['reviewed_claim'],
          review_argument=pin('theory260-main-bulk-review.md'),original_provenance=old['provenance'],
          source_review_ledger=pin(path),support_sources=deepcopy(r['support_sources']),
          admitted_refinements=r['advisory_refinements'])
        for f in r['advisory_refinements']:
            if f['kind']=='axis-refinement':refine_axis(n,f)
        n['guards']=list(n.get('guards',[]))+GUARDS+r['retained_debt']
        n['provenance']={**pin('theory260-main-bulk-review.md'),'source_sha256':file_sha(ROOT/'theory260-main-bulk-review.md'),
          'extractor':'Theory260-main-source-role-clarification'}
        typed={k:n[k] for k in ('carrier','coefficient','coordinate_type','values','axes')}
        n.update(raw_value_hash=digest_value(n['values']),shape_hash=digest_value(n['shape']),
          typed_value_hash=digest_value(typed),semantic_hash=digest_value({'typed':typed,'guards':n['guards'],'authority':n['authority']}))
        assert n['values']==old['values'] and n['authority']==old['authority'];out.append(n)
    assert len(out)==7
    previous=load(PARENT['coordinates']);raw=''.join(canonical(r)+'\n' for r in out).encode()
    m=seal({'schema':'Theory260-coordinate-delta-v1','parent_count':previous['target_count'],
      'parent_delta':previous['jsonl'],'new_count':len(out),'target_count':previous['target_count']+len(out),
      'jsonl':'theory260-coordinate-delta.jsonl','jsonl_sha256':sha256(raw).hexdigest(),
      'records':out,'automatic_promotions':0,'main_adjudicated':True})
    install(m['jsonl'],raw);install(CURRENT['coordinates'],json_data(m));return out,m

def build():
    verify();gr=grammar();coords,cm=coordinates();pa=PARENT['atlas'];parent=fast_materialize(pa);new={c:[] for c in COLS}
    def node(slug,title,path,status):
        rid='t260-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory260','carrier':path,'receiver':title,
          'status':status,'fiber':{'carrier':path,'receiver':title,'authority':status,'coefficient':'explicit receiver-specific',
            'domain':'supplied finite inputs or separately guarded theorem hypotheses',
            'grading':'address rank is not cochain degree, real trace rank or geometric dimension'}})
        return rid
    centre=node('theory','Composable receivers and comparison-aware folds','theory260.md','main-scoped-synthesis')
    extra=[('bulk','Fourth disjoint source-role tranche','theory260-main-bulk-review.md','source-role-not-theorem-reproof'),
      ('coordinates','Seven append-only coordinate clarifications','theory260-bulk-coordinates.md','source-role-refinement'),
      ('search','Whole-atlas retrieval plus explicit bounded constructive programs','theory260-search-findings.md','bounded heldout evaluation and actual executions'),
      ('policy','Verifier-constrained program trajectories','theory260-policy.md','readiness evaluation, no model training'),
      ('halo','Fresh blind and conditioned four-client halo','theory260-conditioned-halo.md','advisory interface stress, no hard discharge')]
    entries=specs()+[{'slug':s,'title':t,'evidence':p,'authority':a,'guards':[]} for s,t,p,a in extra]
    for s in entries:
        rid=node(s['slug'],s['title'],s['evidence'],s['authority'])
        new['edges'].append({'id':'t260-e-'+s['slug'],'source':rid,'target':centre,'kind':'adjudicated-component-of',
          'strength':s['authority'],'evidence':s['evidence'],'guards':GUARDS+s['guards']})
        new['proof_routes'].append({'id':'T260-ROUTE-'+s['slug'],'role':'retained-main-argument','status':s['authority'],
          'carrier':s['evidence'],'receiver':s['title'],'evidence':s['evidence'],'automatic_promotions':0})
    for work in range(38431,38455):
        path=f'work-{work}.md';title=(ROOT/path).read_text().splitlines()[0].removeprefix('# ')
        rid=node('work-'+str(work),title,path,'campaign evidence address; authority inherited from linked argument')
        new['edges'].append({'id':'t260-e-work-'+str(work),'source':rid,'target':centre,
          'kind':'work-record-provenance','strength':'evidence address, not a mathematical comparison',
          'evidence':path,'guards':GUARDS})
    for old,newslug in [('t259-graph-tower','graph-tower'),('t259-cut-mutation','arrow-equivalence'),
      ('t259-cut-mutation','multirepresentable-cut'),('t259-question-routing','search'),
      ('t147-result-33','coend-composition'),('t147-result-42','preservation-profile')]:
        new['edges'].append({'id':'t260-e-parent-'+newslug,'source':old,'target':'t260-'+newslug,
          'kind':'guarded-successor-not-retrospective-equivalence','strength':'main-receiver-local',
          'evidence':'theory260.md','guards':GUARDS})
    for name,slugs,doc in [
      ('graded-fibre',['filtered-associated-graded','graded-equation','rational-affine-fibre'],'theory260-receiver-mathematics.md'),
      ('fold-comparison',['incidence-restriction','poset-quotient-functor','finality','preservation-profile'],'theory260-equipment-mathematics.md'),
      ('reflected-homology',['arrow-reflection','reflected-target-chain','reindexed-homology'],'theory260-arrow-reflection-theorem.md'),
      ('transfer-and-tower',['graph-cochain-transfer','graph-tower','lean-transfer'],'theory260-receiver-mathematics.md')]:
        new['higher_cells'].append({'id':'t260-cell-'+name,'rank':2,'name':name.replace('-',' '),
          'incidence':['t260-e-'+s for s in slugs],'status':'proved scoped composition; actual inputs still required',
          'evidence':doc,'guards':GUARDS})
    debts=[('bulk','167897 historical source roles remain; constructor binding and mathematical reproof are separate denominators.'),
      ('search','Automatic prose-to-mathematical-payload translation and general atlas-record-to-port bindings remain absent.'),
      ('search','Bounded rule enumeration, goal competition and portfolio cap can hide a useful route; no global completeness claim.'),
      ('multirepresentable-cut','Finite families, variance-aware overlap coherence and native general cut transport beyond A2.'),
      ('graph-tower','Homotopy-coherent rather than strict compatible towers; completed solid/perfectoid realization.'),
      ('coend-composition','General noninvertible transformations, mates, adjunction units/counits and equipment square executor.'),
      ('finality','More nerve contraction/obstruction certificates beyond terminal object and disconnectedness.'),
      ('enriched-comparison','Actual model-category replacements and derived representability, not a finite-Set proxy.'),
      ('policy','Independent whole-lineage trajectories and equal-budget evidence before training or reinforcement learning.')]
    for i,(slug,debt) in enumerate(debts,1):
        new['residual_signatures'].append({'id':f'T260-RESIDUAL-{i:02d}','carrier':'t260-'+slug,'observer':'named missing mechanism',
          'kernel':debt,'zero_means':'supply a matching native construction and receiver-local argument','status':'open','guards':GUARDS})
    for c in COLS:assert len({r['id'] for r in parent[c]+new[c]})==len(parent[c])+len(new[c])
    ids={r['id'] for r in parent['nodes']+new['nodes']};assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    overlay=deepcopy(load(pa)['top_level_overlay']);overlay.update(identifier='Coh_poly/Theory260-composable-receivers/v1',
      parent=pa,work=38454,grammar=CURRENT['grammar'],halo='halo-deltas/theory260/manifest.json',
      review_registry={**pin(CURRENT['registry']),'count':111948,'authority':'source-role review; mathematics separately scoped'},
      active_search={'entrypoint':'apoly/theory260_live_search.py','class':'AtlasConstructiveLiveSearch',
        'implementation_freeze':pin('adjudication/theory260/implementation-freeze-v2.json'),
        'postheldout_live_hardening':pin('apoly/theory260_live_search.py'),
        'default_review_registry':CURRENT['registry'],'heldout_used_parent_registry':True,
        'constructor_rule_count':len(RULES),'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cm['jsonl'],'count':cm['target_count'],'parent_count':cm['parent_count']},
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(parent[c])+len(new[c]) for c in COLS},
      global_frontiers=list(parent.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']])
    target={**overlay,**{c:parent[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        n=len(parent[c]);raw=''.join(canonical({'collection':c,'ordinal':n+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        path=f'atlas-deltas/theory260/atlas/{c}.jsonl';install(path,raw)
        deltas[c]={'path':path,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':n,'delta_length':len(new[c]),'target_length':n+len(new[c]),'target_collection_digest':digest_value(target[c])}
    am={'format_version':2,'parent_manifest':pa,'parent_manifest_sha256':file_sha(ROOT/pa),'parent_semantic_digest':digest_value(parent),
      'collections':collections,'deltas':deltas,'top_level_overlay':overlay,'target_semantic_digest':digest_value(target)}
    install(CURRENT['atlas'],json_data(am));assert digest_value(fast_materialize(CURRENT['atlas']))==am['target_semantic_digest']
    install('theory260-publication.json',json_data(seal({'schema':'Theory260CurrentPublication-v1',
      **{k:pin(CURRENT[k]) for k in ('atlas','grammar','coordinates')},'automatic_promotions':0,
      'scope':'main-reviewed finite constructors, exact comparison proofs and source-role registry; no hard benchmark discharge'})))
    print({'atlas':overlay['new_counts'],'grammar':len(gr),'coordinates':len(coords),'reviewed':111948})

if __name__=='__main__':build()

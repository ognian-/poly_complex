"""Main-owned append-only receiver, review, coordinate and corpus publication."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory259_routing import FORMS

PA='atlas-deltas/theory258/atlas/manifest-v2.json'
PG='atlas-deltas/theory258/grammar-manifest-v2.json'
PC='theory258-coordinate-delta-v2.json'
REG='adjudication/theory259/operational-records-v1.jsonl.gz'
OUT_ATLAS='atlas-deltas/theory259/atlas/manifest.json'
OUT_GRAMMAR='atlas-deltas/theory259/grammar-manifest-v2.json'
OUT_COORD='theory259-coordinate-delta.json'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0','actual receiver-local data and guards required',
 'source-role review is not mathematical reproof','heuristic contact is not entailment or port binding',
 'finite algebra does not supply geometric or completed realization','retain alternative proof routes']
def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def seal(d):return {**d,'digest':digest_value(d)}

def verify_main_inputs():
    cfg=load('theory259-reviewed-inputs.json');cov=load('adjudication/theory259/coverage-v1.json')
    assert cov['main_inputs']['sha256']==file_sha(ROOT/'theory259-reviewed-inputs.json')
    assert cfg['main_source_review_complete'] is True
    for key in ('main_review','strict_native_memory_audit'):
        p=cfg[key];assert file_sha(ROOT/p['path'])==p['sha256']
    for p in cfg['inputs']:
        assert file_sha(ROOT/p['path'])==p['sha256']
        assert file_sha(ROOT/p['main_review_argument'])==p['argument_sha256']

def specs():
    rows=[]
    for kind,form in FORMS.items():
        incidence=kind in ('incidence_fold','partial_trace_chains','monic_graph_dpo')
        rows.append({'slug':kind,'title':form[1],'inputs':['Supplied['+kind+':'+s+']' for s in form[2]],
          'input_fields':form[2],'output':'Outcome['+kind+':checked-result-or-explicit-failure]',
          'guards':form[3],'evidence':'theory259-incidence.md' if incidence else 'theory259-receivers.md',
          'status':'proved-finite-supplied-input-mechanism-not-Lean-formalized',
          'api':{'path':'apoly/theory259_incidence.py' if incidence else 'apoly/theory259_receivers.py',
                 'entrypoint':'construct','kind':kind,'invocation':'construct(kind, payload)',
                 'result_statuses':['constructed','rejected']+
                   (['obstructed'] if kind in ('rational_affine_fibre','integral_affine_lift','incidence_fold','partial_trace_chains','monic_graph_dpo') else [])+
                   (['dependency-unavailable'] if kind=='integral_affine_lift' else [])+
                   (['budget-stop'] if kind=='partial_trace_chains' else []),
                 'failure_semantics':'rejected, budget-stop and dependency-unavailable do not prove mathematical nonexistence'},
          'debt':'no generic atlas-record-to-input binding; supplied-input checker enforces finite guards and resource bounds'})
    rows.extend([
      {'slug':'graph-tower','title':'Coefficient-natural graph contraction and ordinary/derived tower split',
       'inputs':['FixedFiniteGraph','ChosenIntegralForest','CountableAbelianCoefficientTower'],
       'output':'OrdinaryLimitComparisonAndDerivedLimOneResidual',
       'guards':['fixed finite graph','untwisted ordinary cochains','bonding induced by coefficient homomorphisms',
                 'one forest used at all stages','countable Ab Roos model','not arbitrary chain-map towers or solid completion'],
       'evidence':'theory259-graph-limit-theorem.md','status':'main-proved-with-source-authorized-derived-model-not-Lean',
       'api':None,'debt':'arbitrary diagram bonding, graph equivariance and completed realization are separate inputs'},
      {'slug':'cut-mutation','title':'Admissible finite-poset cut mutation and derived-diagram request',
       'inputs':['FinitePosetIdealFilterPartition','MinimalAttachmentSeparation','AllArrowCompatibility'],
       'output':'MutatedPosetAndGuardedDerivedDiagramComparisonRequest',
       'guards':['upper and lower separation','compatibility along every A-arrow','labelled partition retained',
                 'derived equivalence source-scoped; no native comparison functor constructed'],
       'evidence':'theory259-corpus-integration.md','status':'source-scoped-interface-with-exact-finite-pilot',
       'api':None,'debt':'actual chain-valued diagram functor and inverse natural comparison'},
      {'slug':'oplax-reflector','title':'Oplax-to-limit reflector with noninvertible unit',
       'inputs':['FilteredIndex','ContravariantCategoryDiagram','ExistingAndPreservedIndexColimits'],
       'output':'SourceScopedReflectorRequestWithUnitResidual',
       'guards':['correct variance','specified colimits exist and transition functors preserve them',
                 'unit is not automatically an equivalence','infinity-categorical theorem source-scoped'],
       'evidence':'theory259-corpus-integration.md','status':'source-scoped-interface-with-exact-arrow-pilot',
       'api':None,'debt':'native receiver, coherent comparison maps and colimit preservation'},
      {'slug':'question-routing','title':'Four-card source and receiver portfolio with manual translation',
       'inputs':['Question','PinnedGlobalAtlas','ReviewedRoleRegistry','SuppliedReceiverData'],
       'output':'AlternativePlansAndOptionalBoundedNativeProbe',
       'guards':['four cards total','one probe per question and arm','manual interpretation is separate',
                 'held-out measured on prior registry; current larger live registry not independently tested'],
       'evidence':'theory259-search-findings.md','status':'bounded-source-reviewed-search-evaluation',
       'api':None,'debt':'structural language translation, native-role coverage and portfolio regression remain open'}])
    return rows

def grammar():
    parent=reconstruct_grammar(PG);new=[]
    for s in specs():
        new.append({'id':f'P{len(parent)+len(new)+1}','name':'Theory259['+s['slug']+']',
          'arity':len(s['inputs']),'input_sorts':s['inputs'],'output_sort':s['output'],
          'guards':GUARDS+s['guards'],'status':s['status'],'residual':s['debt'],
          'semantic_executable':False,'executor':None,'evidence':s['evidence'],
          'manual_native_api':s['api'],'native_input_fields':s.get('input_fields'),
          'sort_authority':'named supplied-payload roles, not automatically verified atlas bindings'})
    assert len(new)==14 and len({r['id'] for r in parent+new})==len(parent)+len(new)
    raw=''.join(canonical({'ordinal':len(parent)+i,'payload':r})+'\n' for i,r in enumerate(new)).encode()
    m={'format_version':2,'kind':'grammar-delta','parent_manifest':PG,'parent_manifest_sha256':file_sha(ROOT/PG),
       'parent_length':len(parent),'parent_target_digest':digest_value(parent),'delta_path':'atlas-deltas/theory259/grammar-v2.jsonl',
       'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(new),'target_length':len(parent)+len(new),'target_digest':digest_value(parent+new)}
    install(m['delta_path'],raw);install(OUT_GRAMMAR,json_data(m));return new

def coordinates():
    verify_main_inputs()
    reviews=[json.loads(x) for x in (ROOT/'adjudication/theory259/coordinate-review-v1.jsonl').read_text().splitlines()]
    out=[]
    for r in reviews:
        if not r['advisory_refinements']:continue
        old=r['coordinate_contract'];n=deepcopy(old)
        n.update(id='coord-t259-'+old['id'].removeprefix('coord-'),schema='Theory259Coordinate-v1',
          clarifies_prior_coordinate=old['id'],review_argument=pin('theory259-coordinate-review.md'),
          original_provenance=old['provenance'],support_sources=deepcopy(r['support_sources']),
          admitted_refinements=r['advisory_refinements'],
          source_review_ledger=pin('adjudication/theory259/coordinate-review-v1.jsonl'))
        n['observer']=r['reviewed_claim']
        if old['id']=='coord-t200-cyclic-cdf-n8':
            n['authority']='floating-computational-observer; no certified continuum error bound'
            n['normalization']='401-point CDF grid; five heat times; floating normalized logarithm'
        elif old['id']=='coord-rdic-forman-d4':n['axes'][1]['labels']=['curvature','multiplicity']
        elif old['id']=='coord-t235-syndrome-entropy':n['axes'][0]['labels'][2]='hidden-increment-count'
        n['guards']=list(n.get('guards',[]))+GUARDS+r['retained_debt']
        n['provenance']={**pin('theory259-coordinate-review.md'),'source_sha256':file_sha(ROOT/'theory259-coordinate-review.md'),
                         'extractor':'Theory259-main-individual-coordinate-adjudication'}
        typed={k:n[k] for k in ('carrier','coefficient','coordinate_type','values','axes')}
        n.update(raw_value_hash=digest_value(n['values']),shape_hash=digest_value(n['shape']),
          typed_value_hash=digest_value(typed),semantic_hash=digest_value({'typed':typed,'guards':n['guards'],'authority':n['authority']}))
        assert n['values']==old['values'];out.append(n)
    assert len(out)==7
    raw=''.join(canonical(r)+'\n' for r in out).encode()
    m=seal({'schema':'Theory259-coordinate-delta-v1','parent_count':load(PC)['target_count'],
      'parent_delta':load(PC)['jsonl'],'new_count':7,'target_count':load(PC)['target_count']+7,
      'jsonl':'theory259-coordinate-delta.jsonl','jsonl_sha256':sha256(raw).hexdigest(),'records':out,
      'automatic_promotions':0,'main_adjudicated':True})
    install(m['jsonl'],raw);install(OUT_COORD,json_data(m));return out,m

def build():
    verify_main_inputs()
    coverage=load('adjudication/theory259/coverage-v1.json')
    assert coverage['combined_reviewed']==83961 and coverage['new_incomplete']==0
    assert coverage['combined_registry']['sha256']==file_sha(ROOT/REG)
    gr=grammar();coords,cm=coordinates();parent=fast_materialize(PA);new={c:[] for c in COLS}
    def node(slug,title,path,authority):
        rid='t259-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory259','carrier':path,'receiver':title,
          'status':authority,'fiber':{'carrier':path,'receiver':title,'authority':authority,
          'coefficient':'receiver-specific','domain':'explicit supplied inputs','grading':'chain degree distinct from observer and address rank'}})
        return rid
    centre=node('theory','Receiver-complete global question routing and incidence folds','theory259.md','main-scoped-synthesis')
    for s in specs()+[
      {'slug':'bulk','title':'Third disjoint source-role tranche','evidence':'theory259-main-bulk-review.md','status':'source-role-not-proof'},
      {'slug':'coordinates','title':'Seven append-only numerical-coordinate refinements','evidence':'theory259-coordinate-review.md','status':'source-role-refinement'},
      {'slug':'policy','title':'Family-grouped actual constructor trajectories','evidence':'theory259-policy.md','status':'readiness-evaluation-no-training'}]:
        rid=node(s['slug'],s['title'],s['evidence'],s['status'])
        new['edges'].append({'id':'t259-e-'+s['slug'],'source':rid,'target':centre,'kind':'adjudicated-component-of',
          'strength':s['status'],'evidence':s['evidence'],'guards':GUARDS+s.get('guards',[])})
        new['proof_routes'].append({'id':'T259-ROUTE-'+s['slug'],'role':'retained-main-argument','status':s['status'],
          'evidence':s['evidence'],'carrier':s['evidence'],'receiver':s['title'],'automatic_promotions':0})
    for old,slug in [('theory','theory'),('corpus','incidence_fold'),('corpus','partial_trace_chains'),
                     ('corpus','monic_graph_dpo'),('constructors','graph-tower'),('search','question-routing')]:
        new['edges'].append({'id':'t259-e-parent-'+slug,'source':'t258-'+old,'target':'t259-'+slug,
          'kind':'guarded-successor-argument','strength':'mathematical-scope-preserved-not-automatic-map',
          'evidence':'theory259.md','guards':GUARDS})
    new['higher_cells'].append({'id':'t259-cell-graph-limit','rank':2,
      'name':'coefficient-natural forest, signed totalization and derived-limit residual',
      'incidence':['t259-e-graph_modular_homology','t259-e-signed_bicomplex_totalization','t259-e-graph-tower'],
      'status':'proved scoped relationship; not a native filler for arbitrary completion',
      'evidence':'theory259-graph-limit-theorem.md'})
    debts=[('question-routing','Parse actual maps, signs, coefficient categories and obligations rather than lexical cue groups'),
      ('question-routing','Prevent loss of an applicable older constructor at the four-card cap; preserve fallback alternatives'),
      ('bulk','195884 historical roles remain; source-role completion is not proof recertification or executable binding'),
      ('graph-tower','Graph-changing or arbitrary cochain bonding; solid and perfectoid realization; noncanonical equivariance'),
      ('cut-mutation','Explicit chain-valued diagram equivalence and comparison maps'),
      ('oplax-reflector','Actual native colimit-preserving diagram and unit equivalence criterion'),
      ('monic_graph_dpo','General hypergraph/Frobenius interface beyond the implemented monic graph subcase'),
      ('policy','Independent whole-lineage data and hostile-null coverage before learned ranking or RL')]
    for i,(slug,debt) in enumerate(debts,1):
        new['residual_signatures'].append({'id':f'T259-RESIDUAL-{i:02d}','carrier':'t259-'+slug,
          'observer':'named missing mechanism','kernel':debt,'zero_means':'supply a scoped construction and receiver-local proof',
          'status':'open','guards':GUARDS})
    for c in COLS:assert len({r['id'] for r in parent[c]+new[c]})==len(parent[c])+len(new[c])
    ids={r['id'] for r in parent['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    overlay=deepcopy(load(PA)['top_level_overlay']);overlay.update(identifier='Coh_poly/Theory259-receiver-routing/v1',
      parent=PA,work=38430,grammar=OUT_GRAMMAR,halo='halo-deltas/theory259/manifest.json',
      review_registry={**pin(REG),'count':83961,'authority':'source-role review; fresh mathematics separately scoped'},
      active_search={'entrypoint':'apoly/theory259_live_search.py','frozen_evaluation_entrypoint':'apoly/theory259_routing.py',
        'implementation_freeze':pin('adjudication/theory259/implementation-freeze-v1.json'),'default_review_registry':REG,
        'heldout_used_parent_registry':True,'automatic_promotions':0},
      coordinate_registry={'metadata':OUT_COORD,'delta':cm['jsonl'],'count':cm['target_count'],'parent_count':cm['parent_count']},
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(parent[c])+len(new[c]) for c in COLS},
      global_frontiers=list(parent.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']])
    target={**overlay,**{c:parent[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        n=len(parent[c]);raw=''.join(canonical({'collection':c,'ordinal':n+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        path=f'atlas-deltas/theory259/atlas/{c}.jsonl';install(path,raw)
        deltas[c]={'path':path,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':n,'delta_length':len(new[c]),'target_length':n+len(new[c]),'target_collection_digest':digest_value(target[c])}
    am={'format_version':2,'parent_manifest':PA,'parent_manifest_sha256':file_sha(ROOT/PA),'parent_semantic_digest':digest_value(parent),
      'collections':collections,'deltas':deltas,'top_level_overlay':overlay,'target_semantic_digest':digest_value(target)}
    install(OUT_ATLAS,json_data(am));assert digest_value(fast_materialize(OUT_ATLAS))==am['target_semantic_digest']
    install('theory259-publication.json',json_data(seal({'schema':'Theory259CurrentPublication-v1','atlas':pin(OUT_ATLAS),
      'grammar':pin(OUT_GRAMMAR),'coordinates':pin(OUT_COORD),'automatic_promotions':0,
      'scope':'append-only main-reviewed finite mechanisms and source-role registry; no benchmark discharge'})))
    print({'atlas':overlay['new_counts'],'grammar':len(gr),'coordinates':len(coords),'reviewed':83961})

if __name__=='__main__':build()

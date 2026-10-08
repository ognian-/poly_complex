"""Main-integrated append-only mathematics, constructors and reviewed layers."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory258_lowering import NATIVE_FORMS

PA='atlas-deltas/theory257/atlas/manifest.json'
PG='atlas-deltas/theory257/grammar-manifest.json'
PC='theory257-coordinate-delta.json'
REG='adjudication/theory258/operational-records-v1.jsonl.gz'
OUT_ATLAS='atlas-deltas/theory258/atlas/manifest-v2.json'
OUT_GRAMMAR='atlas-deltas/theory258/grammar-manifest-v2.json'
OUT_COORD='theory258-coordinate-delta-v2.json'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0','all actual coinputs and receiver-local guards required',
 'source-role interpretation is not a theorem proof','Q scalar extension may lose integral torsion',
 'finite constructors do not supply geometric or completed realization','retain alternative derivations and source authority']
def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def seal(d):return {**d,'digest':digest_value(d)}

def contract_metadata(slug,kind):
    """Expose exact mathematical obligations, not generic advisory boilerplate."""
    if kind in NATIVE_FORMS:
        return {'guards':GUARDS+NATIVE_FORMS[kind]['guards'],
          'status':'main-reviewed-supplied-input-finite-mechanism',
          'residual':'generic atlas-to-port binding absent; explicit supplied-input API enforces its native guards'}
    if kind=='rational_fold_retraction':
        return {'guards':GUARDS+NATIVE_FORMS['signed_chain_fold']['guards']+
          ['bounded finite complexes','rationalize the actual integral kernel',
           'acyclic rational kernel required for corrected section; otherwise return kernel homology obstruction'],
          'status':'main-reviewed-supplied-input-finite-composite',
          'residual':'manual signed-occurrence input API only; integral torsion and equivariance not automatically preserved'}
    required={
      'question-interpretation':['source-pinned technique library','alternative interpretations unproved','no unprovided guard discharge'],
      'ordinary-tower':['fixed finite graph with specified cochain convention','specified surjective coefficient reductions',
                        'ordinary cohomology only; no completed-solid comparison'],
      'derived-limit-obstruction':['specified bonding maps and coefficient category','compatible infinite family required',
                                  'finite truncation solvability is not inverse-limit solvability'],
      'block-incidence':['finite poset','partition into nonempty blocks','constant downset count from every source block on each target block',
                          'integer incidence matrices; no averaging or additional block-order assumption'],
      'DPO-interface':['actual rule span and boundary embeddings','matching and pushout complement existence',
                       'specified free symmetric monoidal/SCFA interpretation for the cited equivalence'],
      'trace-action-chains':['actual partial trace-monoid action','independence relations',
                             'equal partial-action domains as well as endpoints','fixed chain signs and coefficients'],
      'generalization-fragment':['specified typed term fragment','admissible substitution theory',
                                  'actual translation required to apply external nullarity theorem']}
    return {'guards':GUARDS+required[slug],
      'status':('proved-finite-incidence-theorem-constructor-request' if slug=='block-incidence'
                else 'source-scoped-interface-request-not-native-implementation'),
      'residual':'no supplied native API for this grammar row; construct and check the named receiver, maps and source hypotheses before execution'}

def native_api(kind):
    if kind is None:return None
    return {'path':'apoly/theory258_constructors.py','kind':kind,
      'entrypoint':'construct' if kind in NATIVE_FORMS else 'rational_fold_retraction',
      'invocation':'construct(kind, payload)' if kind in NATIVE_FORMS else 'rational_fold_retraction(payload)',
      'dispatcher_registered':kind in NATIVE_FORMS}

def grammar():
    parent=reconstruct_grammar(PG);new=[]
    specs=[(kind,list(form['inputs'].values()),form['output'],'theory258-constructors.md',kind)
           for kind,form in NATIVE_FORMS.items()]
    specs += [
      ('fold-section-correction',['SignedIntegralOccurrenceFoldPacket'],
       'RationalCorrectedSectionOrKernelHomologyObstruction','theory258-fold-section-theorem.md','rational_fold_retraction'),
      ('question-interpretation',['MathematicalQuestion','SourcePinnedTechniqueLibrary'],
       'GuardedAlternativeInterfacePlans','theory258-lowering-protocol.md',None),
      ('ordinary-tower',['FixedFiniteGraph','SurjectiveCoefficientReductionTower'],
       'OrdinaryCohomologyLimitComparison','theory256-finite-free-tower-boundary.md',None),
      ('derived-limit-obstruction',['ActualTowerAndBondingMaps','SpecifiedReceiver'],
       'OrdinaryDerivedLimitObstructionRequest','theory256-finite-free-tower-boundary.md',None),
      ('block-incidence',['FinitePoset','ActualPartition','BlockwiseDownsetCountCertificate'],
       'IntegralZetaAndMoebiusRestriction','theory258-corpus-integration.md',None),
      ('DPO-interface',['ActualHypergraphRuleSpan','BoundaryEmbeddings','MatchingAndComplementGuards'],
       'InterfacePreservingRewriteRequest','theory258-corpus-integration.md',None),
      ('trace-action-chains',['FinitePartialTraceAction','IndependenceAndDomainCompatibility'],
       'AddressedCubicalChainConstructionRequest','theory258-corpus-integration.md',None),
      ('generalization-fragment',['TypedTermFragment','AdmissibleSubstitutionJudgment'],
       'NoncanonicalGeneralizationPortfolioRequest','theory258-corpus-integration.md',None)]
    for slug,inputs,output,evidence,kind in specs:
        new.append({'id':f'P{len(parent)+len(new)+1}','name':'Theory258['+slug+']',
          'arity':len(inputs),'input_sorts':inputs,'output_sort':output,
          **contract_metadata(slug,kind),
          'semantic_executable':False,'executor':None,'evidence':evidence,
          'manual_native_api':native_api(kind),
          'native_input_fields':list(NATIVE_FORMS[kind]['inputs']) if kind in NATIVE_FORMS else None})
    assert len({r['id'] for r in parent+new})==len(parent)+len(new)
    raw=''.join(canonical({'ordinal':len(parent)+i,'payload':r})+'\n' for i,r in enumerate(new)).encode()
    meta={'format_version':2,'kind':'grammar-delta','parent_manifest':PG,'parent_manifest_sha256':file_sha(ROOT/PG),
      'parent_length':len(parent),'parent_target_digest':digest_value(parent),
      'delta_path':'atlas-deltas/theory258/grammar-v2.jsonl','delta_sha256':sha256(raw).hexdigest(),
      'delta_length':len(new),'target_length':len(parent)+len(new),'target_digest':digest_value(parent+new)}
    install(meta['delta_path'],raw);install(OUT_GRAMMAR,json_data(meta));return new

def coordinates():
    reviews=[json.loads(x) for x in (ROOT/'adjudication/theory258/observer-review-v1.jsonl').read_text().splitlines()]
    repairs=[r for r in reviews if r.get('advisory_refinements')];out=[]
    assert len(repairs)==5
    for r in repairs:
        old=r['coordinate_contract'];new=deepcopy(old)
        new.update(id='coord-t258-'+old['id'].removeprefix('coord-'),schema='Theory258Coordinate-v1',
          clarifies_prior_coordinate=old['id'],review_argument=pin('theory258-observer-review.md'),
          original_provenance=old['provenance'],admitted_refinements=r['advisory_refinements'],
          support_sources=deepcopy(r['support_sources']),
          source_review_ledger=pin('adjudication/theory258/observer-review-v1.jsonl'))
        if old['id']=='coord-t197-rdic-b3-cd-three-halves':
            new.update(values=['-5/2','-11/2'],shape=[2],axes=['B3 vertex orbit 0','B3 vertex orbit 3'],
              coordinate_type='ExactLeastCharacteristicRoots',observer='least roots of the two supplied characteristic polynomials',
              authority='exact-Q-polynomial-refinement; curvature matrix attribution remains source-scoped',
              normalization='CD(3/2) parameter; no change in integer cell degree')
        elif any(f['kind']=='authority-refinement' for f in r['advisory_refinements']):
            new['authority']='floating-computational-observer; no rigorous analytic error certificate'
            new['observer']=('floating Weil trace diagnostics' if old['id']=='coord-t202-weil-traces'
                             else 'floating finite-cover spectral approximation diagnostics')
            new['normalization']='literal floating diagnostics, not exact arithmetic'
        else:
            new['authority']='source-scoped coordinate with additional exact definition/proof provenance'
        new['guards']=list(new.get('guards',[]))+GUARDS
        new['provenance']={**pin('theory258-observer-review.md'),'source_sha256':file_sha(ROOT/'theory258-observer-review.md'),
                          'extractor':'Theory258-main-individual-coordinate-adjudication'}
        typed={k:new[k] for k in ('carrier','coefficient','coordinate_type','values','axes')}
        new.update(raw_value_hash=digest_value(new['values']),shape_hash=digest_value(new['shape']),
                   typed_value_hash=digest_value(typed),semantic_hash=digest_value({'typed':typed,'guards':new['guards'],'authority':new['authority']}))
        out.append(new)
    raw=''.join(canonical(r)+'\n' for r in out).encode()
    meta=seal({'schema':'Theory258-coordinate-delta-v1','parent_count':load(PC)['target_count'],
      'parent_delta':'theory257-coordinate-delta.jsonl','new_count':len(out),'target_count':load(PC)['target_count']+len(out),
      'jsonl':'theory258-coordinate-delta-v2.jsonl','jsonl_sha256':sha256(raw).hexdigest(),'records':out,
      'automatic_promotions':0,'main_adjudicated':True})
    install(meta['jsonl'],raw);install(OUT_COORD,json_data(meta));return out,meta

def build():
    cov=load('adjudication/theory258/coverage-v1.json')
    assert cov['new_reviewed']==27987 and cov['combined_reviewed']==55974 and cov['new_incomplete']==0
    assert cov['combined_registry']['sha256']==file_sha(ROOT/REG)
    g=grammar();coords,cm=coordinates();parent=fast_materialize(PA);new={k:[] for k in COLS}
    def node(slug,title,path,authority):
        rid='t258-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory258','carrier':path,'receiver':title,
          'status':authority,'fiber':{'carrier':path,'receiver':title,'authority':authority,'coefficient':'receiver-specific','domain':'explicit supplied inputs','grading':'ordinary chain degree distinct from observer rank'}})
        return rid
    centre=node('theory','Reviewed global question interfaces and actual finite constructors','theory258.md','scoped-main-adjudication')
    specs=[('bulk','Second disjoint source-role tranche','theory258-bulk-review.md','main-source-role-review-not-mathematical-reproof'),
      ('observer','Typed coordinate provenance and exact B3 root refinements','theory258-observer-review.md','source-role-plus-separate-exact-identities'),
      ('constructors','Five supplied-input finite constructors','theory258-constructors.md','proved-finite-algebra-and-exact-tests'),
      ('section','Kernel homotopy corrects a graded fold section','theory258-fold-section-theorem.md','mathematical-proof-selective-Lean-algebra-and-exact-matrices'),
      ('search','Source-backed question interpretation and checked feedback','theory258-search-findings.md','bounded-heldout-evaluation-not-proof-or-recall-guarantee'),
      ('corpus','Finite rewrite interfaces, trace actions and generalization fragments','theory258-corpus-integration.md','source-scoped-adapter-proposals'),
      ('policy','Family-grouped constructor trajectories','theory258-policy.md','readiness-evaluation-no-trained-claim')]
    for slug,title,path,authority in specs:
        rid=node(slug,title,path,authority)
        new['edges'].append({'id':'t258-e-'+slug,'source':rid,'target':centre,'kind':'adjudicated-component-of',
          'strength':authority,'carrier':path,'receiver':title,'evidence':path,'guards':GUARDS})
        new['proof_routes'].append({'id':'T258-ROUTE-'+slug,'role':'retained-main-argument','status':authority,
          'evidence':path,'carrier':path,'receiver':title,'review_registry':pin(REG),'automatic_promotions':0})
    new['edges'].append({'id':'t258-e-parent','source':'t257-theory','target':centre,'kind':'append-only-successor','strength':'scope-preserving','evidence':'theory258.md','guards':GUARDS})
    new['higher_cells'].append({'id':'t258-cell-fold-correction','rank':2,'name':'actual fold kernel contraction and corrected section',
      'incidence':['t258-e-constructors','t258-e-section','t258-e-search'],
      'status':'comparison grouping; actual finite witnesses separately supplied','carrier':'theory258-fold-section-theorem.md','receiver':'bounded rational chain complexes'})
    debts=[('search','More question languages and actual receiver bindings; descriptor contact is not entailment'),
           ('constructors','General rational/integral affine, ring-valued cohomology and typed totalization receivers'),
           ('bulk','Review the remaining historical source records; source-role closure is not universal theorem recertification'),
           ('corpus','DPO complements and trace-action chain constructors with preserved boundary/domain data'),
           ('section','Integral torsion, equivariance and chosen-contraction naturality require additional data')]
    for i,(slug,debt) in enumerate(debts,1):
        new['residual_signatures'].append({'id':f'T258-RESIDUAL-{i:02d}','carrier':'t258-'+slug,'observer':'native construction debt',
          'kernel':debt,'zero_means':'supply and verify the named receiver-local construction','status':'open','guards':GUARDS})
    for k in COLS:assert len({r['id'] for r in parent[k]+new[k]})==len(parent[k])+len(new[k])
    nids={r['id'] for r in parent['nodes']+new['nodes']}
    assert all(e['source'] in nids and e['target'] in nids for e in new['edges'])
    overlay=deepcopy(load(PA)['top_level_overlay']);overlay.update(identifier='Coh_poly/Theory258-question-constructors/v1',
      parent=PA,work=38414,grammar=OUT_GRAMMAR,halo='halo-deltas/theory258/manifest-v2.json',
      review_registry={**pin(REG),'count':55974,'authority':'source-role review; mathematical checks separately scoped'},
      active_search={'entrypoint':'apoly/theory258_live_search.py','frozen_evaluation_entrypoint':'apoly/theory258_search.py',
        'implementation_freeze':pin('adjudication/theory258/lowering-freeze-v1.json'),'default_review_registry':REG,'automatic_promotions':0},
      coordinate_registry={'metadata':OUT_COORD,'delta':'theory258-coordinate-delta-v2.jsonl','count':cm['target_count'],'parent_count':cm['parent_count']},
      new_counts={k:len(new[k]) for k in COLS},global_counts={k:len(parent[k])+len(new[k]) for k in COLS},
      global_frontiers=list(parent.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']])
    target={**overlay,**{k:parent[k]+new[k] for k in COLS}};deltas={};collections={}
    for k in COLS:
        start=len(parent[k]);raw=''.join(canonical({'collection':k,'ordinal':start+i,'payload':r})+'\n' for i,r in enumerate(new[k])).encode()
        path=f'atlas-deltas/theory258/atlas/{k}.jsonl';install(path,raw)
        deltas[k]={'path':path,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[k])}
        collections[k]={'parent_length':start,'delta_length':len(new[k]),'target_length':start+len(new[k]),'target_collection_digest':digest_value(target[k])}
    am={'format_version':2,'parent_manifest':PA,'parent_manifest_sha256':file_sha(ROOT/PA),'parent_semantic_digest':digest_value(parent),
        'collections':collections,'deltas':deltas,'top_level_overlay':overlay,'target_semantic_digest':digest_value(target)}
    install(OUT_ATLAS,json_data(am))
    assert digest_value(fast_materialize(OUT_ATLAS))==am['target_semantic_digest']
    install('theory258-publication.json',json_data(seal({'schema':'Theory258CurrentPublication-v2',
      'atlas':pin(OUT_ATLAS),'grammar':pin(OUT_GRAMMAR),'coordinates':pin(OUT_COORD),
      'supersedes_pre_final_review':'adjudication/theory258/publication-pre-review-v1.json',
      'scope':'source guard, invocation and provenance refinement; frozen heldout outputs and constructors unchanged',
      'automatic_promotions':0})))
    print({'atlas':overlay['new_counts'],'grammar':len(g),'coordinates':len(coords),'reviewed':55974})

if __name__=='__main__':build()

"""Publish Theory257 reviewed layers without rewriting historical claims."""
from copy import deepcopy
from hashlib import sha256
import gzip,json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha

PA='atlas-deltas/theory256/atlas/manifest.json'
PG='atlas-deltas/theory253/grammar-manifest.json'
PC='theory255-coordinate-delta.json'
REG='adjudication/theory257/operational-records-v1.jsonl.gz'
LIB='theory257-techniques-v2.json'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0','source-role review is not a mathematical proof',
        'actual inputs and native receiver must be supplied','coefficient/domain/branch/orientation/variance retained',
        'source evidence and alternate derivations remain append-only']

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def seal(d):return {**d,'digest':digest_value(d)}

def grammar():
    parent=reconstruct_grammar(PG);new=[]
    for c in load(LIB)['contracts']:
        if not c['id'].startswith('T257.'):continue
        inputs=[r['sorts'][0] for r in c['roles'].values()]
        new.append({'id':f'P{len(parent)+len(new)+1}','name':'Theory257['+c['id']+']',
            'arity':len(inputs),'input_sorts':inputs,'output_sort':'GuardedResearchQuestion',
            'capability':'research-recipe','technique_contract':c['id'],'expansion':c['expansion'],
            'guards':GUARDS+c['required_guards'],'status':'main-reviewed-recipe-not-target-proof',
            'semantic_executable':False,'executor':None,'evidence':'theory257-portable-kernels.md',
            'residual':'instantiate same-receiver inputs and discharge named output holes'})
    for slug,inputs,output,path,debt in [
      ('named-Lucas',['NamedNaturalRoot','CompleteRecursiveFactorCertificates'],'CheckedNamedLucasCertificate','theory257-named-lucas-binding.md','factor acquisition and generic P19947 binding remain external'),
      ('recollement',['OpenClosedDecomposition','StratumEquivalences','AttachingFunctorComparison'],'RecollementComparisonRequest','theory257-corpus-packet.md','actual coherent attaching comparison and source hypotheses'),
      ('spherical-suspension',['SphericalAdjunction','MonadPullbackTower'],'StabilizedSchoberRequest','theory257-corpus-packet.md','whole coherent inverse limit, not one suspension'),
      ('perfectoid-Sen-hostile',['UniversallyInjectiveCuspMap','PerfectoidTorsorPullback'],'InfinitesimalImageDefectRequest','theory257-corpus-packet.md','nonempty special fibre, torsor and sourced functoriality')]:
        new.append({'id':f'P{len(parent)+len(new)+1}','name':'Theory257['+slug+']','arity':len(inputs),
            'input_sorts':inputs,'output_sort':output,'capability':'source-scoped-recipe',
            'guards':GUARDS,'status':'scoped-source-or-manual-construction','semantic_executable':False,
            'executor':None,'evidence':path,'residual':debt})
    assert len({r['id'] for r in parent+new})==len(parent)+len(new), 'grammar ID collision'
    raw=''.join(canonical({'ordinal':len(parent)+i,'payload':r})+'\n' for i,r in enumerate(new)).encode()
    meta={'format_version':2,'kind':'grammar-delta','parent_manifest':PG,'parent_manifest_sha256':file_sha(ROOT/PG),
          'parent_length':len(parent),'parent_target_digest':digest_value(parent),
          'delta_path':'atlas-deltas/theory257/grammar.jsonl','delta_sha256':sha256(raw).hexdigest(),
          'delta_length':len(new),'target_length':len(parent)+len(new),'target_digest':digest_value(parent+new)}
    install(meta['delta_path'],raw);install('atlas-deltas/theory257/grammar-manifest.json',json_data(meta));return new,meta

def coordinates():
    specs=[
      ('decimal-carry','FiniteCarryProfile','little-endian base10 [17,24,5,31]',[10,4,1],['base','input-width','all-relations-hold'],'Z','coord-t235-digit-carry'),
      ('elliptic-free-rank','GradedFreeModuleRank','H*(E(C); O_K/(3)), deeply ramified K',[1,2,1],['degree0','degree1','degree2'],'O_K/(3), not a field','coord-t197-elliptic-mod3-exterior'),
      ('cut-monodromy','CutPeriodAndDefect','four cuts; hostile T=[[1,1],[0,1]] over Q',[4,1],['cut-period','rank(T^4-I)'],'Q','coord-t229-cut-monodromy'),
      ('f7-quotient','RelationalOutputMultiplicity','F7 addition modulo multiplication by {1,-1}',[[1,1,1,1],[1,2,2,2],[1,2,2,2],[1,2,2,2]],['left quotient class [0],[1],[2],[3]','right quotient class [0],[1],[2],[3]'],'F7 carrier; Z counts',None)]
    out=[]
    for slug,kind,carrier,values,axes,coefficient,prior in specs:
        shape=[len(values),len(values[0])] if isinstance(values[0],list) else [len(values)]
        typed={'carrier':carrier,'coefficient':coefficient,'coordinate_type':kind,'values':values,'axes':axes}
        path='theory257-canonical-declarations.md' if slug=='f7-quotient' else 'theory257-corpus-packet.md'
        if slug=='f7-quotient':path='theory257-portable-kernels.md'
        out.append({'id':'coord-t257-'+slug,'schema':'Theory257Coordinate-v1',**typed,'shape':shape,
           'authority':'main-exact-finite-argument' if slug!='elliptic-free-rank' else 'source-scoped-integral-torus-cohomology-base-change',
           'observer':kind,'normalization':'explicit receiver and axes; old coordinate preserved',
           'guards':GUARDS+(['cut period is not monodromy order; hostile T has infinite order'] if slug=='cut-monodromy' else []),
           'symmetry':[],'clarifies_prior_coordinate':prior,
           'provenance':{'path':path,'source_sha256':file_sha(ROOT/path),'extractor':'Theory257-manual-coordinate-review'},
           'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),
           'typed_value_hash':digest_value(typed)})
        out[-1]['semantic_hash']=digest_value({'typed':typed,'guards':out[-1]['guards'],
                                               'authority':out[-1]['authority'],
                                               'normalization':out[-1]['normalization']})
    raw=''.join(canonical(x)+'\n' for x in out).encode()
    meta=seal({'schema':'Theory257-coordinate-delta-v1','parent_count':load(PC)['target_count'],
          'parent_delta':'theory255-coordinate-delta.jsonl','new_count':len(out),'target_count':load(PC)['target_count']+len(out),
          'jsonl':'theory257-coordinate-delta.jsonl','jsonl_sha256':sha256(raw).hexdigest(),'records':out,
          'reviewed_historical_coordinates':47,'historical_review':pin('theory257-observer-frame-v2.jsonl'),'automatic_promotions':0})
    install(meta['jsonl'],raw);install('theory257-coordinate-delta.json',json_data(meta));return out,meta

def build():
    coverage=load('adjudication/theory257/adjudication-coverage-v1.json')
    assert coverage['selected']==coverage['semantic_dispositions']==27987 and coverage['unresolved']==0
    assert coverage['registry']==REG and coverage['registry_sha256']==file_sha(ROOT/REG)
    reviewed=[json.loads(s) for s in gzip.decompress((ROOT/REG).read_bytes()).decode().splitlines()]
    selected=[json.loads(s) for s in gzip.decompress((ROOT/'adjudication/theory257/selected-records-v1.jsonl.gz').read_bytes()).decode().splitlines()]
    assert len(reviewed)==len({r['id'] for r in reviewed})==27987
    assert {r['id']:r['payload_sha256'] for r in reviewed}=={r['record_id']:r['payload_sha256'] for r in selected}
    assert all(r['semantic_review_complete'] is True and r['automatic_promotions']==0 and r['executable'] is False for r in reviewed)
    g,gm=grammar();coords,cm=coordinates();parent=fast_materialize(PA)
    new={k:[] for k in COLS}
    def node(slug,title,evidence,authority):
        rid='t257-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory257',
            'carrier':evidence,'receiver':title,'status':authority,
            'fiber':{'carrier':evidence,'receiver':title,'authority':authority,'registry_version':'Theory257',
                     'coefficient':'receiver-specific','grading':'separate incidence and observer grades','domain':'retained'}})
        return rid
    central=node('theory','Source-family adjudication and operational reviewed search','theory257.md','scoped-adjudication')
    specs=[
      ('quotient','Lax relational quotient and strict fibre-constancy criterion','theory257-relational-quotient-review.md','proved-and-selectively-Lean-checked'),
      ('lucas','Named recursive certificate identity boundary','theory257-named-lucas-binding.md','exact-code-repair-with-independent-tests'),
      ('native','Finite incidence kernels and scoped source roles','theory257-incidence-kernels.md','bounded-native-checks-plus-source-role-review'),
      ('observer','Coordinate corrections and residual obligations','theory257-corpus-packet.md','individual-observer-source-review'),
      ('search','Whole-atlas reviewed mechanism consumer','theory257-search-findings.md','operational-proposal-layer-not-proof'),
      ('canonical','Canonical declarations with ordered coinput debt','theory257-canonical-declarations.md','source-role-reviewed-not-native-map'),
      ('corpus','Recollement, spherical suspension, perfectoid infinitesimal defect','theory257-corpus-packet.md','source-scoped-advisory-mechanisms')]
    for slug,title,path,authority in specs:
        rid=node(slug,title,path,authority)
        new['edges'].append({'id':'t257-e-'+slug,'source':rid,'target':central,'kind':'adjudicated-component-of',
           'strength':authority,'carrier':path,'receiver':title,'evidence':path,'guards':GUARDS})
        new['proof_routes'].append({'id':'T257-ROUTE-'+slug,'role':'retained-source-argument-route',
           'status':authority,'evidence':path,'carrier':path,'receiver':title,
           'review_registry':pin(REG),'automatic_promotions':0})
    new['edges'].append({'id':'t257-e-parent','source':'t256-theory','target':central,
         'kind':'append-only-successor','strength':'scope-preserving','guards':GUARDS,'evidence':'theory257.md'})
    new['higher_cells'].append({'id':'t257-cell-lax-strict','rank':2,'name':'relational saturation versus strict functional descent',
        'incidence':['t257-e-quotient','t257-e-canonical','t257-e-search'],'status':'source-backed-comparison-grouping-not-native-higher-filler',
        'carrier':'theory257-portable-kernels.md','receiver':'quotient-fibre-constancy'})
    for i,(carrier,debt) in enumerate([
        ('t257-search','question-to-typed-interface translation; blind two-hop retrieval found zero paths'),
        ('t257-canonical','actual coinput instances, checked record-to-port bindings and receiver proofs'),
        ('t257-lucas','uniform complete-factor acquisition and P19943/P19947 refined binding'),
        ('t257-corpus','native benchmark attaching/limit/realization inputs; all15hardgatesopen')],1):
        new['residual_signatures'].append({'id':f'T257-RESIDUAL-{i:02d}','carrier':carrier,'receiver':'named successor obligation',
            'observer':'explicit construction debt','kernel':debt,'status':'open','guards':GUARDS,
            'zero_means':'supply the named receiver-local construction; annotation not a vanishing theorem'})
    for k in COLS:
        assert len({r['id'] for r in parent[k]+new[k]})==len(parent[k])+len(new[k]), f'{k} ID collision'
    node_ids={r['id'] for r in parent['nodes']+new['nodes']}
    assert all(r['source'] in node_ids and r['target'] in node_ids for r in new['edges'])
    overlay=deepcopy(load(PA)['top_level_overlay']);overlay.update({
        'identifier':'Coh_poly/Theory257-source-family-adjudication/v1','parent':PA,'work':38400,
        'grammar':'atlas-deltas/theory257/grammar-manifest.json','halo':'halo-deltas/theory257/manifest.json',
        'benchmark_registry':'benchmark-clients/manifest-v31.json',
        'review_registry':{**pin(REG),'count':27987,'authority':'per-record source-role and separately bounded mathematical review'},
        'active_search':{'entrypoint':'apoly/theory257_search.py','technique_library':pin(LIB),
                         'default_review_registry':REG,'automatic_promotions':0},
        'coordinate_registry':{'metadata':'theory257-coordinate-delta.json','delta':'theory257-coordinate-delta.jsonl',
                               'count':cm['target_count'],'parent_count':cm['parent_count'],
                               'reviewed_annotations':pin('theory257-observer-frame-v2.jsonl')},
        'new_counts':{k:len(new[k]) for k in COLS},'global_counts':{k:len(parent[k])+len(new[k]) for k in COLS},
        'global_frontiers':list(parent.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
        'authority':'reviewed declarations, bounded checks and named proofs; no blanket promotion'})
    target=dict(overlay);target.update({k:parent[k]+new[k] for k in COLS})
    deltas={};collections={}
    for k in COLS:
        start=len(parent[k]);raw=''.join(canonical({'collection':k,'ordinal':start+i,'payload':r})+'\n' for i,r in enumerate(new[k])).encode()
        path=f'atlas-deltas/theory257/atlas/{k}.jsonl';install(path,raw)
        deltas[k]={'path':path,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[k])}
        collections[k]={'parent_length':start,'delta_length':len(new[k]),'target_length':start+len(new[k]),'target_collection_digest':digest_value(target[k])}
    manifest={'format_version':2,'parent_manifest':PA,'parent_manifest_sha256':file_sha(ROOT/PA),
        'parent_semantic_digest':digest_value(parent),'collections':collections,'deltas':deltas,
        'top_level_overlay':overlay,'target_semantic_digest':digest_value(target)}
    install('atlas-deltas/theory257/atlas/manifest.json',json_data(manifest))
    assert digest_value(fast_materialize('atlas-deltas/theory257/atlas/manifest.json'))==manifest['target_semantic_digest']
    print(json.dumps({'atlas_additions':overlay['new_counts'],'grammar_additions':len(g),'coordinate_additions':len(coords),'reviewed_records':27987}))

if __name__=='__main__':build()

"""Append-only main integration of reviewed Theory262 mathematics and mechanisms."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory262_search import RULES
# Frozen first publication; corrected current pointers are in the live entry
# point and theory262_publication_correction.py. Never overwrite v1 evidence.
CURRENT={'atlas':'atlas-deltas/theory262/atlas/manifest.json',
 'grammar':'atlas-deltas/theory262/grammar-manifest.json',
 'coordinates':'theory262-coordinate-delta.json',
 'registry':'adjudication/theory262/operational-records-v1.jsonl.gz'}

PARENT={'atlas':'atlas-deltas/theory261/atlas/manifest.json',
 'grammar':'atlas-deltas/theory261/grammar-manifest.json','coordinates':'theory261-coordinate-delta.json'}
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0','explicit named input occurrences, coefficient and variance',
 'comparison is not equivalence; bounded failure is not global no-path',
 'retain grade, degree, branch, family, topology, ramification and residual',
 'source-role review is not mathematical reproof or a constructor operand',
 'formal complete, analytic, solid and perfectoid receivers remain distinct']

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def specs():
    out=[]
    for r in RULES:
        doc='theory262-filtered.md' if r.name.startswith('filtered') else 'theory262-completed-roos.md' if r.name=='completed-roos' else 'theory262-equipment.md'
        out.append({'slug':r.name,'title':r.name.replace('-',' '),'inputs':['T262['+t+']' for t in r.inputs],
          'output':'T262['+r.output+']','evidence':doc,'authority':'main proof and bounded supplied-object exact implementation',
          'api':{'path':'apoly/theory262_search.py','rule':r.name,'entrypoint':'engine',
                 'requires':'named registry, reviewed goal, manual reviewer and evidence'},
          'debt':'Only the supplied finite or stationary formal receiver; no arbitrary atlas binding.'})
    for slug,title,inputs,output,doc,debt in [
      ('comparison-cells','Noninvertible squares, mates and pasting',['FiniteProfunctors','CheckedBoundaryFunctors','NaturalComponents'],'FiniteEquipmentSquare','theory262-equipment.md','Not geometric or derived equivalence.'),
      ('weighted-kan','Weighted finite coends and Kan universal factors',['FiniteFunctor','FiniteSetDiagram'],'LeftKanUniversalWitness','theory262-equipment.md','Not arbitrary homotopy weighted colimit.'),
      ('spc-transport-theorem','Kernel-stable finite-precision transport',['FilteredSurjectionWithSection','KernelStableOperators','PositiveReturnGain'],'TransportedFinitePrecisionSolution','theory262-filtered.md','Native pre-enumeration ETP grade still absent.'),
      ('hpl-three-term','Three-term perturbation with nonzero square cancellation',['NamedThreeTermFilteredContraction','CompatiblePerturbation'],'ExactPerturbedContraction','theory262-filtered.md','Not arbitrary geometric deformation or infinite convergence.'),
      ('atiyah-local','Curved differentiated factorization and connection change',['OddDWithSquareW','SpecifiedConnection','HypersurfaceForms'],'LocalCurvedAtiyahClass','theory262-atiyah.md','Global septic E11 cocycles, Cech corrections and period projection remain missing.'),
      ('collision-boundary','Nonzero same-quotient graph-unit collision boundary',['T248QuotientSemistableModels','ExtendedReciprocalGraph','SpecifiedBaseUnit'],'HomologicalChowBoundary','theory262-semistable.md','Singular product not smooth; no resolved fourfold join or singular cohomological regulator.'),
      ('historical-semstable','Recovered Theory249 semistable prerequisite',['P44275'],'InheritedCurveBoundaryModel','theory262-source-review.md','Recovered dependency, not new theorem; keep r=R^2 refinement.'),
      ('weak-source-contract','Weak-enrichment source contract',['SourceModelHypotheses'],'SourceScopedDerivedEquipment','theory262-weak-source-contract.md','No native dg/model receiver or arbitrary coefficient change.'),
      ('lean-transport','Kernel-checked quotient and finite-iterate transport',['AdditiveMaps','RightInverse','KernelStability'],'FormalTransportLemmas','env-lean/EnvLean/FilteredSPC262.lean','Not a formal proof of HPL, Hodge, geometry or completion.')]:
        out.append({'slug':slug,'title':title,'inputs':inputs,'output':output,'evidence':doc,
          'authority':'Lean verified additive kernel' if slug=='lean-transport' else 'source-scoped' if slug=='weak-source-contract' else 'main scoped mathematical proof or historical identification',
          'api':None,'debt':debt})
    return out

def grammar():
    old=reconstruct_grammar(PARENT['grammar']);new=[]
    for s in specs():
        new.append({'id':'P'+str(len(old)+len(new)+1),'name':'Theory262['+s['slug']+']',
          'arity':len(s['inputs']),'input_sorts':s['inputs'],'output_sort':s['output'],
          'guards':GUARDS,'status':s['authority'],'residual':s['debt'],'semantic_executable':False,
          'executor':None,'manual_native_api':s['api'],'evidence':s['evidence']})
    raw=''.join(canonical({'ordinal':len(old)+i,'payload':r})+'\n' for i,r in enumerate(new)).encode()
    path='atlas-deltas/theory262/grammar.jsonl';install(path,raw)
    m={'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
       'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(old),
       'parent_target_digest':digest_value(old),'delta_path':path,'delta_sha256':sha256(raw).hexdigest(),
       'delta_length':len(new),'target_length':len(old)+len(new),'target_digest':digest_value(old+new)}
    install(CURRENT['grammar'],json_data(m));return new

def coordinates():
    rows=[]
    for slug,carrier,kind,values,labels,doc in [
      ('quotient-central','T248 D_t over r^4=1-t^2/4 at t=2','SemistableCurveProfile',[2,2,1,3],['elliptic_components','nodes','graph_b1','arithmetic_genus'],'theory262-semistable.md'),
      ('product-nodes','T262 product of the two semistable quotient models','SingularProductProfile',[4,4,2],['normalization_surfaces','threefold_double_points','graph_matched_nodes'],'theory262-semistable.md'),
      ('graph-boundary','T262 graph-unit r on quotient-product model','ComponentValuations',[1,1],['M_to_Tprime','T_to_Mprime'],'theory262-semistable.md'),
      ('ramification','T262 local base r^4=1-t^2/4 near t=2','UnitValuation',[1,4],['r','t_minus_2'],'theory262-semistable.md'),
      ('three-term','T262 reduced cochain complex over Q[t]/t^A','FreeRankByCochainDegree',[1,2,1],['q0','q1','q2'],'theory262-filtered.md'),
      ('curvature','T130 septic Koszul MF, geometric derivatives before Omega quotient','CurvatureSupport',[8]*6,['x'+str(i) for i in range(6)],'theory262-atiyah.md')]:
        typed={'carrier':carrier,'coefficient':'Q','coordinate_type':kind,'values':values,
               'axes':[{'name':'labelled_quantity','labels':labels}]}
        r={'schema':'Theory262Coordinate-v1','id':'coord-t262-'+slug,**typed,'shape':[len(values)],
          'observer':kind,'normalization':'specified model and labelled quantities; no carrier inference from matching values',
          'symmetry':[],'guards':GUARDS,'authority':'main proof; finite exact coordinate',
          'provenance':{**pin(doc),'source_sha256':file_sha(ROOT/doc),'extractor':'Theory262 main integration'}}
        r.update(raw_value_hash=digest_value(values),shape_hash=digest_value(r['shape']),typed_value_hash=digest_value(typed),
                 semantic_hash=digest_value({'typed':typed,'guards':GUARDS,'authority':r['authority']}));rows.append(r)
    prior=load(PARENT['coordinates']);path='theory262-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in rows).encode();install(path,raw)
    m={'schema':'Theory262CoordinateDelta-v1','parent_delta':prior['jsonl'],'parent_count':prior['target_count'],
       'new_count':len(rows),'target_count':prior['target_count']+len(rows),'jsonl':path,'jsonl_sha256':sha256(raw).hexdigest(),
       'records':rows,'automatic_promotions':0,'main_adjudicated':True};m['digest']=digest_value(m)
    install(CURRENT['coordinates'],json_data(m));return rows,m

def build():
    for s in specs():assert (ROOT/s['evidence']).is_file()
    gr=grammar();coords,cm=coordinates();parent=PARENT['atlas'];old=fast_materialize(parent);new={c:[] for c in COLS}
    def node(slug,title,path,status):
        rid='t262-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory262',
          'carrier':path,'receiver':title,'status':status,'fiber':{'carrier':path,'receiver':title,'authority':status,
          'coefficient':'explicit per receiver','domain':'named supplied models','grading':'address rank distinct from chain degree/filtration/geometric dimension'}});return rid
    center=node('theory','Finite-precision construction and coherent comparison','theory262.md','main scoped synthesis')
    entries=specs()+[{'slug':s,'title':t,'evidence':p,'authority':a,'debt':''} for s,t,p,a in [
      ('search','Object-bound backward and filtered construction','theory262-search-findings.md','bounded heldout evaluation'),
      ('source-review','Targeted source roles and historical dependency','theory262-source-review.md','main source interpretation only'),
      ('corpus','Conditioned primary-source intake','theory262-corpus-review.md','source-scoped plus native adaptation'),
      ('policy','Verifier-constrained trajectory evaluation','theory262-policy.md','no training'),
      ('halo','Four-client conditioned halo','theory262-conditioned-halo.md','hard gates unchanged')]]
    for s in entries:
        rid=node(s['slug'],s['title'],s['evidence'],s['authority'])
        new['edges'].append({'id':'t262-e-'+s['slug'],'source':rid,'target':center,'kind':'adjudicated-component-of',
                            'strength':s['authority'],'evidence':s['evidence'],'guards':GUARDS})
        new['proof_routes'].append({'id':'T262-ROUTE-'+s['slug'],'role':'retained-full-argument','carrier':s['evidence'],
          'receiver':s['title'],'status':s['authority'],'evidence':s['evidence'],'automatic_promotions':0})
        if s['debt']:new['residual_signatures'].append({'id':'T262-RESIDUAL-'+s['slug'],'carrier':rid,
          'observer':'native scope boundary','kernel':s['debt'],'zero_means':'supply receiver-local missing data',
          'status':'open','guards':GUARDS})
    for n in range(38491,38531):
        p=f'work-{n}.md';title=(ROOT/p).read_text().splitlines()[0].removeprefix('# ')
        rid=node('work-'+str(n),title,p,'evidence address, authority inherited')
        new['edges'].append({'id':'t262-e-work-'+str(n),'source':rid,'target':center,'kind':'work-record-provenance','evidence':p,'guards':GUARDS})
    for parentid,child in [('t261-general-roos','completed-roos'),('t261-relative-unit-boundary','collision-boundary'),
                           ('t261-split-trace-kernel','atiyah-local'),('t261-search','search')]:
        new['edges'].append({'id':'t262-parent-'+child,'source':parentid,'target':'t262-'+child,
          'kind':'guarded-successor-not-identification','evidence':'theory262.md','guards':GUARDS})
    for slug,inc,doc in [
      ('filtered-transport',['filtered-spc','filtered-quotient','spc-transport-theorem','lean-transport'],'theory262-filtered.md'),
      ('backward-universal',['right-internal-hom','backward-comparison','forward-comparison'],'theory262-equipment.md'),
      ('collision-history',['historical-semstable','collision-boundary'],'theory262-semistable.md'),
      ('finite-complete',['filtered-hpl','hpl-three-term','completed-roos'],'theory262-completed-roos.md')]:
        new['higher_cells'].append({'id':'t262-cell-'+slug,'rank':2,'name':slug,
          'incidence':['t262-e-'+s for s in inc],'evidence':doc,'guards':GUARDS,
          'status':'guarded mechanism diagram, not blanket semantic equivalence'})
    for c in coords:
        rid=node(c['id'],c['coordinate_type'],CURRENT['coordinates'],c['authority'])
        new['edges'].append({'id':'t262-e-'+c['id'],'source':rid,'target':center,'kind':'typed-coordinate-address',
                            'evidence':CURRENT['coordinates'],'guards':GUARDS})
    ids={r['id'] for r in old['nodes']+new['nodes']};assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(load(parent)['top_level_overlay']);coverage=load('adjudication/theory262/coverage-v1.json')
    overlay.update(identifier='Coh_poly/Theory262-finite-precision-comparison/v1',parent=parent,work=38530,
      grammar=CURRENT['grammar'],halo='halo-deltas/theory262/manifest.json',
      review_registry={**pin(CURRENT['registry']),'count':coverage['combined_reviewed'],'authority':'source roles, not theorem reproof'},
      active_search={'entrypoint':'apoly/theory262_live_search.py','class':'AtlasObjectBoundSearch',
        'implementation_freeze':pin('theory262-search-freeze-v2.json'),'native_objects':pin('theory262-native-objects-v2.json'),
        'default_review_registry':CURRENT['registry'],'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cm['jsonl'],'count':cm['target_count'],'parent_count':cm['parent_count']},
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']])
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        n=len(old[c]);raw=''.join(canonical({'collection':c,'ordinal':n+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory262/atlas/{c}.jsonl';install(p,raw)
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':n,'delta_length':len(new[c]),'target_length':n+len(new[c]),'target_collection_digest':digest_value(target[c])}
    m={'format_version':2,'parent_manifest':parent,'parent_manifest_sha256':file_sha(ROOT/parent),
       'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,
       'collections':collections,'target_semantic_digest':digest_value(target)}
    install(CURRENT['atlas'],json_data(m))
    assert digest_value(fast_materialize(CURRENT['atlas']))==m['target_semantic_digest']
    install('theory262-publication.json',json_data({'schema':'Theory262Publication-v1','new_counts':overlay['new_counts'],
      'global_counts':overlay['global_counts'],'grammar_added':len(gr),'coordinates_added':len(coords),
      'source_roles_reviewed':coverage['combined_reviewed'],'automatic_promotions':0,'pins':{k:pin(v) for k,v in CURRENT.items()}}))

if __name__=='__main__':build()

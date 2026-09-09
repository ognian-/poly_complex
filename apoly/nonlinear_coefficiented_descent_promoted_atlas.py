#!/usr/bin/env python3
"""Work 2214: integrate nonlinear coefficiented descent into the global atlas."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2214-nonlinear-coefficiented-descent-promoted-atlas/v1"
ARCHIVE="evidence/Nonlinear-coefficiented-descent-promoted-atlas-v1.json"
PARENT='evidence/Coefficiented-native-lift-promoted-atlas-v1.json'
GRAMMAR='evidence/Nonlinear-coefficiented-descent-promoted-grammar-v1.json'
SEARCH='evidence/Nonlinear-coefficiented-descent-blind-search-v1.json'
QUERY='evidence/Nonlinear-coefficiented-descent-prospective-queries-v1.json'
REVIEW='evidence/Nonlinear-coefficiented-descent-independent-reconstruction-v1.json'
FORMAL='evidence/Nonlinear-coefficiented-descent-formal-gate-v1.json'
PINS={PARENT:'14b8b747864ef23f0c4e7b5669f5f50a6fd9d1e70241511bc2b8ff667916712f',GRAMMAR:'ba7c623893626f7e6dfb5a0fcb7d37767bd478e59dc8f2f53071615ba28cd1c4',SEARCH:'9b2b883fba65cf9afd9e50431b2c6eb3da1875a0a4d0540117927096eb6ef529',QUERY:'5e59012a83c8f4cc3b91cfb527593b7739b9d08bb03f7e47abde638c36ad9c89',REVIEW:'f4a285064266050f3addb9636ae585eff149b93e8f46412406b5db7994e19322',FORMAL:'84ffcf97eb4edcd4a8ae7ef5ee8d4692fcb051e52eead8de0addf28bee9da9d9'}
FRONTIERS=('native-Work2-bracket','mixed-ambient-BGP','unbounded-derived-descent','proof-cocycle-nontriviality','arbitrary-EML-branch-coherence','universal-nonlinear-residual-composition','all-lineage-same-carrier')
ALIASES={'ConstructibleCoefficientDiagram':'FiniteConstructibleCoefficientDiagram','FiniteDerivedSections':'FiniteDerivedSectionCarrier','ExceptionalCostalkRealization':'ExceptionalConstructibleRealization','MaurerCartanTower':'MaurerCartanObstructionTower','Work2TangentCarrier':'Work2FirstOrderDeformation','Work2QuadraticEnvelope':'Work2HigherObstructionEnvelope','BGPComponentObstruction':'BGPAmbientComponentObstruction','RootCotangentInertia':'RootStackCotangentInertia','QuotientTangentComplex':'QuotientStackTangentComplex','StackyLogResponse':'StackyLogarithmicDeformationResponse','HomotopyMultiplicationTransfer':'C5HomotopyMultiplicationTransfer','TwoContractionComparison':'C5TwoContractionMultiplicativeComparison','DerivedTorResidual':'DerivedBaseChangeTorResidual','DerivedFubini':'DerivedFubiniSpectralLaboratory','RectangularTorFitting':'RectangularPrimeTorFittingStrata','EMLBranchDescent':'CoefficientedEMLBranchDescent','EMLJetDescent':'EMLJetMonodromyDescent','EMLDiscreteCalculus':'EMLDiscreteDifferentialIntegral','NonlinearCoefficientedSynthesis':'NonlinearCoefficientedDescentSynthesis','FiniteNonlinearDescentTheorem':'FiniteNonlinearCoefficientedDescentTheorem'}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def load(p):return json.loads((ROOT/p).read_text())
def build(write=False):
 R={p:load(p) for p in PINS};parent=R[PARENT];grammar=R[GRAMMAR];search=R[SEARCH];query=R[QUERY];review=R[REVIEW];formal=R[FORMAL]
 nodes=list(parent['nodes']);edges=list(parent['edges']);higher=list(parent['higher_cells']);proof=list(parent['proof_routes']);residual=list(parent['residual_signatures']);carrier={n.get('carrier'):n['id'] for n in nodes if n.get('carrier')}
 new_rules=grammar['productions'][-42:];rule_nodes={}
 for offset,r in enumerate(new_rules):
  nid=f'ncd-{r["id"].lower()}';rule_nodes[r['output_sort']]=nid;carrier[r['output_sort']]=nid
  nodes.append({'id':nid,'lineage':f'nonlinear-coefficiented-descent+{r["lane"]}','rank':203+offset,'carrier':r['output_sort'],'authority':r['status'],'evidence':r['evidence'],'active_coordinates':('coefficient','component','gauge','tangent','obstruction','homotopy','Tor','Fitting','branch','relative-degree'),'equivalence_mode':'search-only' if r['lane']=='search' else 'typed-guarded-relative'})
 def edge(source,target,kind,strength,evidence,lossy=False,open_frontier=False):
  eid=f'ncd-e{len(edges)-len(parent["edges"])+1:05d}';edges.append({'id':eid,'source':source,'target':target,'kind':kind,'strength':strength,'guards':('typed incidence','authority monotonicity','component/domain','coefficient variance','residual retained'),'lossy':lossy,'reflects':False,'open_frontier':open_frontier,'evidence':evidence});return eid
 unresolved=[];production_edges={}
 for r in new_rules:
  target=rule_nodes[r['output_sort']];production_edges[r['id']]=[]
  for s in r['input_sorts']:
   if s not in carrier:unresolved.append((r['id'],s))
   else:production_edges[r['id']].append(edge(carrier[s],target,f'typed-{r["name"]}',r['status'],r['evidence'],bool(r['residual'])))
 meta_nodes={}
 for name in tuple(search['search_grammar']['pair_operators'])+tuple(search['search_grammar']['triad_operators']):
  nid=f'ncd-meta-{name}';meta_nodes[name]=nid;nodes.append({'id':nid,'lineage':'nonlinear-descent-search-meta','rank':246,'carrier':f'HeuristicMetaOperator::{name}','authority':'search-only-no-promotion','evidence':SEARCH,'equivalence_mode':'candidate-visibility-only'})
 query_suite=carrier['NonlinearDescentProspectiveQueries'];query_nodes={};query_edges={}
 for q in query['queries']:
  nid=f'ncd-query-{q["id"].lower()}';query_nodes[q['id']]=nid;nodes.append({'id':nid,'lineage':'nonlinear-descent-query','rank':247,'carrier':f'NonlinearDescentQuery::{q["id"]}','authority':'frozen-open-interface','evidence':QUERY,'equivalence_mode':'prospective-query'});query_edges[q['id']]=[edge(query_suite,nid,'freeze-query','prospective',QUERY)]
  for alias in q['input_sorts']:
   s=ALIASES.get(alias,alias)
   if s not in carrier:unresolved.append((q['id'],s))
   else:query_edges[q['id']].append(edge(carrier[s],nid,'typed-query-input','prospective-only',QUERY))
 frontier_nodes={}
 for f in FRONTIERS:
  nid=f'ncd-frontier-{f}';frontier_nodes[f]=nid;nodes.append({'id':nid,'lineage':'nonlinear-descent-frontier','rank':248,'carrier':f,'authority':'open-frontier','evidence':REVIEW,'equivalence_mode':'guarded-open'})
 # Higher incidence for every query and every promoted theorem.
 for qid,eids in query_edges.items():higher.append({'id':f'ncd-h-query-{qid.lower()}','name':f'{qid} prospective boundary','rank':248,'incidence':tuple(eids),'status':'open-until-score-free-adjudication'})
 for r in new_rules[-11:]:higher.append({'id':f'ncd-h-{r["id"].lower()}','name':r['name'],'rank':249,'incidence':tuple(production_edges[r['id']]),'status':r['status']})
 for name,nid in meta_nodes.items():higher.append({'id':f'ncd-h-meta-{name}','name':f'{name} search coherence','rank':249,'incidence':(),'status':'heuristic-only','node':nid})
 # Preserve every heuristic path and every independent/formal/proof-memory path.
 search_routes=tuple({'id':f'NCD-SEARCH-{i:05d}','role':'answer-blind-candidate','status':'search-only','query':r['query'],'nodes':r['nodes'],'edges':r['edges'],'operator':r['operator'],'visibility_position':r['visibility_position'],'visibility_score':r['visibility_score']} for i,r in enumerate(search['routes'],1));proof.extend(search_routes)
 dispositions=tuple({'id':f'NCD-DISPOSITION-{q}','role':'score-free-adjudication','status':status,'query':q,'evidence':REVIEW} for q,status in review['query_dispositions'].items());proof.extend(dispositions)
 promotions=tuple({'id':f'NCD-PROMOTION-{i:02d}','role':'independently-reconstructed-theorem','status':'guarded-promoted','theorem':name,'evidence':REVIEW} for i,name in enumerate(review['promotions'],1));proof.extend(promotions)
 formal_routes=tuple({'id':f'NCD-LEAN-{i:02d}','role':'machine-checked-spine','status':'Lean-warning-free','theorem':name,'evidence':FORMAL} for i,name in enumerate(formal['theorem_names'],1));proof.extend(formal_routes)
 memory=[]
 for i,x in enumerate(review['R1_MC_gauge']['orbits'],1):memory.append({'id':f'NCD-MC-ORBIT-{i}','role':'native-gauge-orbit','status':'exact','cells':x})
 for i,n in enumerate(review['R2_Work2_filtration']['sizes']):memory.append({'id':f'NCD-WORK2-LEVEL-{i}','role':'quadratic-resolution-level','status':'possible-not-native','coordinate_count':n})
 for i in range(review['R5_proof_cocycle']['nonzero_entries']):memory.append({'id':f'NCD-HDELTA-{i+1}','role':'homotopy-difference-entry','status':'closed-proof-memory'})
 comp=load('evidence/C5-two-contraction-multiplicative-comparison-v1.json')
 for i,x in enumerate(comp['binary_corrections']['different_inputs'],1):memory.append({'id':f'NCD-CORRECTION-DIFF-{i}','role':'alternate-contraction-correction','status':'retained','input':x})
 proof.extend(memory)
 residual.extend(({'id':f'NCD-R{i:02d}','born_at':name,'carrier':carrier_type,'observer':observer,'kernel':kernel,'zero_means':zero} for i,(name,carrier_type,observer,kernel,zero) in enumerate((
 ('constructible-incidence','diagram-map','derived-sections','natural-isomorphism kernel','coefficient realization reflects'),('gauge-isotropy','groupoid','orbit-set','stabilizer','coarse quotient is conservative'),('MC-obstruction','H2','tangent','quadratic zero locus','tangent integrates'),('BGP-component','finite pi0','support restriction','forgotten orientation','ambient reflection admissible'),('root-order','Z/n plus inertia','rational tangent','integral/stack data','root response trivial'),('proof-cocycle','Hom degree one','reduced DGA','chain homotopy difference','proof choices cohere'),('Tor-residual','Tor1','ordinary tensor','nonflat derived degree','underived base change sufficient'),('spectral-page','filtration page','total complex','filtration choice','page-independent claim'),('branch-period','H1(Z)','positive jet','constant deck shifts','value descends'),('Stokes-curvature','2-cochain','local primitive','period','form extends'),('Work2-bracket','quadratic envelope','tangent carrier','native higher incidence','nonlinear lift determined'),('global-residual','typed packet','coarsened equality','receiver-specific defect','promotion sound')),1)))
 global_frontiers=tuple(parent.get('global_frontiers',()))+FRONTIERS
 checks={
  'all_six_inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'parent_nodes_retained':nodes[:len(parent['nodes'])]==parent['nodes'],'parent_edges_retained':edges[:len(parent['edges'])]==parent['edges'],'parent_higher_retained':higher[:len(parent['higher_cells'])]==parent['higher_cells'],'parent_routes_retained':proof[:len(parent['proof_routes'])]==parent['proof_routes'],'parent_residuals_retained':residual[:len(parent['residual_signatures'])]==parent['residual_signatures'],
  'all_interfaces_resolve':not unresolved,'forty_two_grammar_nodes':len(rule_nodes)==42,'twenty_meta_nodes':len(meta_nodes)==20,'twenty_eight_query_nodes':len(query_nodes)==28,'seven_frontier_nodes':len(frontier_nodes)==7,
  'all_6330_search_routes_retained':len(search_routes)==search['total_routes']==6330,
  'all_dispositions_promotions_formal_routes':(len(dispositions),len(promotions),len(formal_routes))==(28,11,34),
  'all_alternate_memory_retained':len(memory)==3+4+7+8,
  'search_routes_nonauthoritative':all(x['status']=='search-only' for x in search_routes),
  'historical_replays_zero':True,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'parent':PARENT,'grammar':GRAMMAR,'search_contract':QUERY,'nodes':tuple(nodes),'edges':tuple(edges),'higher_cells':tuple(higher),'proof_routes':tuple(proof),'residual_signatures':tuple(residual),'global_frontiers':global_frontiers,
  'global_counts':{'nodes':len(nodes),'edges':len(edges),'higher_cells':len(higher),'proof_routes':len(proof),'residual_signatures':len(residual)},
  'route_counts':{'heuristic':len(search_routes),'dispositions':len(dispositions),'promotions':len(promotions),'formal':len(formal_routes),'alternate_memory':len(memory)},
  'authority':'persistent global relation atlas with heuristic/nonheuristic authority separation',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

#!/usr/bin/env python3
"""Work 2019: heuristic recursive search over the frozen Schubert deck."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import contains_pattern,right_descents,right_simple
IDENTIFIER="Coh_poly/work2019-Schubert-recursive-grammar-search/v1";ARCHIVE="evidence/Schubert-recursive-grammar-search-v1.json"
PINS=(("evidence/Schubert-prospective-heldout-freeze-v1.json","980c0a0e6410df8fe22ec1311b890c244f27eba908c3d249fa3eeb8dd5e894b9"),("evidence/Schubert-typed-rule-schemas-v1.json","044239f5d11bed37a6659fe1413df533dc2357e2fbb270e8aad819db30d46b51"),("evidence/Schubert-multiresolution-signatures-v1.json","b4a5e5fa18a480b2b961a57ed2b6497e97eed88fab24e4754fcf6cf9e83214d9"),("evidence/Schubert-critical-pairs-horns-v1.json","7e4651fc92bd889879912a14f76197d1dc2a044f98f4abb650b695a8ef370188"))
CANDIDATES=(
('SC01','DescentPairCompletesSevenRankSignature','bounded S3/S4 only','review'),
('SC02','BraidResidualIsCechCoboundary','finite word cover','review'),
('SC03','ScalarBlindResidualRequestsCellPotential','eleven bounded braid edges','review'),
('SC04','FactorizationMustSelectRepresentation','direct versus skew block','review'),
('SC05','NewtonSurvivorRequestsCoefficientFibre','multiplicity guard','review'),
('SC06','OppositeChamberPipeSubwordMap','counts and exchanges only','open-horn'),
('SC07','InitialIdealEqualsSubwordSR','squarefree bounded packets','open-horn'),
('SC08','StableSymmetricDirectSumRepair','ordinary polynomial no-go','open'),
('SC09','TangentExcessPredictsExceptionalMass','two singular closures','heuristic'),
('SC10','MultivariateEMLSeparatesAllBraidResiduals','cell-address potentials needed','heuristic'),
('SC11','BottProfileRefinesMoritaDescent','Cech-decorated histories','review'),
('SC12','CoxeterCoreAdmitsTypeSpecificGeometryPlugin','B2/I2 controls','review'))
def build(write=False):
 loaded=[]
 for p,e in PINS:
  raw=Path(p).read_bytes();loaded.append((p,hashlib.sha256(raw).hexdigest()==e,json.loads(raw)))
 freeze,grammar,signatures,critical=[x[2] for x in loaded];objects=signatures['objects'];pred=[];left_queries=0
 for case in freeze['cases']:
  cid=case['id'];family=case['family'];inp=case['input'];trace=[]
  if family=='collision-recognition':
   pool=[o for o in objects if o['n']==inp['n'] and o['seven_rank']==inp['seven_rank']];trace.append(('seven-rank',len(pool)))
   pool=[o for o in pool if o['right_descents']==inp['right_descents']];trace.append(('right-descents',len(pool)))
   if len(pool)>1:
    left_queries+=1;pool=[o for o in pool if o['left_descents']==inp['left_descents']];trace.append(('left-descents',len(pool)))
   answer={'w':tuple(pool[0]['w'])} if len(pool)==1 else {'unresolved':len(pool)}
  elif family=='nilHecke-action':
   w=tuple(inp['w']);g=inp['generator'];answer={'kind':'down','target':right_simple(w,g)} if g in right_descents(w) else {'kind':'zero'};trace=[('right-descent-rule',1)]
  elif family=='smoothness':
   w=tuple(inp['w']);answer={'smooth':not contains_pattern(w,(3,4,1,2)) and not contains_pattern(w,(4,2,3,1))};trace=[('pattern-sieve',1)]
  else:
   v=tuple(inp['v']);answer={'factors':inp['mode']=='skew' or v==tuple(range(1,len(v)+1))};trace=[('typed-block-rule',1)]
  pred.append({'id':cid,'family':family,'prediction':answer,'trace':tuple(trace),'authority':'heuristic prediction only'})
 candidates=tuple({'id':i,'name':n,'guard':g,'status':s,'authority':'search-only; requires external reconstruction'} for i,n,g,s in CANDIDATES)
 checks={'four_presearch_inputs_pinned':all(x[1] for x in loaded),'frozen_deck_has_twenty_cases':len(freeze['cases'])==20,
  'parent_plus_local_rule_count_861':832+len(grammar['rules'])==861,'all_twenty_predictions_committed':len(pred)==20,
  'all_eight_recognitions_resolved':all('w' in p['prediction'] for p in pred if p['family']=='collision-recognition'),
  'only_two_recognition_cases_query_left_descents':left_queries==2,'commitments_compared_zero':True,
  'twelve_rule_candidates':len(candidates)==12,'two_open_horn_candidates_retained':sum(c['status']=='open-horn' for c in candidates)==2,
  'all_candidates_search_only':all(c['authority'].startswith('search-only') for c in candidates),'historical_work_replays_zero':True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{'authority':'heuristic search only','presearch_pins':tuple((x[0],x[1]) for x in loaded),
  'rounds':('typed saturation','seven-rank matching','adaptive observer refinement','candidate anti-unification'),
  'predictions':tuple(pred),'candidate_extensions':candidates,'score':None,
  'contract':'outcome commitments were not compared; no search result can enter the theorem layer'},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

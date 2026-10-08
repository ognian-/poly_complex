from pathlib import Path
import json,sys,hashlib
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
from theory357_literature import federate
from theory357_mechanisms import ReviewedMechanismService
D=Path(__file__).resolve().parent
assert not (D/'proposal-rounds.json').exists()
q=json.loads((D/'questions-before-construction.json').read_text())
s=ReviewedMechanismService()
queries={'376-eml-affine-jet':'exp log affine derivative DAG','376-fold-full-tail-history':'reversible history tail injective','t356-true-recorder':'reversible rule table recorder','hsi-polynomial-fibre-fold':'polynomial exponential quotient','eml-generator-activation':'2609.11210','eml-generator-laws':'2609.11210','eml-generator-dispatch':'floor payload dispatch','eml-raw-jet-execution':'shared DAG Hessian logarithm','recorder-simultaneous-routing':'box routing Hamiltonian','eml-flat-cutoff-compilation':'flat profiles cutoff derivative'}
states=[];rounds=[];sources=[]
for row in q['queries']:
 cid=row['commitment_id']
 objects={x['input_id']:{'category':'carrier','sort':x['research_sort'],'axes':{'coefficient':'R'},'evidence':x['evidence_refs'],'authority':'inherited receiver descriptor; no constructor/native cast'} for x in row['existing_receiver_inputs']}
 relations=[];guards={}
 if cid=='hsi-polynomial-fibre-fold':
  objects.update(fold={'category':'map','sort':'FiniteFibreFold','axes':{'coefficient':'N-positive'},'authority':'proposed receiver map not supplied'},law={'category':'operation','sort':'BinaryOperationLaw','axes':{'coefficient':'N-positive'},'authority':'declared target operation signature'})
  relations=[['folds_input_of','fold','law']]
  guards={x:'unknown' for x in ['positive-exponential-signature','polynomial-part-uniqueness','law-morphism','domain-preserved','exact-operation-tables','restricted-signature-declared']}
 state={'id':'T357.computation.'+cid,'question':row['original_question'],'objects':objects,'relations':relations,'guards':guards,'events':[],'branches':[],'source_versions':{},'budgets':{'checker':3,'manual':3,'index_contracts':64},'prospective_scope':'all10 root questions frozen before constructors; inherited suggestions disclosed; no first-origin credit'}
 pinned=s.pin_question(state);states.append(pinned)
 rounds.append({'commitment_id':cid,'strict':s.run(pinned,round_id=cid+'-first-strict'),'abductive':s.run(pinned,round_id=cid+'-first-abductive',allow_missing=True)})
 sources.append({'commitment_id':cid,'lexical_query':queries[cid],'result':federate(queries[cid],limit=2)})
 print(cid,'strict',len(rounds[-1]['strict'].get('proposals',[])),'source complete',flush=True)
(D/'states-before-construction.json').write_text(json.dumps({'states':states,'automatic_promotions':0},sort_keys=True,indent=2)+'\n')
(D/'proposal-rounds.json').write_text(json.dumps({'schema':'Theory357ComputationProposalRound-v1','rounds':rounds,'source_retrieval':sources,'automatic_promotions':0,'constructors_executed':0,'first_origin_credit':False},sort_keys=True,indent=2)+'\n')

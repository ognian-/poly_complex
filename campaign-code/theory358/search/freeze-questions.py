from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def ref(path):
 p=ROOT/path;return {'path':path,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
old=json.loads((ROOT/'campaign-code/theory357/computation/questions-before-construction.json').read_text())
questions={r['commitment_id']:r for r in old['queries']}
rows=[
('376-eml-affine-jet','raw-jet-execution','LiteralPrimitiveAnalyticDAG','DerivativeOrderRequest','differentiate','exp log shared DAG chain rule branch derivative'),
('376-fold-full-tail-history','recorder-routing','FiniteTaggedRecorder','TapeHistoryConfiguration','acts_on','reversible recorder history independent tail separation'),
('t356-true-recorder','recorder-routing','FiniteTaggedRecorder','FiniteBoxRoute','routed_by','reversible source rule table disjoint boxes Hamiltonian'),
('eml-generator-activation','activation-execution','LiteralPrimitiveAnalyticDAG','PositiveRealChart','defined_on','activation generating exponential logarithm reconstruction chart'),
('eml-generator-laws','generator-laws','TransportedDifferenceLaw','RetainedInverseChart','transported_by','generating primitive inverse invariant cosine arccos reciprocal'),
('eml-generator-dispatch','dispatch-execution','RetainedFloorPayloadDispatch','FiniteTaggedRecorder','compared_with','floor payload dispatch recorder conjugacy state'),
('eml-raw-jet-execution','raw-jet-execution','LiteralPrimitiveAnalyticDAG','DerivativeOrderRequest','differentiate','shared DAG exact derivative Hessian logarithm'),
('recorder-simultaneous-routing','recorder-routing','FiniteTaggedRecorder','FiniteBoxRoute','routed_by','Hamiltonian simultaneous routing boxes prism chain'),
('eml-flat-cutoff-compilation','smooth-cutoff-execution','FlatSmoothCutoff','LiteralPrimitiveAnalyticDAG','localizes','flat cutoff effective derivative factorial Gamma Mellin'),
]
plans=[];states=[]
for cid,record,sa,sb,rel,query in rows:
 path='campaign-code/theory357/computation/'+record+'.json';payload=json.loads((ROOT/path).read_text())
 qa=questions[cid]
 # Explicit actual supplied record occurrences. Auxiliary roles are declared probe requests, not source-derived mathematical objects.
 a={'category':'carrier','sort':sa,'axes':{'coefficient':'R','source_version':'357'},'data':payload,'source_ref':ref(path),'authority':'frozen supplied native output; inherited proof authority only'}
 b={'category':'request','sort':sb,'axes':{'coefficient':'R','source_version':'357'},'data':{'order':2,'allow_branch_change':False} if sb=='DerivativeOrderRequest' else {'preserve_full_tail':True,'original_receiver_adapter_supplied':False},'authority':'literal receiver question/request, no inferred producer'}
 if sb=='LiteralPrimitiveAnalyticDAG':
  p='campaign-code/theory357/computation/raw-jet-execution.json';b={'category':'carrier','sort':sb,'axes':{'coefficient':'R','source_version':'357'},'data':json.loads((ROOT/p).read_text()),'source_ref':ref(p),'authority':'frozen supplied native output'}
 state={'id':'T358.search.'+cid,'question':qa['original_question'],'objects':{'receiver':a,'request':b},'relations':[[rel,'receiver','request']],'guards':{'native-original-poly-comparison':'unknown','source-card-cast':'refuted'},'events':[],'branches':[],'source_versions':{},'budgets':{'checker':3,'manual':3,'index_contracts':64}}
 states.append(state)
 plans.append({'commitment_id':cid,'original_question':qa['original_question'],'original_completion_test':qa['original_completion_test'],'state_id':state['id'],'first_lexical_query':query,'target_role_pair':[sa,sb],'typed_trigger_relation':rel,'declared_role_authority':'actual inherited native payload and literal receiver request; missing mathematical map remains missing','decisive_probe':'inspect bound native payload, execute declared local producer on literal inputs, test a hostile bound/branch or supplied mismatch, preserve unmatched original receiver obligations','allowed_variants':'explicit child branch with parent comparison obligation; cannot cast a request to the desired constructor','source_budget':3,'checker_budget':3,'manual_budget':3})
for name,data in [('questions-before-proposals.json',{'schema':'Theory358ProspectiveMechanismQuestions-v1','questions':plans,'first_origin_credit':False,'exposure':'inherited357 conclusions known; no new358source/proposal selection before freeze','automatic_promotions':0}),('states-before-proposals.json',{'schema':'Theory358ProspectiveMechanismStates-v1','states':states,'automatic_promotions':0})]:
 p=D/name
 if p.exists():raise RuntimeError('prospective freeze exists')
 p.write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
refs=[ref(str(p.relative_to(ROOT))) for p in D.glob('*before-proposals.json')]
(D/'prospective-freeze.json').write_text(json.dumps({'schema':'Theory358ProspectiveSearchFreeze-v1','questions':9,'source_conditioned_runs':0,'new_source_reads':0,'refs':refs,'automatic_promotions':0},sort_keys=True,indent=2)+'\n')
print(json.dumps(refs,indent=2))

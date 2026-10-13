from pathlib import Path
import json,sys,runpy,subprocess,hashlib,time
D=Path(__file__).parent;sys.path.insert(0,'apoly');from reviewed_frontier_qualified import QualifiedReviewedFrontier
queries=[
('return36','For branchings 3,2,3,2 at a retained return prefix, compute the conditional cylinder Laplacian and test every Haar eigenspace.','t393-conditional-path-laplacian',{'schema':'Theory393ConditionalLaplacianInput-v1','branching':[3,2,3,2],'cycle_length':3,'conditioning':'retained-start-return-prefix','operator':'source-cylinder-s2'},False),
('return48','For a four-colour return tree with branchings 4,2,3,2 and unit conditional mass, is the ordered Haar basis a complete eigenbasis of the source cylinder operator?','t393-conditional-path-laplacian',{'schema':'Theory393ConditionalLaplacianInput-v1','branching':[4,2,3,2],'cycle_length':3,'conditioning':'retained-start-return-prefix','operator':'source-cylinder-s2'},False),
('physical','Use a conditional return-prefix cylinder Laplacian as the original physical global generator, with no itinerary map.','t393-conditional-path-laplacian',{'schema':'Theory393ConditionalLaplacianInput-v1','branching':[3,2,3,2],'cycle_length':3,'conditioning':'global-physical-law','operator':'source-cylinder-s2'},True),
('dpp13','Condition the six-cell gasket harmonic determinantal projection on cells 1 and 3, retaining both the exact law and boundary commutator.','t393-conditional-dpp-chain-checker',{'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[1,3]},False),
('dppbool','Condition the six-cell gasket DPP on a boolean selected cell and report whether the receiver accepts that index.','t393-conditional-dpp-chain-checker',{'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[True]},True),
('periodface','Classify strict interior minimizing sectors of the anisotropic Work2 radius using the 85 periods, without supplying the next KKT face. ',None,None,False),
('c0galois','Does the actual transported Galois divided-target twist act uniformly on the decaying Ainf sequence module, retaining omega coordinates?',None,None,False),
('cup','Compose an even power and a cubic power of the signed torus cells while retaining the coefficient character change and cup homotopy.',None,None,False)]
# literal known schemas read, but choices/question wording and checker budget freeze precede retrieval.
a=json.load(open('campaign-code/theory393/integral-history/laplacian-positive-input-v1.json'));b=json.load(open('campaign-code/theory393/root/experiments/dpp-changed-input-v1.json'))
for j,row in enumerate(queries):
 id,q,sid,z,hostile=row
 if sid=='t393-conditional-path-laplacian':z=dict(a,branching=z['branching'],conditioning=z['conditioning'],operator=z['operator'])
 elif sid=='t393-conditional-dpp-chain-checker':z=dict(b,selected_cells=z['selected_cells'])
 queries[j]=(id,q,sid,z,hostile)
def pin(p):p=Path(p);x=p.read_bytes();return dict(path=str(p),sha256=hashlib.sha256(x).hexdigest(),bytes=len(x))
freeze=dict(schema='Theory394Source23UnseenQuestions-v1',source_action=23,queries=[dict(id=id,question=q,eligible_service=sid,input=z,hostile=hostile)for id,q,sid,z,hostile in queries],policies=['qualified-literal-overlap','fixed-statement-IDF'],per_policy_exact_receiver_probe_budget=16,top_k=2,source_families=4,temporal_holdout='393 conditional Laplacian/DPP absent from392corpus previously evaluated',lineage_holdouts=['conditional-cylinders','gasket-DPP'],training_examples=0,unseen_definition='Literalquestions frozen beforethisretrieval; authorknowscampaigncontext; no independentfirstoriginorstatisticalclaim.',configuration=pin('theory393-search-current-v2.json'),automatic_promotions=0)
(D/'source23-unseen-questions-v1.json').write_text(json.dumps(freeze,indent=2)+'\n')
owner=QualifiedReviewedFrontier(json.load(open('theory393-search-current-v2.json')));helper=runpy.run_path('campaign-code/theory393/review-runtime/statement_proposal_v1.py');results=[]
for id,q,sid,z,hostile in queries:
 for policy in freeze['policies']:
  raw=owner.query(q,2)if policy=='qualified-literal-overlap'else helper['propose'](owner,q,2)
  rows=raw['matches'];probes=[]
  for j,hit in enumerate(rows):
   row=hit.get('record',hit);rid=row.get('id',hit.get('id'));links=row.get('callable_services',[])
   textlinks=json.dumps(links);eligible=sid is not None and sid in textlinks
   pr=dict(record_id=rid,actual_receiver=row.get('actual_receiver'),guards=row.get('guards'),explicit_bindings=links,eligible_service=sid if eligible else None,probe_budget_used=1,native_ports=0,guard_retained=True)
   if eligible:
    inp=D/('source23-input-'+id+'.json');inp.write_text(json.dumps(z)+'\n');cmd=['python3','apoly/checked_source_service_qualified.py','execute',sid,'--input',str(inp)];start=time.monotonic();p=subprocess.run(cmd,text=True,capture_output=True,timeout=20);output=json.loads(p.stdout or p.stderr);pr.update(actual_subprocess=True,returncode=p.returncode,output=output,elapsed=time.monotonic()-start,status='hostile-guard-tested'if hostile else'eligible-separately-callable-check-executed')
   else:pr.update(actual_subprocess=False,status='written-or-partial-only; noeligible suppliedreceiverbinding')
   probes.append(pr)
  results.append(dict(question_id=id,policy=policy,raw_retrieval=raw,probes=probes));print(id,policy,[p['record_id']for p in probes],[p['actual_subprocess']for p in probes],flush=True)
owner.verify();owner.close()
summary={p:dict(exact_receiver_probes=sum(len(r['probes'])for r in results if r['policy']==p),actual_service_calls=sum(x['actual_subprocess']for r in results if r['policy']==p for x in r['probes']),native_calls=0)for p in freeze['policies']}
out=dict(schema='Theory394Source23CorrectedReceiverComparison-v1',questions=pin(D/'source23-unseen-questions-v1.json'),results=results,metrics=summary,automatic_promotions=0,effective_independent_question_families=4,training_effective_sample_size=0,policy='FrozenuntrainedIDFproposal; nolearnedweightsorRLreadiness.',bounds='Exact receiver probes haveequalallocated/usedbudgets;actualsubprocesscounts may differ. Corrected393receiverrecordsandmandatoryguards retained. Thesecontextinformedquestionsdonotestablish generalrankinggain.',remaining='Independent reviewer must inspect semantic relevance; missing originalphysical/globalcoherence/sectiontopology mapsremainmissing; no stoppedSourcequery usedasnopaththeorem.')
(D/'source23-corrected-receiver-comparison-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')

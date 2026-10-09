import json,gzip,hashlib,re
from pathlib import Path
from copy import deepcopy
R=Path(__file__).resolve().parents[3]
def read(p):
 raw=(R/p).read_bytes();return json.loads(gzip.decompress(raw)if p.endswith('.gz')else raw)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
scope=read('campaign-code/theory363/execution-scope-v1.json');book=deepcopy(read('theory363-discovery-candidates-v6.json'))
review='campaign-code/theory363/review/math/manifest-v1.json';assert read(review)['automatic_promotions']==0
coverage='campaign-code/theory363/discovery-prep/sealed-v3/execution-coverage-v1.json';assert read(coverage)['status']=='PASS'
proofs={'geometry':'campaign-code/theory363/geometry/manifest-v1.json','rdic':'campaign-code/theory363/rdic-density/manifest-v2.json','work2':'campaign-code/theory363/work2-fold/manifest-v1.json'}
local=[
'Actual root and conic images are in the same free compact H3 and jointly generate it by 3H+2H=H, under the retained Theory361 physical comparison; PD blowdown uses b_!, not b^*. Native markings remain missing.',
'All five literal coordinate collar charges give surjective mod3 Kummer character; its kernel admits chosen actual affine collar lifts retaining compact image. This method obstruction is not a global no-lift theorem.',
'Actual finite-dimensional conic motive and source nilpotence exponent4369 yield exact rational Chow conjugacy to the existing hyperplane pi3, then actual h1(E5)(-1) graph isomorphism. Integral/marked/deck/standing maps remain separate.',
'Entire balanced opposite-sign thirteen-parameter two-star family has exact global modular radius max(T/8,(T+abs(D))/14) under T+abs(D)<=1/2, proved by all84 new cut witnesses and global closed integral duals.',
'Actual full-metric joint heat CP reset minorization gives positive nonoptimal original-clock complete finite-ancilla entropy decay with c=integral eta(t)(1-exp(-3qt))^4k(t)dt; no infinite-first-moment differentiation. Quantitative kernel floor and infinite/unbounded domains remain pending.',
'Actual nonlinear dimension-three Nambu eight-tensor has N9 versus printedN6 hostile and a localized precision-aware second-jet algebraic EML map. Global/nonorientable/noncommuting/native adapters remain open.',
'Actual selected Gamma object has state/Jacobian/Mellin/expectation-Stein maps; actual selected original clock has normalized Laplace difference and density-free weighted Stein identity on exponential tests, with infinite mean retained.',
'All-N regular integral Heisenberg quotients retain PBW through N and exact raising-depth ideals; actual F14 Fox maps and presentation2-complex D1D2 retain central/nonabelian syzygies and coefficient2 exterior torsion. Higher native/flatness/3cell debts persist.',
'Complete named half-line recorder table has all14592 branches and an actual full-tail inverse with right-neighbor history, plus retained affine jets. Source376 differential/native/observer maps remain separate.',
'Source term-content HSI quotient retains polynomial summands but cannot be cast to a value-faithful real inverse receiver; x^x versus2x^x at4 is a typed hostile. A richer operation-compatible observer remains pending.',
'Actual two smooth unequal-rate noncommuting Pauli modes give exact restricted entropy and full mixed BKM surface. Real-analytic unique continuation and actual normalized metric retained; no global optimum/numerical modes inferred.',
'Actual retained F=Cx^(ax+b) yields log through declared differentiation/rational operations/constants and exp through actual log inverse on its correct chart. No cubic-only or general EML completeness inferred.',
'Corrected directip prime-grid proof reconstructs constant-free polynomial-summand separation, preserving the printed doubled-p and missing(d+1)^d bound errors. Full unital/Wilkie/real-quotient classification remains source-scoped.'
]
assert len(local)==len(book['facets'])==13
parentids=set(scope['carried_commitment_ids'])
# Preserve complete role packets and their additional parent/falsifier/watch facets as root-qualified data.
geo=read('campaign-code/theory363/geometry/advisory-packet-v1.json')['families'];rdic=read('campaign-code/theory363/rdic-density/advisory-packet-v1.json')['findings'];wk=read('campaign-code/theory363/work2-fold/advisory-packet-v1.json')['results']
matched=[geo[0],geo[1],geo[2],wk[0],rdic[0],rdic[2],rdic[3],wk[1],wk[2],None,rdic[1],wk[3],wk[4]]
for f,result,a in zip(book['facets'],local,matched):
 f.update(status='partial',current_local_result=result,root_adjudication=pin('theory363-main-integration.md'),automatic_promotions=0)
 if a:
  f['full_advisory_proposal_preserved']=deepcopy(a)
  f['parents']=list(dict.fromkeys(f['parents']+a.get('parents',a.get('parent_ids',[]))))
  f['guards']=list(dict.fromkeys(f['guards']+[str(v)for v in a.get('guards',[])]))
 assert set(f['parents'])<=parentids
 f['watch_inputs']=list(dict.fromkeys(f['watch_inputs']+['theory363-publication.json','theory363-question-context-v1.json','theory363-source-context-manifest-v1.json']))
book.update(schema='Theory363RootAdjudicatedDiscoveryFacets-v7',parent=pin('theory363-discovery-candidates-v6.json'),adjudicated_by='root',adjudication='Root admits bounded local results under stated imported premises; full parent questions remain partial',status='root-adjudicated bounded local inputs; publication next',mathematical_promotions=0,root_written_admission=True,new_local_facets=13,new_parent_incidences=sum(len(f['parents'])for f in book['facets']),mathematical_evidence=[pin('theory363-main-integration.md'),pin(review),*[pin(p)for p in proofs.values()]])
write('theory363-discovery-candidates-v7.json',book)
pack=read('campaign-code/theory363/root/parent-mechanism-review-v1.json');by={r['commitment_id']:r for r in pack['rows']};assert len(by)==63
rows=[]
for old in scope['questions']:
 cid=old['commitment_id'];r=by[cid];f=[f for f in book['facets']if cid in f['parents']]
 finding='Fresh actual current-source operand query exposes the preserved mechanism proposals and exact source guards; ranking and source proximity supply no missing receiver map. The original receiver question remains '+old['exact_missing_operand']
 row=dict(commitment_id=cid,question=old['question'],completion_test=old['completion_test'],original_registered_next_action=old['original_registered_next_action'],full_opening_record=dict(scope=pin('campaign-code/theory363/execution-scope-v1.json'),json_pointer='/questions/'+str(len(rows))),prospective_search=pin(r['raw_path']),source_mechanisms=r['mechanisms'],source_finding=finding,actual_new_advances=[x['current_local_result']for x in f],receiver_local_adjudication='Root admits only the explicitly attached bounded mathematical inputs from their complete proofs and independent reconstruction. '+finding,authority='Root receiver-local written proofs, selective generic formal kernel, exact computational controls and separate source-scoped proposals; broader full question partial',status='partial',adjudicated_by='root',automatic_promotions=0,attached_new_facets=f,retained_guards=old['retained_guards'],source_ids=old['source_ids'],watch_inputs=old['watch_inputs'],watch_lines=old['watch_lines'],exact_missing_operand=old['exact_missing_operand'],next_action=old['next_action']+' Consume every attached new bounded result and pursue its full retained residuals; integrate local completed tests instead of repeating fixtures.',remaining_full_question=old['remaining_full_question'],proofs=[pin('theory363-main-integration.md')]if f else [],full_parent_closed=False,native_producer_inferred=False)
 rows.append(row)
write('theory363-commitment-adjudication-v1.json',dict(schema='Theory363RootCommitmentAdjudication-v1',adjudicated_by='root',automatic_promotions=0,scope=pin('campaign-code/theory363/execution-scope-v1.json'),full_parent_closures=0,rows=rows,new_parent_attached_facets=book['facets'],prospective_coverage=pin(coverage),mathematical_evidence=book['mathematical_evidence'],postchange_queries_pending=True))
write('theory363-question-context-v1.json',dict(schema='Theory363ExactQuestionContexts-v1',authority='Complete original question, action, source and guarded receiver contexts; no inferred producer',scope=pin('campaign-code/theory363/execution-scope-v1.json'),complete_contexts=pin('campaign-code/theory363/discovery-prep/complete-contexts-v2.json.gz'),automatic_promotions=0,rows=[{k:r[k]for k in ('commitment_id','question','completion_test','original_registered_next_action','full_opening_record','retained_guards','source_ids','watch_inputs','watch_lines','exact_missing_operand','remaining_full_question','authority','automatic_promotions')}for r in rows]))
ledger=R/'discovery-frontier/commitments-v1.jsonl';n=len(ledger.read_bytes().splitlines());e=dict(schema='ResearchCommitmentEvent-v1',sequence=n+1,event='change',scope_id=scope['scope_id'],reason='Root admits all bounded Theory363 local proofs with independent review, retains variance/source corrections and all unfinished adapters; every changed watch requires actual after-activation queries.',evidence=[pin('theory363-discovery-candidates-v7.json')],changes=dict(commitment_ids=sorted({p for f in book['facets']for p in f['parents']}),inputs=[f['facet_id']for f in book['facets']],lines=['poly','compiler','hodge','ricci','rdic','gamma','foxh','work2','group','object-per-dimension','eml','fold','recorder','search']),persistent_candidate_extensions=book['facets'],automatic_promotions=0)
with ledger.open('a')as s:s.write(json.dumps(e,sort_keys=True)+'\n')
print('Root admitted13 bounded facets/63 guarded question contexts; event',n+1)

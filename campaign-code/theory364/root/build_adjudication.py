import json,gzip,hashlib
from pathlib import Path
from copy import deepcopy
R=Path(__file__).resolve().parents[3]
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
scope=read('campaign-code/theory364/execution-scope-v1.json');parentids=set(scope['carried_commitment_ids'])
geo=read('campaign-code/theory364/geometry/advisory-packet-v2.json')['families']
rd=read('campaign-code/theory364/rdic-density/advisory-packet-v1.json')['findings']
wk=read('campaign-code/theory364/work2-fold/advisory-packet-v1.json')['results']
extra=[]
def add(fid,q,advisory,tests,watch):
 extra.append(dict(facet_id=fid,question=q,parents=advisory['parents'],tests=tests,guards=advisory['guards'],watch_query=watch,watch_inputs=['theory364-publication.json','theory364-source-context-manifest-v1.json'],status='accepted pending root mathematical admission',authority='Fresh persistent receiver-local research facet',automatic_promotions=0))
add(geo[2]['facet_id'],geo[2]['question'],geo[2],['Prove actual rational graph span and balanced middle tensor kernel, preserving field descent and graded signs.','Guard literal pair arity and target coefficients; pursue actual329/octic/KS correspondence, native port and integral/effective kernel.'],'actual Fermat graph Hodge tensor compiler balanced CM pair cycles')
add('t364-positive-cut-FoxH-clock-mixture','Can the exact original-clock cut law yield positive FoxH mixtures for all u through guarded convolution, and can that mixture be compiled into a finite native FoxH producer?',rd[2],['Prove thin-time Stieltjes positivity and rate normalization, retain principal branch and all-u convolution.','Keep alternative Gamma-Dirichlet proof and distinguish positive mixture from a single finite-parameter Gamma-ratio kernel.'],'original clock positive cut exponential FoxH mixture convolution')
add('t364-native-graph-Heisenberg-higher-receiver','Can the actual41/54 Work2 graph receive genuine disks and a third cell, and can its changed integral K(Heis,1) receiver be compared with the original cubical polynomial/exterior complexes?',wk[1],['Retain all marked native tree/chord paths, literal relation disks and full third attaching map.','Prove integral homology and preserve changed-carrier/nonflat coefficient variance; supply original receiver comparison.'],'native Work2 graph Heisenberg higher disks third cell comparison')
add('t364-real-EML-threejet-family','How far does actual raw three-jet recovery of C exp(cx)x^(ax+b), its Q-second-derivative criterion and marked log/exp inverse extend toward the original EML generator classification?',wk[3],['Recover real a,b,c from actual3jets and retain F(1) as scale with named basepoint.','Prove positive C4 family criterion and log inverse chart, then pursue other families and native primitive realization.'],'real EML raw three jet primitive log exp family')
add('t364-analytic-germ-operation-congruence','Can faithful infinite analytic germ equality supply an operation-compatible original EML/Fold receiver while retaining unit division, inverse branches and honest algorithmic boundaries?',wk[3],['Use equality of ALL Taylor coefficients, unit germs with nonzero basepoint value and branch-marked nonzero-derivative inverses.','Reject finite-jet derivative congruence; pursue effective equality/originalpoly operation maps.'],'analytic germ faithful operation congruence unit division inverse branch')
add('t364-unital-HSI-enriched-Fold-boundary','How can full unital HSI polynomial-content provenance compare with the enriched real analytic receiver and its actual Wilkie identity without identifying distinct equivalences?',wk[3],['Read and retain full unital source signature and source-scoped normal-form premises.','Prove actual positive-real common-factor identity, preserve x^1 and exp(log x) controls, then construct a guarded content/operation comparison.'],'unital HSI Wilkie polynomial content enriched real Fold germ')
write('campaign-code/theory364/root/extended-persistent-questions-v1.json',dict(schema='Theory364AdditionalDiscoveredQuestions-v1',facets=extra,automatic_promotions=0))
ledger=R/'discovery-frontier/commitments-v1.jsonl';events=[json.loads(s)for s in ledger.read_bytes().splitlines()];assert events[-1]['sequence']==569
e=dict(schema='ResearchCommitmentEvent-v1',sequence=570,event='change',scope_id=scope['scope_id'],reason='Persist every additional graph tensor, positive FoxH, actual graph higher, real EML, germ and unital Fold discovery before root admission.',evidence=[pin('campaign-code/theory364/root/extended-persistent-questions-v1.json')],changes=dict(commitment_ids=sorted({p for f in extra for p in f['parents']}),inputs=[f['facet_id']for f in extra],lines=['compiler','hodge','foxh','gamma','work2','group','eml','fold']),persistent_candidate_extensions=extra,automatic_promotions=0)
with ledger.open('a')as s:s.write(json.dumps(e,sort_keys=True)+'\n')
facets=deepcopy(read('theory364-discovery-candidates-v1.json')['facets'])
for p in ['geometry-persistent-questions-v1.json','additional-persistent-questions-v1.json','history-persistent-question-v1.json','araki-persistent-question-v1.json','joint-prism-persistent-questions-v1.json','nambu-persistent-questions-v1.json','stein-persistent-question-v1.json','extended-persistent-questions-v1.json']:
 facets+=deepcopy(read('campaign-code/theory364/root/'+p)['facets'])
assert len(facets)==19 and len({f['facet_id']for f in facets})==19
matches=[rd[2],geo[0],geo[1],rd[0],wk[0],wk[1],wk[2],rd[1],geo[3],wk[2],rd[4],rd[5],rd[3],geo[2],rd[2],wk[1],wk[3],wk[3],wk[3]]
local=[
'Actual original clock Z=Gamma(u/2)*GEM-Dirichlet scale has positive smooth density, exact original/selected maximal moment strips, quantitative finite sampling and marked Jacobians; infinite mean/state/native guards retained.',
'Actual Fermat pi3 has exact rational81-character Chow decomposition and50 CM matrix graph cycles, with field/transpose/integral marks distinct.',
'Actual line-stabilizer9 average is repaired by degree8737 Hermite polynomial and a retained rational equivariant Chow conjugacy; raw average need not be idempotent.',
'Actual graph metric gives explicit Ricci/diameter/Harnack heat floor and positive nonoptimal original-clock complete entropy constant c0.',
'Entire unequal14-amplitude opposite-star cone has sharp four-dual radius with all159 necessary native boundary witnesses and24 genuinely new unequal vertices.',
'Actual untruncated Z[Heis] mapping-torus resolution1,3,3,1 has a genuine third cell; H3 after every B_N coefficient change is Delta^N/Delta^(N+1), proving nonflatness.',
'Two actual admitted histories have different radix codes but equal untruncated Heisenberg products; no deeper PBW quotient restores lost order.',
'Same actual original-clock semigroup decays Araki relative entropy for normal states with arbitrary von Neumann ancillas; finite initial entropy and spatial expectation retained, smooth trace production separate.',
'Joint ordered normal-torus cancellations give compact-class-preserving integral singular affine lifts for all actual H1(S,Z), including psi-nonzero classes; T/native84/MHS maps remain missing.',
'Actual branch161 supplies a compensated smooth simplex prism, endpoint floor controls, local metric distortion and finite-horizon precision; chosen-force equation and intermediate charts remain guarded.',
'Orientation-valued eight-block pairing gives global scalar16 density functional, positive repeated real block and N18 versus source-degree15 separator on actual carriers.',
'Ordered Pauli product violates alternation and symmetrization violates Leibniz; these two noncommutative Nambu candidate adapters are rejected, no universal impossibility theorem.',
'Original exponential tests characterize the actual law among all probabilities without a first moment; selected weighted tests characterize probabilities with finite inverse selection weight.',
'Actual graph pair cycles and hyperplanes span all rational Hodge classes on powers of named Fermat X; rank54 on X² and3750 on four middle slots, corrected pair guard and graded signs retained.',
'Thin-time original-clock Stieltjes cut gives a positive exponential/FoxH kernel mixture, arbitrary u by convolution; alternate proof retained, no single finite-parameter FoxH claim.',
'Actual41/54 native graph with14 disks and one genuine third cell gives a changed integral K(Heis,1) receiver with homology1,2,2,1; original cubical complex is separate.',
'Broader real positive primitive C exp(cx)x^(ax+b) has actual3jet a,b,c recovery and Q-second-derivative family criterion; a!=0 supplies marked log then inverse exp.',
'All-Taylor analytic germs give faithful partial-operation congruence with unit division and branch-marked nonzero-derivative inverse; finite jets and decidable/native equality remain separate.',
'Actual positive-real Wilkie identity is reconstructed with full unital signature controls; source full normal-form classification and richer polynomial-content comparison remain pending.'
]
for f,a,result in zip(facets,matches,local):
 f.update(status='partial',current_local_result=result,root_adjudication=pin('theory364-main-integration.md'),full_advisory_proposal_preserved=deepcopy(a),automatic_promotions=0)
 f['parents']=list(dict.fromkeys(f['parents']+a['parents']));assert set(f['parents'])<=parentids
 f['guards']=list(dict.fromkeys(f['guards']+a.get('guards',[])+['Unit germ means nonzero value at named basepoint where division is used','Written symbolic recipes do not imply native operational ports']))
 f['remaining_operands']=deepcopy(a.get('remaining_operands',a.get('residuals',[a.get('residual','Actual full parent receiver maps remain pending')])))
 f['watch_inputs']=list(dict.fromkeys(f['watch_inputs']+['theory364-question-context-v1.json']))
proofs=['campaign-code/theory364/geometry/manifest-v2.json','campaign-code/theory364/rdic-density/manifest-v2.json','campaign-code/theory364/work2-fold/manifest-v1.json','campaign-code/theory364/review/math/manifest-v1.json','campaign-code/theory364/root/graph_pair_guard.py','campaign-code/theory364/root/graph-pair-guard-receipt-v1.json']
assert read(proofs[3])['automatic_promotions']==0
coverage='campaign-code/theory364/discovery-prep/sealed-v1/execution-coverage-v1.json';assert read(coverage)['status']=='PASS'
book=dict(schema='Theory364RootAdjudicatedDiscoveryFacets-v2',parent=pin('theory364-discovery-candidates-v1.json'),facets=facets,adjudicated_by='root',status='Root admitted bounded new local inputs; broad questions partial',automatic_promotions=0,new_local_facets=19,new_parent_incidences=sum(len(f['parents'])for f in facets),root_written_admission=True,mathematical_evidence=[pin('theory364-main-integration.md'),*[pin(p)for p in proofs]])
write('theory364-discovery-candidates-v2.json',book)
by={r['commitment_id']:r for r in read('campaign-code/theory364/root/parent-mechanism-review-draft-v1.json')['rows']};assert len(by)==63
rows=[]
for old in scope['questions']:
 cid=old['commitment_id'];r=by[cid];fs=[f for f in facets if cid in f['parents']]
 finding='Fresh actual prospective operand search exposed the preserved source mechanisms and guards. Receiver mismatch or a missing map stays a research question. The original exact missing operand is: '+old['exact_missing_operand']
 row=dict(commitment_id=cid,question=old['question'],completion_test=old['completion_test'],original_registered_next_action=old['original_registered_next_action'],full_opening_record=dict(scope=pin('campaign-code/theory364/execution-scope-v1.json'),json_pointer='/questions/'+str(len(rows))),prospective_search=pin(r['raw_path']),source_mechanisms=r['mechanisms'],source_finding=finding,actual_new_advances=[f['current_local_result']for f in fs],receiver_local_adjudication='Root accepts only the guarded local inputs in full proofs and independent review. '+finding,authority='Root written receiver-local mathematics plus independent exact controls; source suggestions separately scoped',status='partial',adjudicated_by='root',automatic_promotions=0,attached_new_facets=fs,retained_guards=old['retained_guards'],source_ids=old['source_ids'],watch_inputs=old['watch_inputs'],watch_lines=old['watch_lines'],exact_missing_operand=old['exact_missing_operand'],next_action=old['next_action']+' Consume new local inputs, preserve all residuals and use changed producers to reopen guarded questions.',remaining_full_question=old['remaining_full_question'],proofs=[pin('theory364-main-integration.md')]if fs else [],full_parent_closed=False,native_producer_inferred=False)
 rows.append(row)
write('theory364-commitment-adjudication-v1.json',dict(schema='Theory364RootCommitmentAdjudication-v1',adjudicated_by='root',automatic_promotions=0,scope=pin('campaign-code/theory364/execution-scope-v1.json'),full_parent_closures=0,rows=rows,new_parent_attached_facets=facets,prospective_coverage=pin(coverage),mathematical_evidence=book['mathematical_evidence'],postchange_queries_pending=True))
write('theory364-question-context-v1.json',dict(schema='Theory364ExactQuestionContexts-v1',authority='Complete original questions, tests, actions, guards and physical source identity; no inferred producer',scope=pin('campaign-code/theory364/execution-scope-v1.json'),complete_contexts=pin('campaign-code/theory364/discovery-prep/complete-contexts-v1.json.gz'),automatic_promotions=0,rows=[{k:r[k]for k in ('commitment_id','question','completion_test','original_registered_next_action','full_opening_record','retained_guards','source_ids','watch_inputs','watch_lines','exact_missing_operand','remaining_full_question','authority','automatic_promotions')}for r in rows]))
e=dict(schema='ResearchCommitmentEvent-v1',sequence=571,event='change',scope_id=scope['scope_id'],reason='Root admits bounded new mathematical inputs, preserves independent pair/unit corrections and every full parent question; actual current4 postchange watches required.',evidence=[pin('theory364-discovery-candidates-v2.json')],changes=dict(commitment_ids=sorted({p for f in facets for p in f['parents']}),inputs=[f['facet_id']for f in facets],lines=['poly','compiler','hodge','ricci','rdic','gamma','foxh','work2','group','object-per-dimension','eml','fold','recorder','search']),persistent_candidate_extensions=facets,automatic_promotions=0)
with ledger.open('a')as s:s.write(json.dumps(e,sort_keys=True)+'\n')
print('Root admitted19 bounded facets with all63 complete original question contexts; ledger571')

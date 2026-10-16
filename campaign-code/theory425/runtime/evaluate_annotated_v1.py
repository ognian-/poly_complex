"""Explicit manual contracts, equal budgets and actual whole-family exclusions."""
from common_v1 import *
import re,sys,copy
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
protocol=read(D/'prospective-protocol-v1.json');old=read(protocol['frozen_registry']['path'])['records']
owner=QualifiedReviewedFrontier(read('theory424-search-current-v1.json'))
docs=[owner.current_view(r)for r in owner._records]+read(D/'unannotated-holdout-corpus-v2.json')['rows']
from resolve_contract_documents_v1 import restore
docs,restored=restore(docs,old)
# Reuse frozen ranking/check predicates, not their top-level experiment writes.
source=(D/'evaluate_unannotated_v2.py').read_text();code=source[source.index('def tokens('):source.index('# Finish and persist')];exec(compile(code,str(D/'evaluate_unannotated_v2.py'), 'exec'))
questions=copy.deepcopy(protocol['questions'])
questions[4]['receiver']='actual-A5-and-J7-Z3-FV';questions[4]['partial']=[]
questions[4]['qualification']='Exact joint receiver replaces the earlier coarse A5 tag. Old A5 output remains a documented useful subreceiver partial, never a joint completion.'
artifacts=[
 ['campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json','campaign-code/theory425/root/ns-old-loop-saturation-output-v1.json','campaign-code/theory425/root/ns-geometric-comparison-v1.md'],
 ['campaign-code/theory425/integral-history/signed22-filler-v1.json'],
 ['campaign-code/theory425/analytic/octic-transport-output-v1.json'],
 ['campaign-code/theory425/analytic/entropy-ac-output-v1.json',str(D/'quantum-support-probe-v1.json')],
 [str(D/'joint-crystalline-precision60-v1.json'),'campaign-code/theory425/geometry/high-precision-FV-output-v1.json'],
 ['campaign-code/theory425/integral-history/work2-degeneracy-v1.json']]
guards=[
 ['Actual six-loop rational span in geometric98','Canonical rational coefficients; exact coordinate integrality required','Half all six integral; half A-only rejected','No chain homotopies or original84/K3 maps'],
 ['Original integral signed22 d3 kernel','1206 integer input coordinates,768 integer output','Exact original d3 and d4 verified','No native-composable port'],
 ['Actual selected x2 forms and retained two-sheet radial cycle','rho/base in [1/8,2] canonical denominator<=256;k0,1,2','k0 total period constant; multiplier may vary','Multiplier is not full Gauss-Manin'],
 ['Actual81head-UHF QMS','Fixed finite ancilla and its conserved reference support','Normal finite initial relative entropy','Omitted-tail2^-n L_D retained','All-state AC is a written proof, not unbounded generator trace'],
 ['Both target curves y2=x5-1 and y2=x7-1','Prime3,precision60,named integral Cech bases,cup-2J','Reduced pinned98/75 computations with all-tail proof','No actual AS3 or original95 comparison'],
 ['Original85equations324variables','Retained weighted ray and exact interval only','202release valid,18negative dual forbids release','All81sectors and80gaps verified','Notfull84parameterfan']]
new=[]
for i,q in enumerate(questions):
 doc=next(r for r in docs if r['id']==q['id'])
 new.append(dict(id='t425-producer-'+q['id'].removeprefix('t425-review-question-'),campaign=425,family=q['family'],receiver=q['receiver'],outputs=[q['target']],summary=q['query'],guards=guards[i],missing=q['residual'],evidence=[pin(p)for p in artifacts[i]],record_refs=[dict(id=q['id'],record=ref(D/'unannotated-holdout-corpus-v2.json','/rows/'+str(i)))],authority='Manually annotated receiver-local contract; mathematical authority in sealed evidence and independent/root adjudication.',native_composable=False,automatic_promotions=0))
registry=old+new
put('producer-contracts-v1.json',dict(schema='Theory425ManualProducerContracts-v1',previous=protocol['frozen_registry'],records=registry,new_annotations=6,manual_annotation=True,annotation_cost=dict(estimated_substantive_minutes=5,receiver_fields=6,output_sort_fields=6,guard_fields=sum(map(len,guards)),residual_fields=6,minimum_explicit_semantic_decisions=12+sum(map(len,guards))+6),not_free_generalization=True,automatic_promotions=0))
rows=evaluate('explicit-manual-annotations',questions,registry)
# Genuine whole-lineage exclusion removes all old/new family cards. No train set.
withheld=[]
for q in questions:
 if q['split']=='whole-lineage':
  excluded={q['family']}
  if q['id'].endswith('crystalline'):excluded.add('crystalline-A5')
  filtered=[c for c in registry if c['family']not in excluded and c['receiver']not in {q['receiver'],protocol['questions'][4]['receiver']if q['id'].endswith('crystalline')else q['receiver']}]
  assert all(c['family']not in excluded for c in filtered)
  values=evaluate('actual-whole-lineage-exclusion', [q], filtered)
  withheld.extend(dict(**r,excluded_families=sorted(excluded),removed_contract_ids=[c['id']for c in registry if c not in filtered])for r in values)
# Hostile receiver mutations and larger target partials use identical3-check cap.
hostiles=[]
for q in questions:
 h=copy.deepcopy(q);h['id']+='-wrong-receiver';h['receiver']='unprovided-original-or-changed-receiver';hostiles+=evaluate('hostile-receiver', [h], registry)
summary=[]
for phase,rr in [('annotated',rows),('whole-lineage-excluded',withheld),('hostile-receiver',hostiles)]:
 for policy in protocol['policies']:
  rs=[r for r in rr if r['policy']==policy];summary.append(dict(phase=phase,policy=policy,questions=len(rs),contract_targets=sum(any(c['terminal']=='validated-contract'for c in r['checks'])for r in rs),partial_targets=sum(any(c['terminal']=='useful-partial'for c in r['checks'])for r in rs),checker_calls=sum(r['checker_calls']for r in rs),checker_budget_per_question=3))
put('search-experiment-v1.json',dict(schema='Theory425SearchExperiment-v1',rows=rows+withheld+hostiles,summary=summary,protocol=pin(D/'prospective-protocol-v1.json'),registry=pin(D/'producer-contracts-v1.json'),historical_visibility_repair=pin(D/'historical-document-resolution-v1.json'),question_scope_correction='Joint A5/J7 receiver corrected after initial unannotated diagnostic; initial A5 partial retained in v2, not presented as same-receiver controlled comparison.',holdout_semantics='Temporal = no425cards in before registry. Whole-lineage run explicitly removes all target-family/subreceiver cards; no training set or learned model. Original split labels alone do not prove family absence.',automatic_promotions=0))
owner.verify();owner.close();print(json.dumps(summary,indent=2))

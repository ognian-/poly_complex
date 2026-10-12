"""Root current wording corrections after publication audit; historical v1 stays pinned."""
from admit_mathematics_v1 import R,D,B,read,pin,put
import copy
s=read(B+'selected-records-input-v1.json');original={r['id']:r for r in read(B+'candidate-catalogue-v2.json')['records']}
def flatten(x):
 if isinstance(x,list):return sum((flatten(v) for v in x),[])
 return [str(x)] if str(x).strip() else[]
for r in s['records']:
 r['reviewed_verdict']=r['statement']
 if r['integration_lane'] in ['root','analytic'] and r['id'] not in ['t389-actual-gasket-retained-retraction','t389-orbit-norm-integral-pairing-mechanism']:
  r['statement']=original[r['id']]['statement']
 r['guards']=list(dict.fromkeys(flatten(r['guards'])))
 if r['id']=='t389-analytic-49-rounded-gamma-dag-native-lowering-and-law-separation':
  r['statement']='The exact outward Euler/Beta/shared-final-reciprocal enclosure executes the changed a=3/521,b=5/7,n=192,bits=192 DAG with explicit arithmetic and checker budgets. Its three native rules and one interface are admitted separately through the pinned Theory389 partial Euler component; this written clause has no implicit native port.'
  r['guards']=[g for g in r['guards'] if 'registration are pending' not in g]+['The Euler component is a separate partial bounded service; tiny positive shapes may fail finite-grid endpoint separation. Only declared raw EulerRequest388 inputs and genuine producer intermediates are accepted.']
  r['remaining_operand']='Construct further certified domain/cost extensions and an actual physical law port. The retained Source backend is unchanged; the admitted Euler component has no implicit cast or automatic geometric interpretation.'
  r['evidence']+=[pin(B+'native-composition-admission-v1.json'),pin(D+'review-runtime/review-v1.json')]
 if r['test_ordinals']==[20]:r['remaining_operand']='The particular retraction route is obstructed by its H2 kernel. Actual pi1-injectivity, fixed-locus/spin hypotheses, global oriented disk counts and Floer response maps remain to be established; H2 alone does not refute every source application.'
 if r['test_ordinals']==[57]:
  r['guards']=[g for g in r['guards'] if 'owns tests43/51' not in g]+['The independently reviewed integral tests43/51 retain their actual prime11 connecting-map and order-five cocycle statements; they do not imply Chow descent.']
  r['statement']=original[r['id']]['statement'].replace('supplies the changed producer for integral43/51 connecting tests.','is consumed by the independently reviewed integral43/51 connecting tests.')
  r['remaining_operand']='Supply the original prescribed full cycle/H1 functional with its arithmetic and Chow descent, or change the coefficient/invariance receiver explicitly. Integral F3-invariant theta degree remains divisible by5; the reviewed numerical pairing and connecting cocycles do not supply Chow descent.'
 if r['test_ordinals']==[14]:r['guards']=[g for g in r['guards'] if 'Root trajectory ranking comparisons' not in g]+['Current trajectory tests are deterministic equal-budget baselines with ESS0; no learned ranking or physical/randomness port is supplied.']
 if r['test_ordinals']==[59]:r['remaining_operand']='Toral mode rule does not identify central Hermite labels. The geometric integral-cycle orientation is independently supplied by test58, but a marked original RDIC/Psi domain and generator map remains missing.'
 r['evidence']+= [pin(D+'review-publication/cross-lane-review-v1.json')]
s.update(previous_selection=pin(B+'selected-records-input-v1.json'),root_wording_corrections='Flatten guard fields, retain explicit accepted mathematical clauses and current completed admissions, distinguish corrected source11 and CM11 residuals.')
selected=put(B+'selected-records-input-v2.json',s)
r=read(B+'root-residual-decisions-v1.json');h=read(B+'residual-handoff-v1.json');byid={v['id']:v for v in s['records']}
for ident,v in r['residual_targets'].items():
 x=byid[ident];v.update(completed_subtests=[x['statement']],remaining_operand=x['remaining_operand'],next_action=x['remaining_operand'],qualifications=x['guards'])
r.update(previous=pin(B+'root-residual-decisions-v1.json'),selected=selected);rr=put(B+'root-residual-decisions-v2.json',r)
for v in h['rows']:
 x=byid[v['record_id']];v.update(completed_subtests=[x['statement']],remaining_operand=x['remaining_operand'],literal_remaining_operand=x['remaining_operand'],next_action=x['remaining_operand'],qualifications=x['guards'])
h.update(previous=pin(B+'residual-handoff-v1.json'),root_residual_decision=rr);put(B+'residual-handoff-v2.json',h)
f=read(B+'reviewed-mathematics-freeze-v1.json');f.update(previous=pin(B+'reviewed-mathematics-freeze-v1.json'),selected=selected);put(B+'reviewed-mathematics-freeze-v2.json',f)
a=read(B+'scoped-math-admission-v1.json');a.update(previous=pin(B+'scoped-math-admission-v1.json'),records=selected);put(B+'scoped-math-admission-v2.json',a)
l=read(B+'local-debt-lifecycle-v1.json');l['partial_completed_clauses']=l['partial_completed_clauses'][:-74]+[dict(record_id=x['id'],completed=x['statement'],remaining=x['remaining_operand'],evidence=x['evidence']) for x in s['records']];l['previous']=pin(B+'local-debt-lifecycle-v1.json');put(B+'local-debt-lifecycle-v2.json',l)
q=read(B+'reviewed-record-receiver-qualifications-v1.json');q.update(previous_qualification_revision=pin(B+'reviewed-record-receiver-qualifications-v1.json'),current_selection=selected);put(B+'reviewed-record-receiver-qualifications-v2.json',q)
print('ROOT-QUALIFIED-SELECTION-V2: 74 rows, unchanged IDs and source associations; no new admission scope')

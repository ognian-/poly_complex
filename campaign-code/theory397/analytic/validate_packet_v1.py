"""Validate packet coherence and saved exact receipts without replaying old mathematics."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib,json
D=Path(__file__).parent;ROOT=D.parents[2]
def read(p):return json.loads((ROOT/p).read_text())
def local(n):return json.loads((D/n).read_text())
checks=[]
def check(label,condition):
 assert condition,label
 checks.append(label)
A=read('campaign-code/theory397/root/assignment-analytic-v1.json')
P=local('advisory-packet-v1.json');T=local('per-test-results-v1.json')['records']
B=local('binding-handoff-v1.json')['rows'];OLD=read('campaign-code/theory396/analytic/binding-handoff-v1.json')['rows']
F=local('facet-results-v1.json')['facets'];R=local('parent-results-v1.json')['parents'];S=local('source-actions-v1.json')
check('All 21 currently assigned ordinals appear once',len(T)==21 and len({t['ordinal']for t in T})==21 and {t['ordinal']for t in T}=={t['ordinal']for t in A['tests']})
check('All 950 currently assigned binding pairs retained',len(B)==950 and {(r['commitment_id'],r['facet_id'])for r in B}==set(map(tuple,A['binding_pairs'])))
old={r['binding_index']:r for r in OLD}
fields=['original_question','original_completion_test','original_parent_question','original_parent_completion_test','literal_guards','literal_guards_sha256','all_context_indices','literal_input_ref']
for r in B:
 for k in fields:assert r.get(k)==old[r['binding_index']].get(k),(r['binding_index'],k)
check('Every inherited literal question, completion predicate, guard and source reference unchanged',True)
check('All 257 facets and 17 parents retained',len(F)==257 and len(R)==17)
check('Each test has a changed result, residual, next test and evidence',all(t['changed_pass'] and t['statement'] and t['remaining_operand'] and t['next_exact_test'] and t['evidence']for t in T))
check('All 12 literal source actions and eight supplements retained',len(S['rows'])==12 and {r['source_action_ordinal']for r in S['rows']}==set(A['literal_source_action_ordinals']) and len(S['supplemental_rows'])==8 and {r['id']for r in S['supplemental_rows']}==set(A['supplemental_source_ids']))
check('Root-owned memory source has analytic test62 comparison',len(S['cross_owned_source_rows'])==1 and S['cross_owned_source_rows'][0]['test_ordinals']==[62])
check('Native and promotion boundaries retained',P['automatic_promotions']==0 and not P['native_composition'] and P['checked_service_admissions']==0 and all(not r['whole_binding_closed']for r in B) and all(not r['parent_closed']for r in R))
# Follow every explicit content pin in the generated packet, including mirrored sources.
pins={};walked=set()
def walk(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):
   p=ROOT/x['path'];assert p.is_file(),str(p);digest=hashlib.sha256(p.read_bytes()).hexdigest();assert digest==x['sha256'],('pin mismatch',str(p));pins[str(p)]=digest
   if 'bytes'in x:assert p.stat().st_size==x['bytes'],str(p)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for name in ['advisory-packet-v1.json','per-test-results-v1.json','input-dependencies-v1.json','source-read-pins-v1.json','producer-revisit-output-v1.json','native-clock-output-v1.json','infinite-module-output-v1.json','source-actions-v1.json','investigation-feedback-v1.json']:
 walk(local(name))
check('All nested selected packet and inherited source pins match current bytes',True)
L=local('five-residue-output-v1.json');cells=L['parameter_cells'];check('All 2400 changed branch certificate cells retained',len(cells)==2400)
for i,c in enumerate(cells):
 assert Q(c['contraction'][1])<Q(1,2)
 assert all(Q(r)>0 for r in c['radii'])
 assert all(Q(z)-Q(r)>0 for z,r in zip(c['center'][:3],c['radii'][:3]))
 assert all(Q(z)-Q(r)>0 for z,r in zip(c['center'][3:],c['radii'][3:]))
 assert sum(Q(z)+Q(r)for z,r in zip(c['center'][3:],c['radii'][3:]))<1
 if i:assert Q(cells[i-1]['p1_cell'][1])==Q(c['p1_cell'][0])
check('Every saved branch cell has contraction below one-half, positive scales and weights, and gapless parameter coverage',True)
check('Sixth residue rejects entire four-scale branch',Q(L['sixth_candidate_range'][0])>Q(L['sixth_literal']) and L['sixth_disjoint'])
M=local('regular-moment-output-v1.json');actual=next(r for r in M['rows']if r['p']==2)['interval']
check('Independent original p2 rejects entire four-scale branch',Q(actual[0])>Q(L['candidate_independent_regular_p2'][1]) and M['four_scale_p2_disjoint'])
N=local('native-clock-output-v1.json');check('Actual native two-selector source consumed in all 2916 inputs and 36 graphs',N['actual_native_rows_checked']==2916 and N['graphs_checked']==36)
check('Actual changed cycle words retained',sum(r['exact_words']for r in local('cycle-buffer-output-v1.json')['rows'])==60)
check('Phase quotient lower curvature is strictly positive',Q(local('angular-neighborhood-output-v1.json')['phase_curvature_bound'][0])>0)
E=local('entangled-continuation-output-v1.json');check('Three strict finite NPT improvements and the larger control retained',len(E['strictly_improved_for_all_lambda_ge17over10'])==3 and len(E['rows'])==5)
C=local('damping-probes-v1.json');check('Damping strict boundary and parser controls retained',len(C['rows'])==12 and C['duplicate_JSON_key_rejected'])
U=local('effort-v1.json');check('Honest normalized implementation estimate exceeds required quarter',U['paper_implementation_units']==32 and U['substantive_units']==51 and U['paper_implementation_fraction']>=.25 and U['primary_other_lane_units_claimed']==0)
check('All current tests have successor obligations',len(local('successor-test-portfolio-v1.json')['tests'])==21)
check('Discoveries have consumers and guards',all(x['owned_consumers'] and x['remaining_guards'] and x['next_consumers_tests']for x in local('discovery-handoff-v1.json')['discoveries']))
out={'schema':'Theory397AnalyticPacketValidation-v1','status':'PASS','checks':checks,'verified_unique_content_pins':len(pins),'inherited_literal_fields_compared':fields,'scope':'Artifact coherence and exact saved certificate inequalities. The written analytic proofs require independent review; this validator does not promote them.','automatic_promotions':0,'native_composition':False}
(D/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'checks;',len(pins),'unique content pins')

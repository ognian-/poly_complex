"""Guard propagation checks on CURRENT semantic fields, not immutable historical text."""
from common_v1 import *
from postreview_corrections_v1 import CORRECTED_ENDPOINT, RUNTIME_RESULT, SL2_PATH, SOURCE23_PATH, RUNTIME_PATH
import re

def assert_corrected_current(C,parents,R,A,P,D):
 byord={c['ordinal']:c for c in C};c=byord[4]
 # Final selected source20 must positively identify the corrected iso; a bare
 # nonappearance of the old target group would not verify mathematical content.
 raw=c['statement'].replace(' ','').lower()
 assert ('z/10'in raw or 'z10'in raw)and ('9'in raw)and ('isomorph'in raw or 'iso'in raw),c['statement']
 corrected=read(SL2_PATH);assert corrected['induced_torsion_map']==[[9]]
 assert [r['H1_torsion']for r in corrected['homology']]==[[10],[10]]
 assert 'd2'in c['remaining_operand'].lower()
 assert D[3]['actual_scoped_statement']==c['statement']
 # No final parent prose inherits the false phase1 endpoint number/obstruction.
 for p in parents:
  x=p['receiver_local_argument'];xx=x.replace(' ','').lower()
  assert not re.search(r'z/?20|cokernel(?:is)?z/?2',xx),(p['commitment_id'],'stale endpoint claim')
  if 4 in p['reviewed_changed_candidate_ordinals']:
   assert CORRECTED_ENDPOINT in x and p['postreview_qualification_refs']
  if 70 in p['reviewed_changed_candidate_ordinals']:assert 'epsilon<1'in x
  if 22 in p['reviewed_changed_candidate_ordinals']:assert 'elliptic base'in x
 for r in R:
  assert isinstance(r['literal_subclause_probes'],list)
  for row in [r]+r['literal_subclause_probes']:
   for out in row.get('current_output_candidates',[]):
    n=out['ordinal'];assert out['changed_output']==byord[n]['statement'];assert out['unresolved_donor_interface']==byord[n]['remaining_operand'];assert out['donor_receiver']==byord[n]['actual_receiver']
  assert r['earlier_source20_result_withdrawn']
 r=A['rows'][20]
 assert r['exact_source_followup']['current_result']==c['statement']
 assert r['exact_source_followup']['next_action']==c['next_exact_test']
 for review in r['current_reviews']:
  assert review['actual_receiver_pass']==c['statement']and review['source_guard']==c['guards']
  assert review['historical_full_review_contains_withdrawn_endpoint_result']
 assert P['tests'][3]['next_exact_test']==c['next_exact_test']
 assert P['tests'][3]['additional_exact_source_followup']==r['exact_source_followup']
 # Already supplied new operands must remain positively represented while the
 # original receiver adapters stay in their exact selected residuals.
 for n in [6,8,49,65]:
  c=byord[n];text=(c['statement']+' '+c['actual_receiver']).replace(' ','').lower()
  assert 'baker'in text,(n,'lost supplied physical-measure producer')
  assert 'smooth'in c['remaining_operand'].lower()or 'original'in c['remaining_operand'].lower()
 for n in [26,27]:
  text=(byord[n]['statement']+' '+byord[n]['actual_receiver']).lower();assert any(w in text for w in ['galois','unit action','unitaction','isometr'])
 assert 'nontracial'in (byord[71]['statement']+' '+byord[71]['actual_receiver']).replace(' ','').lower()
 assert 'epsilon<1'in (byord[70]['statement']+' '+str(byord[70]['guards'])+' '+byord[70]['remaining_operand']).replace(' ','').lower()or 'ε<1'in str(byord[70])
 assert 'alpha=beta=0'in str(byord[73]).replace(' ','').lower()or 'alpha=beta=0'in str(byord[73]).replace(' ','').lower().replace('α','alpha').replace('β','beta')
 for n in [14,64,72,73]:
  h=P['tests'][n-1]['accepted_relevance_diagnostic_handoff'];assert h['current_bounded_outcome']==RUNTIME_RESULT and h['feedback']==pin(RUNTIME_PATH)and h['source23_review']==pin(SOURCE23_PATH)
 assert A['rows'][23]['accepted_search_diagnostic']['actual_result_qualification']==RUNTIME_RESULT
 assert A['runtime_feedback']==pin(RUNTIME_PATH)and A['runtime_source23_review']==pin(SOURCE23_PATH)
 for r in A['rows'][23]['current_reviews']:assert r['actual_receiver_pass']==RUNTIME_RESULT

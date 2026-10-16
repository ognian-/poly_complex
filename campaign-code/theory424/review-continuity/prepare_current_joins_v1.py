"""Append current selected joins without changing sealed primary packets."""
from common_v1 import *
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--selected',required=True);ap.add_argument('--precedence',required=True);a=ap.parse_args();cp=pin(a.selected);C=read(cp)['records'];by={r['ordinal']:r for r in C};I,IN,S,B,T,ctx,V,ctxby,op=opening()
analytic=[]
for r,rr in rows(D+'analytic/literal-results-v1.json.gz'):
 ns=r['pending_peer_test_ordinals']
 if not ns:continue
 analytic.append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],sealed_unjoined_record=rr,exact_pending_test_ordinals=ns,current_joined_producers=[ref(cp,'/records/'+str(n-1))for n in ns],qualified_receiver_comparison=[dict(ordinal=n,actual_receiver=by[n]['actual_receiver'],supplied_operand=by[n]['statement'],remaining_original_interface=by[n]['remaining_operand'],next_producer_probe=by[n]['next_exact_test'],guards=by[n]['guards'])for n in ns],pending_producer_availability_resolved=True,original_consumer_predicate_closed=False,independent_execution_credit=0))
assert len(analytic)==1199
ip=D+'integral-history/coverage-validation-v1.json';pending=read(ip)['pending_peer_pins'];ns=[int(x.removeprefix('current424producer'))for x in pending];assert len(ns)==22
integral=[dict(original_pending_token=x,current_producer=ref(cp,'/records/'+str(n-1)),actual_receiver=by[n]['actual_receiver'],completed_input=by[n]['statement'],missing_original_interface=by[n]['remaining_operand'],next_exact_test=by[n]['next_exact_test'])for x,n in zip(pending,ns)]
qf=IN['mandatory_current_receiver_qualifications'];qual=read(qf)['qualifications'];analyticq=D+'analytic/current-qualification-consumers-v1.json';qr=read(analyticq)['rows'];assert len(qual)==len(qr)==636
quals=[]
for i,(q,r)in enumerate(zip(qual,qr)):
 assert resolve(r['full_current_qualification'])==q
 quals.append(dict(index=i,record_id=q['record_id'],full_inherited_qualification=ref(qf,'/qualifications/'+str(i)),sealed_actual_consumption=ref(analyticq,'/rows/'+str(i)),current_producer_precedence=pin(a.precedence),current_receiver_qualifications=pin(D+'root/receiver-qualifications-v1.json'),exact_historical_guards_conserved=True,no_independent_execution_credit=True))
save('sealed-pending-current-producer-joins-v1',dict(schema='Theory424SealedPendingProducerJoins-v1',selected=cp,precedence=pin(a.precedence),analytic_literal_rows=analytic,analytic_pending_row_count=len(analytic),analytic_peer_only_owned=pin(P+'append-only-current-peer-completion-v1.json'),integral_pending_declaration=pin(ip),integral_pending_producers=integral,integral_pending_producer_count=len(integral),geometry_v1_and_analytic_v1_remain_sealed=True,operative_analytic_packet=pin(D+'analytic/advisory-v2.json'),availability_now_resolved=True,original_compound_predicates_remain_pending=True,automatic_promotions=0),True)
save('complete-current-qualification-joins-v1',dict(schema='Theory424CurrentQualificationJoins-v1',rows=quals,inherited_qualification_count=len(quals),new_root_qualifications=pin(D+'root/receiver-qualifications-v1.json'),all_historical_qualification_records_preserved=True,automatic_promotions=0))
print(json.dumps(dict(status='PASS-ADVISORY',analytic_pending_rows=len(analytic),integral_pending_producers=len(integral),qualifications=len(quals))))

from common_v1 import *
import copy
cp='campaign-code/theory396/root/selected-records-input-v3.json';C=read(cp)['records'];p='campaign-code/theory396/scope-inventory/discovery-consumers-v1.json';D=read(p)['discoveries']
rows=[]
arguments={
'actual-interleaved-AF-checker-and-original-core':'The actual labelled endpoint/copy expectation service and720-order classification supply the finite AF producer; the smooth M81 module gives a genuine finite geometric state square. An infinite AF inclusion, scalar physical realization and arbitrary copied order are not supplied. In this consumer retain its actual receiver, original field, core, state and all geometric/cup guards before applying that finite producer.',
'rees-haar-extension-full-nearby-cycles':'The full integral C2 cellular complex now includes H0,H1,H2 and both fixed vertices; the integral extension prevents false rational-eigenspace torsion. The original95 target is newly realized as punctured abelian U, but the nearby-cycle-to-U or another consumer requires an actual integral filtered comparison, not equality of ranks or divided projectors.',
'original-secondary-period-relative-carrier':'Actual80 puncture spheres and four tori now realize all84 periods, and reverse Heisenberg collapse maps induce H3 identity. The lower graded ranks are different and original H1 Massey products contain0 when defined; no forward nonabelian/physical map follows. In this consumer construct the actual retained relative operation and physical domain or time map explicitly.',
'ordered-AF-shifted-geometric-Mellin-service':'A guarded Arb service now evaluates the actual shifted AF meromorphic zeta with Hilbert-space trace minus kernel. Its nonreal poles are genuine, nonpositive real candidates cancel analytically, and the first API rejects removable denominator points. No probability-state or different metric/physical heat identity follows without the consumer\'s exact intertwining domain and normalization.'}
for j,d in enumerate(D):
 for n in d['consumer_test_ordinals']:
  c=C[n-1];rows.append(dict(discovery_id=d['id'],consumer_test_ordinal=n,inherited_complete_question=ptr(p,'/discoveries/'+str(j)),current_selected_receiver=ptr(cp,'/records/'+str(n-1)),actual_current_result=c['statement'],actual_receiver=c['actual_receiver'],fresh_producer_receiver_comparison=arguments[d['id']],remaining_consumer_operand=c['remaining_operand'],next_exact_test=c['next_exact_test'],receiver_specific_guards=c['guards'],completed_whole_consumer=False,independent_execution_credit=0,automatic_promotions=0))
rp=save('inherited-discovery-consumer-results-v1.json',dict(schema='Theory396InheritedDiscoveryCompleteConsumers-v1',rows=rows,discoveries=4,complete_consumer_count=sum(len(d['consumer_test_ordinals'])for d in D),all_inherited_consumer_pairs_preserved=True,actual_changed_producers=[dict(id=d['id'],consumer_ordinals=d['consumer_test_ordinals'],argument=arguments[d['id']])for d in D],current_selected=pin(cp),automatic_promotions=0))
port=copy.deepcopy(read(OUT/'successor-test-portfolio-v2.json'));port['inherited_discovery_complete_consumer_review']=rp
for t in port['tests']:
 t['inherited_discovery_consumer_followups']=[dict(discovery_id=r['discovery_id'],current_comparison=ptr(OUT/'inherited-discovery-consumer-results-v1.json','/rows/'+str(i)),next_exact_test=r['next_exact_test'])for i,r in enumerate(rows)if r['consumer_test_ordinal']==t['ordinal']]
port['previous_advisory']=pin(OUT/'successor-test-portfolio-v2.json')
pp=save('successor-test-portfolio-v3.json',port)
pres=copy.deepcopy(read(OUT/'successor-preservation-v2.json'));pres['successor_portfolio']=pp;pres['inherited_discovery_complete_consumer_review']=rp;pres['previous_advisory']=pin(OUT/'successor-preservation-v2.json');save('successor-preservation-v3.json',pres)
print('Preserved',len(rows),'explicit inherited discovery-consumer pairs across all four accepted predecessor discoveries.')

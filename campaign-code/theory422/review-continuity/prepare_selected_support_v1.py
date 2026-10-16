"""Current references and conservative shared-provenance quotient, not new research."""
from common_v1 import *
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--selected',required=True);ap.add_argument('--precedence',required=True);a=ap.parse_args();cp=pin(a.selected);C=read(cp)['records'];by={r['ordinal']:r for r in C};assert set(by)==set(range(1,90));pre=pin(a.precedence)
I,IN,S,B,T,ctx,V,ctxby,op=opening();views=defaultdict(list)
for role,fs in LITERAL_FILES.items():
 for f,key in fs:
  for r,rr in rows(f,key):views[pair(r)].append(dict(role=role,actual_current_pass=rr))
join=[]
for i,(b,t) in enumerate(zip(B,T)):
 k=pair(b)
 if len(views[k])<2:continue
 join.append(dict(commitment_id=k[0],facet_id=k[1],all_current_receiver_views=views[k],current_changed_producer_test_ordinals=t['current_changed_producer_test_ordinals'],root_qualified_producers=[ref(cp,'/records/'+str(n-1))for n in t['current_changed_producer_test_ordinals']],original_consumer_interface=ref(IN['complete_binding_handoff'],'/rows/'+str(i)),original_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('current-crosslane-donor-joins-v2',dict(schema='Theory422CurrentCrosslaneJoins-v1',rows=join,current_selected=cp,current_precedence=pre,actual_multiple_current_passes_only=True,automatic_promotions=0))
parents={n:n for n in by};taggroups=defaultdict(list);original=[];joins=[];catalog=[]
def find(n):
 while parents[n]!=n:parents[n]=parents[parents[n]];n=parents[n]
 return n
def union(ns,label,evidence):
 ns=sorted(set(ns));assert all(n in by for n in ns)
 if len(ns)<2:return
 joins.append(dict(ordinals=ns,label=label,evidence=evidence,independent_execution_credit=0))
 for n in ns[1:]:parents[find(n)]=find(ns[0])
for r in C:
 orig=r['original_candidate'];candidate=resolve(orig)
 fs=candidate.get('family_ids',candidate.get('semantic_family_ids',[])) or ['literal-ordinal-'+str(r['ordinal'])]
 original.append(dict(ordinal=r['ordinal'],record_id=r['id'],original_candidate=orig,declared_families=fs))
 for tag in fs:taggroups[(orig['manifest']['path'],tag)].append(r['ordinal'])
for (path0,tag),ns in sorted(taggroups.items()):
 union(ns,'same-declared-family:'+tag,pin(path0))
 args=[]
 if '/analytic/' in path0:
  mm=read(D+'analytic/mechanism-comparisons-v1.json')['mechanisms']
  args=[ref(D+'analytic/mechanism-comparisons-v1.json','/mechanisms/'+k)for k,v in mm.items()if v['conservative_mathematical_family']==tag]
 elif '/integral-history/' in path0:args=[ref(D+'integral-history/family-receiver-passes-v1.json','/families/'+tag)]
 elif '/geometry/' in path0:args=[ref(D+'geometry/family-results-v1.json','/families/'+tag)]
 if not args:args=[by[ns[0]]['original_candidate']]
 for rr in args:resolve(rr)
 catalog.append(dict(id=path0+':'+tag,declared_consumers=ns,primary_argument=args[0],all_primary_arguments=args,current_selected_consumers=[ref(cp,'/records/'+str(n-1))for n in ns],consumer_propagation_execution_credit=0,scope='Exact current declared argument family with all guards and residuals; shared dependencies do not establish independence.'))
contracts=D+'runtime/candidate-service-contract-proposals-v3.json'
for ns,label in [([8,11,13,14,41,49,64,87],'selected-Gamma-fractional-services'),([20,33,86,87],'moment-arity-four-service'),([77,79,88,87],'octic-smooth-family-service'),([83,88,89,87],'original-NS49-differential-service')]:union(ns,label,pin(contracts))
for i,q in enumerate(read(contracts)['services']):catalog.append(dict(id=q['id'],declared_consumers=[87],primary_argument=ref(contracts,'/services/'+str(i)),consumer_propagation_execution_credit=0,scope='Separately callable checked-instance contract; no native constructor or independent mathematical family credit.'))
groups=defaultdict(list)
for n in by:groups[find(n)].append(n)
components=sorted([sorted(x)for x in groups.values()],key=lambda x:x[0]);families={by[n]['id']:by[min(ns)]['id']for ns in components for n in ns}
fc=save('family-quotient-v2',dict(schema='Theory422ArgumentFamilyCatalog-v1',rows=catalog,current_family_count=len(catalog),all_primary_arguments_preserved=True,independent_execution_claims_per_binding=0,automatic_promotions=0))
save('mathematical-family-quotient-v2',dict(schema='Theory422MathematicalFamilyQuotientAdvisory-v1',status='ADVISORY-ONLY',selected_records=cp,precedence=pre,record_count=89,original_candidate_records=original,joins=joins,component_count=len(components),components=[dict(representative=by[min(ns)]['id'],ordinals=ns,record_ids=[by[n]['id']for n in ns])for ns in components],families=families,root_decision_fields=dict(family_quotient_count=len(components),record_family_quotient=families),mathematical_family_argument_catalog=fc,training_effective_sample_size=0,new_execution_credit=0,new_source_execution_credit=0,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,guards=['Exact primary proof tags and actual current producer dependencies only.','Components conservatively retain shared provenance; they make no statistical independence claim.','No compound predicate closes because it shares a proof.']))
save('blind-orthogonal-dispositions-v2',dict(schema='Theory422BlindOrthogonalDispositions-v1',blind=pin(D+'blind/advisory-packet-v1.json'),root_blind=pin(D+'root/blind-adjudication-v1.json'),conditioned=pin(D+'root/conditioned-halo-v1.json'),accepted_blind_followup=pin(D+'root/blind-lead-routing-v1.json'),orthogonal_primary_arguments=[pin(D+'integral-history/discovery-trace-v1.json'),pin(D+'analytic/discovery-query-manifest-v1.json'),pin(D+'geometry/discovery-query-manifest-v1.json')],current_qualified_records=cp,hard_gate_closures=0,independent_execution_credit=0,automatic_promotions=0,authority='Reference conservation only; actual blind exposure qualifications and conditioned results are retained.'))
print(json.dumps(dict(status='PASS-ADVISORY',families=len(components),multiple_view_bindings=len(join))))

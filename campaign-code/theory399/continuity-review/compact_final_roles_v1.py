"""Deduplicate one repeated argument field using exact pinned probe references.

No mathematical text, literal predicate, consumer or source row is removed.
The unsealed first assembly remains immutable; successor roles adopt version2
only where a changed digest requires it.
"""
from copy import deepcopy
from common_v1 import *
M=read(OUT/'current-role-map-v1.json');V=M['current_roles'];B=read(V['complete_binding_supplement']);P=read(V['current_binding_probes'])
oldsize=len(canonical(B))
for i,(b,p)in enumerate(zip(B['rows'],P['rows'])):
 assert b['receiver_local_argument']==b['receiver_local_primary_argument']==p['receiver_local_primary_argument']
 b['receiver_local_argument']=dict(manifest=V['current_binding_probes'],json_pointer='/rows/'+str(i)+'/receiver_local_primary_argument',full_record_preserved=True)
B['compact_duplicate_argument_policy']='Each row retains its full receiver_local_primary_argument and replaces the identical receiver_local_argument copy with an exact pointer into the pinned producer-probe row. No mathematical content or guard is dropped.'
B['uncompacted_prevalidation_assembly']=V['complete_binding_supplement']
newsize=len(canonical(B));assert newsize<100000000 and oldsize>newsize
bp=save('complete-binding-supplement-v2.json.gz',B)
T=read(V['successor_test_portfolio']);assert T['complete_binding_handoff']==V['complete_binding_supplement'];T['complete_binding_handoff']=bp
tp=save('successor-test-portfolio-v2.json',T)
SP=read(V['successor_preservation']);assert SP['binding_supplement']==V['complete_binding_supplement']and SP['successor_portfolio']==V['successor_test_portfolio']
SP['binding_supplement']=bp;SP['successor_portfolio']=tp
spp=save('successor-preservation-v2.json',SP)
M2=deepcopy(M);M2['previous_unsealed_role_map']=pin(OUT/'current-role-map-v1.json');M2['current_roles'].update(complete_binding_supplement=bp,successor_test_portfolio=tp,successor_preservation=spp)
mp=save('current-role-map-v2.json',M2)
save('compact-final-validation-v1.json',dict(schema='Theory399ExactArgumentDeduplication-v1',status='PASS-EXACT-ALIAS',rows=2288,old_canonical_bytes=oldsize,new_canonical_bytes=newsize,saved_canonical_bytes=oldsize-newsize,full_primary_argument_retained=True,all_aliases_exactly_resolve_to_identical_original_argument=True,previous_roles=pin(OUT/'current-role-map-v1.json'),current_roles=mp,independent_math_execution_credit=0,automatic_promotions=0))
print('Compacted exact duplicate arguments:',oldsize,'->',newsize,'canonical bytes; finalrolemap',mp)

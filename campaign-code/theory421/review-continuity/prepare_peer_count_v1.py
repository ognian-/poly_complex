"""Exact peer-only join inventory, distinct from all multiple role views."""
from common_v1 import *
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--selected',required=True);a=ap.parse_args();selected=pin(a.selected)
I,IN,S,B,T,ctx,V,ctxby,op=opening();views=defaultdict(dict)
for role,files in LITERAL_FILES.items():
 for f,key in files:
  for r,rr in rows(f,key):views[pair(r)][role]=rr
out=[];counts={}
for role,rp in I['roles'].items():
 j=read(rp);pr=j['literal_binding_obligations']['peer_only_owned_bindings'];counts[role]=len(pr)
 for i,p in enumerate(pr):
  k=pair(p);idx=p['current_array_index'];assert pair(B[idx])==k and role in views[k]
  donors=p['current_producer_roles'];assert role not in donors and all(x in views[k]for x in donors)
  out.append(dict(commitment_id=k[0],facet_id=k[1],current_array_index=idx,historical_binding_index=p['binding_index'],historical_owner=role,exact_opening_peer_obligation=ref(rp,'/literal_binding_obligations/peer_only_owned_bindings/'+str(i)),actual_owner_current_comparison=views[k][role],actual_donor_current_views=[dict(role=x,comparison=views[k][x])for x in donors],current_qualified_producers=[ref(selected,'/records/'+str(n-1))for n in p['current_producer_test_ordinals']],original_receiver_interface_unchanged=True,independent_execution_credit=0,automatic_promotions=0))
assert len(out)==len({pair(r)for r in out})==94
peer=save('exact-peer-only-owned-joins-v1',dict(schema='Theory421ExactPeerOnlyOwnedJoins-v1',rows=out,total_peer_only_owned=94,role_counts=counts,all_current_donor_views_actual=True,automatic_promotions=0))
multi=sum(len(v)>1 for v in views.values())
save('count-semantics-qualification-v1',dict(schema='Theory421ContinuityCountSemantics-v1',peer_only_owned_bindings=94,multiple_actual_role_view_bindings=multi,exact_peer_join_audit=peer,definition='A peer-only owned binding has a historical owner absent from the actual changed-producer roles. All its current donor roles and the owner comparison are present. Multiple-role views also include ordinary owned-and-watched cases and have a different count.',coverage_and_original_predicates_unchanged=True,automatic_promotions=0))
print(json.dumps(dict(status='PASS-ADVISORY',peer_only=94,multiple_role_views=multi,roles=counts)))

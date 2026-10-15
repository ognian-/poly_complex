from common_v1 import *
I,IN,S,B,T,ctx,V,ctxby,op=opening();idx={pair(b):i for i,b in enumerate(B)};prim={};views={};counts={};joins=[]
for role,fs in LITERAL_FILES.items():
 sel=read(I['roles'][role])['literal_binding_obligations'];must=set(sel['mandatory_literal_binding_indices']);owned=set(sel['owned_literal_binding_indices']);seen=set()
 for f,key in fs:
  for r,rr in rows(f,key):
   k=pair(r);i=idx[k];assert i in must and i not in seen,(role,i);seen.add(i);assert r.get('all_context_indices',ctxby[k])==ctxby[k];views[role,k]=rr
   if i in owned:assert k not in prim;prim[k]=(role,rr)
 assert seen==must,(role,must-seen,seen-must)
 counts[role]=dict(mandatory=len(must),owned=len(owned),watched=len(must-owned),peer_only=len(sel.get('peer_only_owned_bindings',[])))
assert len(prim)==2299
roleby={n:r for r,ns in I['role_test_ordinals'].items()for n in ns}
for b,t in zip(B,T):
 role=prim[pair(b)][0];ns=t['current_changed_producer_test_ordinals'];donors=sorted({roleby[n]for n in ns})
 if role not in donors:
  joins.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],historical_owner=role,current_donor_ordinals=ns,current_donor_roles=donors,current_donor_passes=[views[r,pair(b)]for r in donors],historical_owner_pass=prim[pair(b)][1],inherited_completed=pair(b)not in op,independent_execution_credit=0))
dv=defaultdict(list)
for f in DISCOVERY_FILES:
 for r,rr in rows(f):dv[r.get('discovery_id',r.get('question_id')),r['consumer_test_ordinal']].append(rr)
exp={(d['id'],n)for d in read(IN['new_discovery_handoff'])['questions']for n in d['tests']};assert len(exp)==4330;assert set(dv)==exp,(exp-set(dv),set(dv)-exp)
sv=defaultdict(list)
for f in SOURCE_FILES:
 for r,rr in rows(f):sv[(*skey(r),r['consumer_test_ordinal'])].append(rr)
sexp={(*skey(r),r['consumer_test_ordinal'])for r in read(IN['source_consumer_probes'])['rows']};assert len(sexp)==847;assert set(sv)==sexp,(sexp-set(sv),set(sv)-sexp)
join=save('current-crosslane-donor-joins-v1',dict(schema='Theory416CurrentCrosslaneDonorJoins-v1',rows=joins,automatic_promotions=0,root_adoption_required=True,new_execution_credit=0))
out=dict(schema='Theory416ContinuityPreassemblyAudit-v1',status='PASS-STRUCTURAL-NOT-CLOSURE',opening=pin(D+'root/opening/inventory-v1.json'),actual_counts=I['counts'],role_literal_coverage=counts,peer_only_join_count=len(joins),joins=join,inherited_discovery_pairs=len(exp),discovery_duplicate_views=sum(len(v)-1 for v in dv.values()),inherited_source_pairs=len(sexp),source_duplicate_views=sum(len(v)-1 for v in sv.values()),exact_selected_pin_pending=True,literal_arguments_require_semantic_review=True,automatic_promotions=0,independent_execution_credit=0)
save('preassembly-readiness-v1',out);print(json.dumps(out,indent=2))

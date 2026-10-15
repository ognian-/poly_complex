"""Exact current identity audit; no mathematical promotion or execution credit."""
from common_v1 import *
from collections import Counter
I,IN,S,B,T,ctx,V,ctxby,op=opening();idx={pair(b):i for i,b in enumerate(B)};primary={};literal_views=defaultdict(list);rolecounts={}
for role,fs in LITERAL_FILES.items():
 r=read(I['roles'][role]);l=r['literal_binding_obligations'];must=set(l['mandatory_literal_binding_indices']);owned=set(l['owned_literal_binding_indices']);seen=set()
 for f,key in fs:
  for row,rr in rows(f,key):
   k=pair(row);i=idx[k];assert i in must and i not in seen,(role,k,'missing/duplicate/unassigned');seen.add(i);assert row.get('all_context_indices',ctxby[k])==ctxby[k];literal_views[k].append(rr)
   if i in owned:assert k not in primary;primary[k]=(role,rr)
 assert seen==must,(role,'incomplete literal coverage',sorted(must-seen));rolecounts[role]=dict(mandatory=len(must),owned=len(owned),watched=len(must-owned))
assert set(primary)==op
Dexpected={(d['id'],n)for d in read(IN['new_discovery_handoff'])['questions']for n in d['tests']};Dviews=defaultdict(list)
for f in DISCOVERY_FILES:
 for row,rr in rows(f):Dviews[row.get('discovery_id',row.get('question_id')),row['consumer_test_ordinal']].append(rr)
assert set(Dviews)==Dexpected and len(Dexpected)==OPENING_COUNTS['discovery_consumer_pairs']
Sexpected={(*skey(r),r['consumer_test_ordinal'])for r in read(IN['source_consumer_probes'])['rows']};Sviews=defaultdict(list)
for f in SOURCE_FILES:
 for row,rr in rows(f):Sviews[(*skey(row),row['consumer_test_ordinal'])].append(rr)
assert set(Sviews)==Sexpected and len(Sexpected)==OPENING_COUNTS['source_consumer_pairs']
Qs=read(IN['discussion_supplement'])['commitments'];Qexpected={(q['persistent_question_id'],n)for q in Qs for n in q['consumer_test_ordinals']};Qviews=defaultdict(list)
for f in DISCUSSION_FILES:
 for row,rr in rows(f):Qviews[discussion_id(row),row['consumer_test_ordinal']].append(rr)
assert set(Qviews)==Qexpected and len(Qexpected)==54
recordfiles={role:D+tail for role,tail in [('analytic','analytic/proposed-records-v1.json'),('integral-history','integral-history/proposed-records-v1.json'),('geometry','geometry/proposed-records-v1.json'),('root-octic','root/proposed-records-v5.json'),('root-marking','root/proposed-records-v5.json'),('root-runtime','runtime/proposed-records-v1.json')]};tests={}
for role,f in recordfiles.items():
 ns=[r['ordinal'] for r in read(f)['records'] if r['ordinal'] in I['role_test_ordinals'][role]];assert set(ns)==set(I['role_test_ordinals'][role]) and len(ns)==len(set(ns));tests.update({n:role for n in ns})
assert set(tests)==set(range(1,90))
full=read(IN['operative_binding_view']);completed={tuple(p)for p in full['completed_local_pairs']};assert len(completed)==158 and op.isdisjoint(completed);assert set(ctxby)==op|completed;assert sum(len(ctxby[p])for p in op)==5067 and sum(len(ctxby[p])for p in completed)==286
out=dict(schema='Theory419ExactPrimaryConsumerCoverageAudit-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,opening=pin(D+'root/opening/inventory-v1.json'),tests=89,primary_literal_bindings=len(primary),literal_views=sum(len(v)for v in literal_views.values()),role_literal_coverage=rolecounts,contexts=5353,active_contexts=5067,completed_contexts=286,completed_inputs=158,inherited_discovery_identities=OPENING_COUNTS['discovery_groups'],inherited_discovery_consumer_pairs=len(Dviews),discovery_views=sum(len(v)for v in Dviews.values()),inherited_source_identities=OPENING_COUNTS['active_sources'],inherited_source_consumer_pairs=len(Sviews),source_views=sum(len(v)for v in Sviews.values()),discussion_identities=5,discussion_consumer_pairs=len(Qviews),discussion_views=sum(len(v)for v in Qviews.values()),current_packets=[pin(p)for p in recordfiles.values()],mandatory_qualifications=[pin(D+'analytic/observer-noise-qualification-v3.json'),pin(D+'root/prym-addition-qualification-v1.json'),pin(D+'root/marking/current-consumer-qualification-v1.json'),pin(D+'root/octic/current-consumer-qualification-v1.json'),pin(D+'review-math-a/advisory-v1.json'),pin(D+'review-math-b/advisory-v2.json')],zero_independent_execution_credit_for_consumer_propagation=True,authority='Only exact identity, context and current-reference conservation. Mathematical validity requires the independent source/mathematical reviews and root qualified selection.')
p=save('actual-consumer-coverage-v2',out);print(json.dumps(dict(output=p,**{k:out[k]for k in ['tests','primary_literal_bindings','literal_views','inherited_discovery_consumer_pairs','inherited_source_consumer_pairs','discussion_consumer_pairs']})))

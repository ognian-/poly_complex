from pathlib import Path
from hashlib import sha256
import importlib.util,json,time,pstats
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def module(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
old=module('old428',R/'apoly/reviewed_frontier_qualified_428.py');new=module('candidate433',D/'reviewed_frontier_qualified_433.py')
configs=[json.loads((R/'theory432-search-current-v2.json').read_text()),json.loads((D/'candidate-config-v1.json').read_text())]
ids=['t432-root-Pham-marked-integral-cycle-constructor','t409-geometry-24'];answers=[];timings=[]
for label,m,config in [('old-query',old,configs[0]),('new-get',new,configs[1])]:
 w=time.perf_counter();c=time.process_time();owner=m.QualifiedReviewedFrontier(config)
 times=dict(owner_initialization_wall=time.perf_counter()-w,owner_initialization_cpu=time.process_time()-c,requests=[]);views=[]
 for ident in ids:
  w=time.perf_counter();c=time.process_time();result=owner.query(ident,1)if label=='old-query'else owner.get(ident);owner.verify()
  times['requests'].append(dict(identifier=ident,wall=time.perf_counter()-w,cpu=time.process_time()-c));views.append(result['matches'][0]['record']if label=='old-query'else result['record'])
 w=time.perf_counter();c=time.process_time();query=owner.query('curve period orientation',2);owner.verify();times['non_ID_query']=dict(wall=time.perf_counter()-w,cpu=time.process_time()-c)
 if label=='new-get':
  unknown=owner.get('no-such-record-address-433');assert unknown['found']is False and unknown['record']is None
  assert owner.get('t426-89')['found']is False # parent address is not a literal record ID.
 owner.close();answers.append(dict(views=views,query=query));timings.append(dict(operator=label,**times));print(label,times,flush=True)
assert answers[0]==answers[1]
profile=pstats.Stats('/tmp/t433-query-profile.prof');top=[]
for (file,line,name),stat in sorted(profile.stats.items(),key=lambda x:-x[1][3])[:25]:top.append(dict(file=file,line=line,name=name,primitive_calls=stat[0],total_calls=stat[1],self_seconds=stat[2],cumulative_seconds=stat[3]))
out=dict(schema='Theory433ExactIDLatencyComparison-v1',status='PASS-EQUAL-RECORDS-AND-UNCHANGED-NONID-QUERY',pins=[pin(R/'apoly/reviewed_frontier_qualified_428.py'),pin(D/'reviewed_frontier_qualified_433.py'),pin(R/'theory432-search-current-v2.json'),pin(D/'candidate-config-v1.json')],timings=timings,identical_record_view_digests=[sha256(old.canonical(v)).hexdigest()for v in answers[0]['views']],unchanged_non_ID_query_digest=sha256(old.canonical(answers[0]['query'])).hexdigest(),baseline_profile_top=top,full_dependency_checks_unchanged=True,limits='This host, frozen4249record library, two exact IDs and one literal non-ID query; concurrent research processes affect wall time. Initialization and all full dependency rereads remain.',automatic_promotions=0)
(D/'latency-comparison-v1.json').write_text(json.dumps(out,indent=2)+'\n')

from pathlib import Path
import json,gzip,hashlib,importlib.util
from record_specs_v1 import F,test_families
D=Path(__file__).parent
cache={}
def read(p):
 p=Path(p)
 if str(p)not in cache:
  b=p.read_bytes();cache[str(p)]=json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
 return cache[str(p)]
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,z):
 b=(json.dumps(z,indent=2,sort_keys=True)+'\n').encode();(D/n).write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b)
def resolve(r):
 d=read(r['manifest']['path'])
 for t in r['json_pointer'].strip('/').split('/'):
  t=t.replace('~1','/').replace('~0','~');d=d[int(t)]if isinstance(d,list)else d[t]
 return d
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
v=read('campaign-code/theory433/opening-engineering/projection-v1/analytic-view-v1.json')
sourcegroups={}
for i,r in enumerate(v['current_source_consumers']):sourcegroups.setdefault((r['source_kind'],str(r['source_id'])),[]).append((i,r))
rows=[]
for (kind,ident),group in sorted(sourcegroups.items()):
 source=resolve(group[0][1]['exact_source']);ordinals=sorted(set(r['consumer_test_ordinal']for _,r in group));families=sorted(set(k for o in ordinals for k in test_families[o]))
 rows.append(dict(source_kind=kind,source_id=group[0][1]['source_id'],exact_source=group[0][1]['exact_source'],actual_original_receivers=source.get('actual_receivers',source.get('actual_receiver')),exact_hypotheses_and_missing_producers={k:x for k,x in source.items()if any(t in k for t in ['hypothes','missing','guard','falsifier','next','mechanism'])},current_consumers=ordinals,substantive_receiver_comparison=[dict(family=k,new_actual_producer=F[k][3],original_comparison_still_required=F[k][4],next_receiver_test=F[k][5])for k in families],consumer_results=[ref(D/'source-consumer-results-v1.json.gz','/rows/'+str(i))for i,_ in group],source_mechanism_executed_on_original_compound_receiver=False,full_parent_closed=False,independent_execution_credit=0,automatic_promotions=0))
assert rows
save('all98-current-source-actions-v1.json',dict(schema='Theory433AnalyticCurrentSourceActions-v1',rows=rows,source_count=len(rows),literal_sources=sum(r['source_kind']=='literal' for r in rows),supplemental_sources=sum(r['source_kind']!='literal' for r in rows),consumer_count=len(v['current_source_consumers']),automatic_promotions=0))
sourcefile='campaign-code/theory432/publication-engineering/assembled-v2/source-followups.json';literal=read(sourcefile)['source_actions'];assert len(literal)==46
save('original46-analytic-source-actions-v1.json',dict(schema='Theory433AnalyticOriginal46SourceActions-v1',rows=[dict(source_action_ordinal=i,exact_current_action=ref(sourcefile,'/source_actions/'+str(i)),analytic_current_consumer_ordinals=sorted(set(r['consumer_test_ordinal']for r in v['current_source_consumers']if r['source_kind']=='literal'and r['source_id']==i)),current_probe=[ref(D/'all98-current-source-actions-v1.json','/rows/'+str(j))for j,r in enumerate(rows)if r['source_kind']=='literal'and r['source_id']==i],classification='substantive actual receiver pass in all98 packet'if any(r['source_kind']=='literal'and r['source_id']==i for r in rows)else'no projected analytic consumer; unchanged source action retained without claimed execution',source_execution_credit=0,automatic_promotions=0)for i in range(46)],automatic_promotions=0))

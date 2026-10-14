"""Actual pinned independent-review projection and unmodified partition guards."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import ast,copy,gzip,json,runpy,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory402/';O=Path(__file__).resolve().parent
sys.path.insert(0,str(O));from review_count_view_v1 import review_count_view,REVIEW
sys.path.insert(0,str(R/D/'closure-extension'));from whole_binding_closure_v1 import exact_partition

def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,msg):
 if not ok:raise AssertionError(msg)
rows=[]
def reject(name,fn):
 try:fn()
 except (ValueError,AssertionError,KeyError)as e:rows.append(dict(name=name,status='rejected',reason=str(e)));return
 raise AssertionError('Hostile accepted: '+name)
r=read(REVIEW);rp=pin(REVIEW);op=r['opening_operative_view'];sp=r['selected_records'];before=copy.deepcopy(r)
view,projection=review_count_view(r,rp,op,sp,read,pin);need(r==before,'Review mutated');need(set(view)-set(r)=={'old_completed_inputs','total_completed_inputs'},'Unexpected fields added');need(view['old_completed_inputs']==125 and view['total_completed_inputs']==128,'Actual derivation differs')
for key in r:need(r[key]==view[key],'Review field changed')
reject('stale-review-pin',lambda:review_count_view(r,{**rp,'sha256':'0'*64},op,sp,read,pin))
reject('stale-opening-pin',lambda:review_count_view(r,rp,{**op,'bytes':0},sp,read,pin))
reject('wrong-selected-pin',lambda:review_count_view(r,rp,op,{**sp,'sha256':'0'*64},read,pin))
for name,change in [('unknown-schema',lambda x:x.update(schema='Unknown')),('promotion',lambda x:x.update(automatic_promotions=1)),('boolean-promotion',lambda x:x.update(automatic_promotions=False)),('not-independent',lambda x:x.update(independent_of_primary=False)),('broader-parent-closure',lambda x:x.update(broad_parent_closures=1)),('wrong-count',lambda x:x.update(new_whole_binding_closures=4)),('duplicate-accepted',lambda x:x['accepted_bindings'].__setitem__(1,x['accepted_bindings'][0])),('invented-old-display',lambda x:x.update(old_completed_inputs=124)),('invented-total-display',lambda x:x.update(total_completed_inputs=129)),('missing-preservation',lambda x:x.update(completed_prefix_exactly_preserved=False))]:
 bad=copy.deepcopy(r);change(bad);reject(name,lambda bad=bad:review_count_view(bad,rp,op,sp,lambda p:bad if p==REVIEW else read(p),pin))
opening=read(op['path']);bad=copy.deepcopy(r);bad['accepted_bindings'][0]['commitment_id'],bad['accepted_bindings'][0]['facet_id']=opening['completed_local_pairs'][0]
reject('accepted-old-completion-again',lambda:review_count_view(bad,rp,op,sp,lambda p:bad if p==REVIEW else read(p),pin))
scope=read(D+'execution-scope-v1.json');roles=read(D+'root/input-versions-v1.json')['inputs'];old=read(scope['local_debt_lifecycle']['path']);now=read(roles['local_debt_lifecycle']['path']);con=read(D+'root/continuity-conservation-v1.json');successor=read(con['operative_view']['path']);local=read(D+'root/local-binding-completion-v1.json');residual=read(roles['residual_decisions']['path'])
partition=exact_partition(old,now,opening,successor,local,view,residual);need(partition==dict(parents=63,facets=549,bindings=2256,completed_inputs=128,new_whole_binding_closures=3),'Exact partition differs')
for k in ['old_completed_inputs','new_completed_inputs']:
 reject('root-count-conflict-'+k,lambda k=k:exact_partition(old,now,opening,successor,{**local,k:local[k]+1},view,residual))
reject('parent-boundary-conflict',lambda:exact_partition(old,now,opening,successor,{**local,'full_parent_closed':True},view,residual))
reject('successor-drops-binding',lambda:exact_partition(old,now,opening,{**successor,'operative_pairs':successor['operative_pairs'][1:]},local,view,residual))
def guards(path):return Counter(ast.dump(n,include_attributes=False)for n in ast.walk(ast.parse((R/path).read_text()))if isinstance(n,ast.Call)and isinstance(n.func,ast.Name)and n.func.id in {'need','zero'})
a=guards(D+'publication-engineering/finish_campaign_v9.py');b=guards(D+'publication-engineering/finish_campaign_v10.py');need(not(a-b),'An inherited closure guard changed')
need(pin(REVIEW)==rp,'Immutable review changed')
result=dict(schema='Theory402IndependentReviewCountBridgeReview-v1',status='PASS-ADVISORY',automatic_promotions=0,authoritative_writes=0,review=rp,opening=op,selected=sp,derived_projection=projection,unmodified_exact_partition_result=partition,inherited_closure_guard_occurrences_preserved=sum(a.values()),hostile_count=len(rows),hostile_rejections=rows,original_review_unchanged=True,implementation=pin(str(Path(__file__).resolve().relative_to(R))),bridge=pin(D+'review-publication/review_count_view_v1.py'),new_closure=pin(D+'publication-engineering/finish_campaign_v10.py'))
(O/'review-count-view-validation-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps({k:result[k]for k in ['status','inherited_closure_guard_occurrences_preserved','hostile_count','unmodified_exact_partition_result']},indent=2))

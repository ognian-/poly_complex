"""Changed opening boundaries with actual pinned inventory and synthetic owners."""
from pathlib import Path
import copy,importlib.util,json
P=Path(__file__).resolve();spec=importlib.util.spec_from_file_location('opening',P.with_name('prepare_opening_v1.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);a=m.adapter
capture=a.read('campaign-code/theory395-398/engineering/staging-v1/theory395/campaign-code/theory395/prep/predecessor-capture-v1.json');i=capture['inputs'];portfolio=a.read(i['portfolio']);sources=a.read(i['literal_and_supplemental_sources']);coverage=a.read(i['current_coverage']);checks=[]
def good(name,ok):assert ok,name;checks.append(dict(name=name,status='PASS'))
def bad(name,f):
 try:f()
 except(ValueError,KeyError):checks.append(dict(name=name,status='REJECTED-AS-EXPECTED'));return
 raise AssertionError(name)
route=dict(campaign=395,root_adjudicated=False,automatic_promotions=0,reason='Synthetic engineering control only',**{k:i[k]for k in ('portfolio','literal_and_supplemental_sources','current_coverage','current_root_roles')},expected_counts=dict(tests=73,literal_sources=46,supplemental_sources=18,bindings=2290),lanes={'synthetic-owner':dict(test_ordinals=list(range(1,74)),literal_source_action_ordinals=list(range(46)),supplemental_source_ids=[s['id']for s in sources['additional_source_followups']],binding_pairs=[[r['commitment_id'],r['facet_id']]for r in coverage['rows']])})
def render(r,c=capture):return m.renderer.assignments(c,r,portfolio,sources,coverage)
rows,counts=render(route);row=rows['synthetic-owner']
good('advisory mode cannot adopt assignments',row['root_adopted']is False and row['root_adoption_required']is True)
good('exact whole current test dictionaries preserved',row['tests']==portfolio['tests'])
good('all exact current binding positions resolved',row['binding_row_indices']==list(range(2290)))
good('actual current73/18 counts',counts==route['expected_counts'])
for key in m.renderer.LANE_KEYS:
 r=copy.deepcopy(route);r['lanes']['synthetic-owner'][key].pop();bad('missing '+key,lambda r=r:render(r))
 r=copy.deepcopy(route);r['lanes']['synthetic-owner'][key].append(r['lanes']['synthetic-owner'][key][0]);bad('duplicate '+key,lambda r=r:render(r))
for key in ('portfolio','literal_and_supplemental_sources','current_coverage','current_root_roles'):
 r=copy.deepcopy(route);r[key]['sha256']='0'*64;bad('stale '+key,lambda r=r:render(r))
r=copy.deepcopy(route);r['expected_counts']['tests']=72;bad('stale72 instead of73',lambda:render(r))
r=copy.deepcopy(route);r['expected_counts']['supplemental_sources']=17;bad('stale17 instead of18',lambda:render(r))
r=copy.deepcopy(route);r['automatic_promotions']=1;bad('automatic promotion',lambda:render(r))
r=copy.deepcopy(route);r['campaign']=399;c=copy.deepcopy(capture);c['campaign']=399;bad('unauthorized399',lambda:render(r,c))
r=copy.deepcopy(route);r['root_adjudicated']=True;rows,_=render(r)
good('root authority only explicit reviewed flag',rows['synthetic-owner']['root_adopted']is True and rows['synthetic-owner']['root_adoption_required']is False)
print(json.dumps(dict(schema='Theory395398OpeningRendererBoundaryValidation-v1',status='PASS',checks=checks,check_count=len(checks),synthetic_ownership_only=True,authority_writes=0,automatic_promotions=0),sort_keys=True,indent=2))

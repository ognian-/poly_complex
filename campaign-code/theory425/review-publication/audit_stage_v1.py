"""Independent content and authority audit of a root-admitted staged publication."""
from pathlib import Path
from hashlib import sha256
import json,sys
R=Path(__file__).resolve().parents[3];O=R/'campaign-code/theory425/review-publication';cache={};pins={};checks=[]
def physical(path):
 raw=(R/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def check(name,c,detail=None):assert c,(name,detail);checks.append(dict(name=name,status='PASS',detail=detail))
stage=sys.argv[1];stagepin=physical(stage);m=json.loads((R/stage).read_bytes());overlay={r['destination']:r for r in m['outputs']}
check('distinct output destinations',len(overlay)==len(m['outputs']))
def read(p):
 if type(p)is str:p=overlay[p]['expected']if p in overlay else physical(p)
 path=p['path'];actual=overlay[path]['staged']if path in overlay else p
 q=physical(actual['path']);assert q==actual,(actual,q);assert q['bytes']==p['bytes']and q['sha256']==p['sha256'];pins[q['path']]=q
 if path not in cache:cache[path]=json.loads((R/q['path']).read_bytes())
 return cache[path]
for dest,row in overlay.items():
 a=physical(row['staged']['path']);check('exact staged output '+dest,a==row['staged']and dict(a,path=dest)==row['expected']and a['bytes']<100000000)
 check('only roadmap mutable '+dest,row['mutable']==(dest=='global-relation-complex-roadmap.md'))
a=read(m['root_admission']);check('explicit root admission',a['root_adjudicated']is True and a['adjudicated_by']=='root'and a['automatic_promotions']==0)
selected=read(a['selected_records']);published=read('atlas-deltas/theory425/reviewed-records-v1.json');check('all89 selected published exactly',published['records']==selected['records']and[r['ordinal']for r in published['records']]==list(range(1,90)))
for r in selected['records']:check('scoped authority '+r['id'],r['root_adjudicated']is True and r['semantic_executable']is False and r['native_ports']==0 and r['automatic_promotions']==0 and r['full_parent_closed']is False)
cfg=read(m['configuration']);oldcfg=read('theory424-search-current-v1.json')
for key in ['data','runtime_revision','entrypoint']:
 check('unchanged native config '+key,cfg[key]==oldcfg[key])
lib=read(cfg['reviewed_frontier']['manifest']);oldlib=read(oldcfg['reviewed_frontier']['manifest']);check('exact inherited written library prefix',lib['libraries'][:-1]==oldlib['libraries'])
counts=dict(total=0,scoped=0,pending=0)
for l in lib['libraries']:
 j=read(l['records']);counts['total']+=len(j['records']);counts['scoped']+=j['mathematical_results'];counts['pending']+=j['pending_questions']
check('3999 written records 3754scoped245pending',counts==dict(total=3999,scoped=3754,pending=245),counts)
reg=read(cfg['checked_source_services']['manifest']);oldreg=read(oldcfg['checked_source_services']['manifest']);check('immutable311 service prefix plus3',len(reg['services'])==314 and reg['services'][:311]==oldreg['services'])
check('three exact new service IDs',{r['id']for r in reg['services'][311:]}=={'t425-c49-old-loops-checked-v1','t425-signed22-filler-checked-v1','t425-octic-transport-checked-v1'})
for r in reg['services'][311:]:check('service separate checked authority '+r['id'],r['native_source_port']is False and r['native_composable']is False and r['capability']=='checked-instance'and r['automatic_promotions']==0)
q=read(cfg['reviewed_frontier']['current_receiver_qualifications']);qb={v['record_id']:v for v in q['qualifications']};check('814 unique current qualifications',len(qb)==len(q['qualifications'])==814)
canonical=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
for r in selected['records']:
 v=qb[r['id']];check('exact qualified current record '+r['id'],v['historical_record_sha256']==sha256(canonical(r)).hexdigest()and v['current_statement']==r['statement']and v['current_guards']==r['guards']and v['current_remaining_operand']==r['remaining_operand']and v['current_next_exact_test']==r['next_exact_test'])
newgram=read('atlas-deltas/theory425/grammar-manifest.json');check('89 written grammar additions',newgram['delta_length']==89)
raw=(R/overlay[newgram['delta_path']]['staged']['path']).read_bytes();gram=[json.loads(x)['payload']for x in raw.splitlines()];check('all grammar rules nonexecuting',len(gram)==89 and all(r['semantic_executable']is False and r['native_binding']is None and r['automatic_promotions']==0 for r in gram))
atlas=read('atlas-deltas/theory425/atlas/manifest.json');check('89 atlas node and route additions',atlas['collections']['nodes']['delta_length']==atlas['collections']['proof_routes']['delta_length']==89)
check('no new higher cells',atlas['collections']['higher_cells']['delta_length']==0)
source=read('theory425-source-context-manifest-v1.json');check('read-only mirrors source authority',source['mirrors_read_only']is True and source['automatic_promotions']==0)
check('all reviewed input pins unchanged',all(physical(k)==v for k,v in pins.items()))
report=dict(schema='Theory425IndependentStagedPublicationContentReview-v1',status='PASS',stage=stagepin,current_configuration=m['configuration'],current_manual=m['manual'],checks=checks,pins=list(pins.values()),automatic_promotions=0,root_adjudicated=False,source_execution_credit=0,scope='Exact staged content, append-only prefixes and authority surfaces; actual CLI/frontend execution recorded separately.')
name=Path(stage).stem+'-content-review.json';(O/name).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(dict(status='PASS',checks=len(checks),output=name)))

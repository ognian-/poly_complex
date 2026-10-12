"""Post-activation installed-artifact audit. Run only after root ACTIVATED.
No service invocation, public query execution, mathematical replay, or mutation.
"""
import argparse,collections,gzip,hashlib,json,re
from pathlib import Path
parser=argparse.ArgumentParser();parser.add_argument('--activated',action='store_true');args=parser.parse_args()
if not args.activated:raise SystemExit('Refuse: explicit root ACTIVATED signal is required before running this audit.')
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
cache={};pins={};checks=[];fail=[];refs=0;pointers=0

def raw(p):return (R/p).read_bytes()
def read(p):
 if p not in cache:
  b=raw(p);cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def lines(p):return [json.loads(x)for x in raw(p).splitlines()if x]
def pin(p):
 if p not in pins:
  b=raw(p);pins[p]=dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 return pins[p]
def ck(n,v):
 checks.append(dict(check=n,passed=bool(v)))
 if not v:fail.append(dict(check=n))
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def pointer(x,p):
 for t in p.split('/')[1:]:
  t=t.replace('~1','/').replace('~0','~');x=x[int(t)]if isinstance(x,list)else x[t]
 return x
def walk(x,where):
 global refs,pointers
 if isinstance(x,dict):
  try:
   if {'path','sha256','bytes'}<=x.keys():
    refs+=1;assert all(pin(x['path'])[k]==x[k]for k in ['sha256','bytes'])
   if 'manifest'in x and 'json_pointer'in x:
    pointers+=1;pointer(read(x['manifest']['path']),x['json_pointer'])
  except Exception as e:fail.append(dict(where=where,error=repr(e)))
  for k,v in x.items():walk(v,where+'/'+k)
 elif isinstance(x,list):
  for i,v in enumerate(x):walk(v,where+'/'+str(i))
selected='campaign-code/theory388/root/selected-records-input-v2.json';S=read(selected)['records'];byid={r['id']:r for r in S}
published='atlas-deltas/theory388/reviewed-records-v1.json';records=read(published)['records'];cfgpath='theory388-search-current-v1.json';cfg=read(cfgpath);oldcfg=read('theory387-search-current-v2.json');reportpath='theory388-scoped-math-publication-v1.json';publication=read(reportpath)
ck('active configuration alias equals frozenTheory388',raw('search-current.json')==raw(cfgpath))
ck('active manual alias equals frozenTheory388',raw('search-manual.md')==raw('theory388-search-manual-v1.md'))
ck('installed62 records exactly rootselectedv2',records==S and len(records)==62)
ck('all installed records preserve no native/broad closure authority',all(r['semantic_executable']is False and r['native_ports']==0 and r['receiver_scope_binding']is False and r['automatic_promotions']==0 and r['full_parent_closed']is False for r in records))
classes=collections.Counter(a['source_association_class']for r in records for a in r['source_action_results']);ck('all116 exact sourceclass metadata preserved',classes=={'receiver-local-mechanism-execution':31,'receiver-local-source-guard-investigation':30,'independently-derived-adjacent-mathematics':18,'campaign-context-only':37})
ck('context associations cannot assert an application or a producer',all('actual_changed_application'not in a and a['source_context_only']is True and a['receiver_local_source_mechanism_execution']is False for r in records for a in r['source_action_results']if a['source_association_class']=='campaign-context-only'))
regpath='atlas-deltas/theory388/checked-source-services-v1.json';reg=read(regpath);oldreg=read('atlas-deltas/theory387/checked-source-services-v1.json');services=reg['services'];new=services[134:]
ck('155 unique services;134 inherited prefix exactly unchanged;21 new',len(services)==len({s['id']for s in services})==155 and len(oldreg['services'])==134 and services[:134]==oldreg['services']and len(new)==21)
ck('new service IDs exactly selected callable IDs',set(s['id']for s in new)==set(s for r in records for s in r['callable_services']))
ck('public service and current qualification manifests are exact',cfg['checked_source_services']['manifest']==pin(regpath)and cfg['checked_source_services']['services']==155 and cfg['reviewed_frontier']['current_receiver_qualifications']==pin('campaign-code/theory388/root/reviewed-record-receiver-qualifications-v3.json'))
ck('native427/439 implementation/data unchanged',cfg['runtime_revision']==oldcfg['runtime_revision']and cfg['data']==oldcfg['data']and cfg['data_dependency']==oldcfg['data_dependency']and cfg['runtime_revision']['native_rules']==427 and cfg['runtime_revision']['native_interfaces']==439)
ck('current seven-role map selects v2',cfg['root_input_versions']==pin('campaign-code/theory388/root/input-versions-v1.json')and read(cfg['root_input_versions']['path'])['inputs']['selected_records']==pin(selected))
libpath='atlas-deltas/theory388/reviewed-frontier-manifest-v1.json';lib=read(libpath);oldlib=read('atlas-deltas/theory387/reviewed-frontier-manifest-v1.json');ck('written library append exactlyoneTheory388 item',lib['libraries'][:-1]==oldlib['libraries']and len(lib['libraries'])==len(oldlib['libraries'])+1 and lib['libraries'][-1]['records']==pin(published))
liblast=lib['libraries'][-1];admission=read(liblast['admission']['path']);ck('recordadmission current rootv2 and62 exact decisions',admission['root_decision']==pin('campaign-code/theory388/root/scoped-math-admission-v2.json')and len(admission['decisions'])==62 and all(d['original_parent_closed']is False for d in admission['decisions']))
atlaspath='atlas-deltas/theory388/atlas/manifest.json';atlas=read(atlaspath);oldatlas=read('atlas-deltas/theory387/atlas/manifest.json');payloads={}
for k,v in atlas['deltas'].items():
 rows=lines(v['path']);payloads[k]=[r['payload']for r in rows];m=atlas['collections'][k]
 ck('atlas delta '+k+' bytes/count/appendordinals',hashlib.sha256(raw(v['path'])).hexdigest()==v['file_sha256']and len(rows)==v['record_count']==m['delta_length']and m['parent_length']==oldatlas['collections'][k]['target_length']and m['target_length']==m['parent_length']+len(rows)and all(r['collection']==k and r['ordinal']==m['parent_length']+i for i,r in enumerate(rows)))
ck('atlas62 exact scoped nodes',len(payloads['nodes'])==62 and all({k:n[k]for k in byid[n['id']]}==byid[n['id']]for n in payloads['nodes']))
ck('atlas only guarded enriches edges, no local/broad closure inferred',len(payloads['edges'])==sum(len(set(r['parents']))for r in S)and all(e['kind']=='enriches-pending-receiver'and e['full_parent_closed']is False and e['semantic_executable']is False and e['guards']==byid[e['source']]['guards']for e in payloads['edges']))
ck('all62 residual signatures pending and exact',len(payloads['residual_signatures'])==62 and all(x['status']=='pending'and x['question']==byid[x['id'].removeprefix('t388-residual-')]['remaining_operand']for x in payloads['residual_signatures']))
ck('all62 proof routes retain exact evidence and callable links',len(payloads['proof_routes'])==62 and all(x['evidence']==byid[x['id'].removeprefix('t388-route-')]['evidence']and x['callable_services']==byid[x['id'].removeprefix('t388-route-')]['callable_services']and x['full_parent_closed']is False and x['semantic_executable']is False for x in payloads['proof_routes']))
gpath='atlas-deltas/theory388/grammar-manifest.json';gm=read(gpath);grows=lines(gm['delta_path']);ck('grammar adds62 written guarded records only',len(grows)==gm['delta_length']==62 and hashlib.sha256(raw(gm['delta_path'])).hexdigest()==gm['delta_sha256']and all(x['ordinal']==gm['parent_length']+i and x['payload']['semantic_executable']is False and x['payload']['native_binding']is None and x['payload']['guards']==byid[x['payload']['receiver_record_id']]['guards']and x['payload']['callable_services']==byid[x['payload']['receiver_record_id']]['callable_services']for i,x in enumerate(grows)))
cp='theory388-coordinate-delta.json';co=read(cp);cl=lines(co['jsonl']);spec=read('campaign-code/theory388/root/coordinate-specs-v1.json')['coordinates'];ck('62 coordinate values/carriers/guards exactly match reviewed specifications',co['new_count']==len(cl)==62 and cl==co['records']and hashlib.sha256(raw(co['jsonl'])).hexdigest()==co['jsonl_sha256']and hashlib.sha256(canon(cl)).hexdigest()==co['digest']and all(x['name']==s[0]and x['carrier']==s[1]and x['values']==s[2]and x['guards']==byid[s[1]]['guards']for x,s in zip(cl,spec)))
assembly=read('campaign-code/theory388/root/record-assembly-input-v1.json');wm='theory388-work-evidence-manifest-v1.json';work=read(wm);ck('11 work phases with current evidence',len(work['works'])==len(assembly['work_groups'])==11)
for w,g in zip(work['works'],assembly['work_groups']):
 n=g['number'];ep=f'evidence/Theory388-work-{n}-v1.json';e=read(ep);text=raw(w['path']).decode()
 ck('work '+str(n)+' exact statements/residuals/evidence',w['path']==f'work-{n}.md'and pin(w['path'])==w and ep in text and e['records']==g['record_ids']and e['statements']==[byid[i]['statement']for i in g['record_ids']]and e['remaining_operands']==[byid[i]['remaining_operand']for i in g['record_ids']]and all(byid[i]['statement']in text for i in g['record_ids'])and e['admission']==pin('campaign-code/theory388/root/scoped-math-admission-v2.json')and e['all_broad_original_parents_pending']is True)
 walk(e,ep)
ck('publication summary62/21/155 and no native additions',publication['scoped_mathematical_records']==62 and publication['new_checked_services']==21 and publication['total_checked_services']==155 and publication['new_native_rules']==publication['new_native_interfaces']==0)
ck('no current manual placeholders remain',not any(s in raw('search-manual.md').decode()for s in ['{total}','{scoped}','{pending}','{new_records}','{new_services}','{services}']))
for path in [cfgpath,published,regpath,reportpath,libpath,atlaspath,gpath,cp,wm,liblast['admission']['path']]:walk(read(path),path)
report=dict(schema='Theory388IndependentInstalledArtifactAudit-v1',root_adjudicated=False,automatic_promotions=0,status='PASS'if not fail else'FAIL',checks=checks,failures=fail,counts=dict(records=62,new_services=21,total_services=155,inherited_service_prefix=134,source_associations=116,coordinates=62,work_phases=11),installed_configuration=pin(cfgpath),installed_manual=pin('theory388-search-manual-v1.md'),publication_report=pin(reportpath),checked_manifest_occurrences=refs,unique_files_hashed=len(pins),resolved_json_pointers=pointers,scope='Installed append-only deltas, aliases, authority guards and cross-file references after explicit root activation. No public service/query execution or replay of mathematics; no claim of complete commitment closure, clean git state, remote equality or goal completion.')
(O/'installed-artifact-audit-v1.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k]for k in ['status','failures','counts','checked_manifest_occurrences','unique_files_hashed','resolved_json_pointers']},indent=2))

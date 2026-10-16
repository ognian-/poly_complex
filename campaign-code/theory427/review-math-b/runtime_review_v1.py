from pathlib import Path
import json,hashlib,subprocess,sys,copy,importlib.util
D=Path(__file__).parent; R=Path('.'); P=Path('campaign-code/theory427/runtime/conditional_composition_v1.py')
spec=importlib.util.spec_from_file_location('reviewed_compose427',P);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
base=json.loads(Path('campaign-code/theory427/runtime/requests/c49-new-roundtrip.json').read_text());rows=[]
for name,coeff,rev in [('zero-vector',[0]*8,False),('signed-boundary',[1000000,-1000000,3,-2,5,0,0,1],True)]:
 req=copy.deepcopy(base);next(n for n in req['nodes']if n['id']=='observe')['coefficients']=coeff
 if rev:req['nodes'].reverse()
 q=D/(name+'-request-v1.json');q.write_text(json.dumps(req));child=subprocess.run([sys.executable,'-B',str(P),str(q)],capture_output=True,text=True,timeout=190);out=json.loads(child.stdout);assert child.returncode==0 and out['existence_certified']is False and out['native_composable']is False and out['generic_composition']is False and out['primitive_service_calls']==2 and out['candidate_coefficients']==coeff
 assert len(out['trace'])==2 and out['trace'][1]['response']['result']['interval_consistency_only']is True
 (D/(name+'-response-v1.json')).write_text(child.stdout);rows.append({'name':name,'accepted':True,'primitive_calls':2})
changes=[]
for name,edit in [('float',lambda q: q['nodes'][0]['coefficients'].__setitem__(1,1.0)),('duplicate-dependency',lambda q:q['nodes'][1].__setitem__('depends_on',['observe','observe'])),('binding-list',lambda q:q['nodes'][1].__setitem__('bindings',[])),('missing-node',lambda q:q['nodes'].pop()),('oversized-negative',lambda q:q['nodes'][0]['coefficients'].__setitem__(4,-1000001)),('authority-in-node',lambda q:q['nodes'][0].__setitem__('existence_certified',True))]:
 q=copy.deepcopy(base);edit(q)
 try:m.validate(q)
 except (ValueError,TypeError):rows.append({'name':name,'accepted':False,'primitive_calls':0})
 else:raise AssertionError(name)
for raw in [b'{"a":0,"a":1}',b'{"x":Infinity}']:
 try:m.parse(raw)
 except ValueError:pass
 else:raise AssertionError('bad parser input')
# Pin/authority inspection of all producer boundary receipts, without claiming independent execution of 33 cases.
b=json.loads(Path('campaign-code/theory427/runtime/boundary-controls-v1.json').read_text());assert b['controls']==33 and b['passes']==33
for row in b['rows']:
 for name in ['request','response']:
  p=row[name];raw=Path(p['path']).read_bytes();assert len(raw)==p['bytes']and hashlib.sha256(raw).hexdigest()==p['sha256']
 if row['name'].startswith('c49-')and row['expected_accept']:
  o=json.loads(Path(row['response']['path']).read_text());assert o['existence_certified']is False and o['automatic_promotions']==0
front=[]
for stem in ['reviewed_frontier_qualified','current_atlas_search_qualified']:
 old=Path('apoly/'+stem+'_426.py').read_text();new=Path('apoly/'+stem+'_427.py').read_text();assert old.replace('426','427')==new;front.append(stem)
(D/'runtime-review-output-v1.json').write_text(json.dumps({'schema':'Theory427IndependentRuntimeReview-v1','status':'PASS','controls':rows,'actual_child_calls':4,'producer_receipts_pin_and_authority_inspected':33,'producer_receipts_reexecuted':0,'frontends_exact_version_substitution':front,'conditional_authority_preserved':True,'scope':'Two fixed nodes only; strict JSON, integer coefficients, graph order, exact binding and pinned child semantics. No arbitrary AST or native promotion. Production configuration activation remains a separate publication check.','automatic_promotions':0},indent=2)+'\n')
print('PASS runtime review',len(rows),'checks,4 actual child calls')

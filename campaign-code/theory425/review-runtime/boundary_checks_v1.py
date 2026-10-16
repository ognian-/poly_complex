from pathlib import Path
import importlib.util,json,hashlib,tempfile,sys,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;U=R/'campaign-code/theory425/runtime'
sp=importlib.util.spec_from_file_location('candidate',U/'published_candidates_v1.py');w=importlib.util.module_from_spec(sp);sp.loader.exec_module(w)
rows=[]
# Independent disposable endpoint simulations; immutable author files untouched.
for mode in ['persistent-dependency','persistent-caller','restored-dependency','child-native-claim','child-promotion-claim','malformed-child']:
 with tempfile.TemporaryDirectory(prefix='t425-review-boundary-')as tmp:
  root=Path(tmp);dep=root/'datum';dep.write_bytes(b'alpha');request=root/'request.json';request.write_bytes((D/'fresh-old6-halfminusA0-request.json').read_bytes());script=root/'worker.py'
  text='from pathlib import Path\nimport json\n'
  if mode in ['persistent-dependency','restored-dependency']:text+='Path('+repr(str(dep))+').write_bytes(b"beta")\n'
  if mode=='restored-dependency':text+='Path('+repr(str(dep))+').write_bytes(b"alpha")\n'
  if mode=='persistent-caller':text+='Path('+repr(str(request))+').write_bytes(b"different")\n'
  value=dict(status='PASS',native_composable=mode=='child-native-claim',automatic_promotions=int(mode=='child-promotion-claim'))
  text+='print('+repr('not-json')+')\n'if mode=='malformed-child'else'print('+repr(json.dumps(value))+')\n';script.write_text(text)
  w.ROOT=root;w.specs=lambda:{'c49-old-loops':dict(command=[sys.executable,str(script)],dependencies=[dict(path='datum',bytes=5,sha256=hashlib.sha256(b'alpha').hexdigest())])}
  value=w.safe_execute('c49-old-loops',request);assert(value['status']=='CHECKED-INSTANCE')==(mode=='restored-dependency');rows.append(dict(mode=mode,result=value,review_simulation=True,actual_mathematics=False))
# Resolver must reject actual pin/pointer/id drift on its trusted registry boundary.
sp=importlib.util.spec_from_file_location('resolver',U/'resolve_contract_documents_v1.py');r=importlib.util.module_from_spec(sp);sp.loader.exec_module(r)
old=json.loads((R/'campaign-code/theory424/runtime/producer-contracts-v1.json').read_text());reference=old['records'][-1]['record_refs'][0];base=r.resolve(reference);assert base['id']==reference['id']
resolver=[]
for mode in ['hash','length','id','pointer','negative-index']:
 q=copy.deepcopy(reference)
 if mode=='hash':q['record']['manifest']['sha256']='0'*64
 if mode=='length':q['record']['manifest']['bytes']+=1
 if mode=='id':q['id']='not-the-document'
 if mode=='pointer':q['record']['json_pointer']='/does-not-exist'
 if mode=='negative-index':q['record']['json_pointer']='/rows/-1'
 try:r.resolve(q);raise AssertionError('accepted '+mode)
 except(ValueError,KeyError):resolver.append(mode)
out=dict(schema='Theory425IndependentRuntimeBoundaries-v1',status='PASS-SCOPE-QUALIFIED',endpoint_simulations=rows,resolver_hostiles=resolver,resolver_scope='Read-only lookup of trusted frozen registry references; not a general untrusted URL or filesystem resolver.',unchanged_author_files=True,automatic_promotions=0)
(D/'independent-boundary-checks-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS six boundary simulations and five resolver hostiles')

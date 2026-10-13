"""Actual projection size plus isolated immutable-storage hostile controls; no capture."""
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
from contextlib import contextmanager
import importlib.util,inspect,json,tempfile
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
spec=importlib.util.spec_from_file_location('projection_store_candidate',HERE/'transition_exact_closure_v3.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
results=[]
def read(ref):
 path=ref['path']if isinstance(ref,dict)else ref
 raw=(ROOT/path).read_bytes()
 if isinstance(ref,dict):assert dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())==ref
 return json.loads(raw)
def pin(path):
 raw=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
pointer=read('research-frontier-current.json');scope=read(pointer['commitment_scope']);inputs=read(pointer['root_input_versions'])['inputs']
view=read(scope['operative_binding_view']);coverage=read(pointer['current_receiver_coverage']);life=read(inputs['local_debt_lifecycle'])
projection=m.operative_coverage(scope,view,coverage,life)
projection['opening_investigation_coverage']=pointer['current_receiver_coverage'];projection['exact_completed_lifecycle']=inputs['local_debt_lifecycle']
raw=(json.dumps(projection,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode()
assert 1_000_000<len(raw)<100_000_000 and len(projection['rows'])==2288 and len(coverage['rows'])==2290
assert json.loads(raw)==projection
original={(r['commitment_id'],r['facet_id']):r for r in coverage['rows']}
assert all(row==original[(row['commitment_id'],row['facet_id'])]for row in projection['rows'])
assert projection['historical_contexts']==5307 and projection['active_contexts']==5211
results.append(dict(name='actual complete uncompressed projection underdecimal100MB',status='PASS',bytes=len(raw),sha256=sha256(raw).hexdigest(),opening_rows=2290,pending_rows=2288,all_pending_row_fields_identical=True,parse_equal=True))
@contextmanager
def isolated():
 with tempfile.TemporaryDirectory(prefix='poly-projection-store-')as tmp:
  root=Path(tmp)/'repo';out=root/'campaign-code/theory395-398/engineering';out.mkdir(parents=True)
  with patch.object(m.base,'ROOT',root),patch.object(m.base,'OUT',out):yield root,out

def reject(name,fn):
 try:fn()
 except (ValueError,KeyError,TypeError,FileNotFoundError):results.append(dict(name=name,status='HOSTILE-REJECTED'))
 else:raise AssertionError(name)
with isolated()as(root,out):
 ref=m.store_projection(m.PROJECTION_PATH,raw);target=out/m.PROJECTION_PATH
 assert target.read_bytes()==raw and ref['bytes']==len(raw)and ref['sha256']==sha256(raw).hexdigest()
 stat=target.stat();same=m.store_projection(m.PROJECTION_PATH,raw);assert same==ref and target.stat().st_mtime_ns==stat.st_mtime_ns
 results.append(dict(name='actual bytes stored atomically in temporary fixture and identical replay is no-op',status='PASS'))
 reject('immutable different bytes',lambda:m.store_projection(m.PROJECTION_PATH,b'different'))
 assert target.read_bytes()==raw
with isolated()as(root,out):
 reject('exactdecimal100MB cap',lambda:m.store_projection(m.PROJECTION_PATH,bytes(100_000_000)))
 reject('other artifact cannot use large store',lambda:m.store_projection('captures-v1/theory398/predecessor-pointer-v1.json',raw))
 reject('different campaign cannot use large store',lambda:m.store_projection('captures-v1/theory399/operative-receiver-coverage-v1.json',raw))
 reject('traversal path rejected',lambda:m.store_projection('../operative-receiver-coverage-v1.json',raw))
 reject('absolute path rejected',lambda:m.store_projection(str(out/m.PROJECTION_PATH),raw))
 reject('nonbytes rejected',lambda:m.store_projection(m.PROJECTION_PATH,raw.decode()))
 reject('other outputs retain original1MB cap',lambda:m.base.store('captures-v1/theory398/other.json',bytes(1_000_000)))
 assert not(out/m.PROJECTION_PATH).exists()
with isolated()as(root,out):
 target=out/m.PROJECTION_PATH;target.parent.mkdir(parents=True);destination=root/'elsewhere.json';destination.write_bytes(b'existing');target.symlink_to(destination)
 reject('symlink target rejected',lambda:m.store_projection(m.PROJECTION_PATH,raw));assert destination.read_bytes()==b'existing'
with isolated()as(root,out):
 elsewhere=root/'elsewhere';elsewhere.mkdir();(out/'captures-v1').symlink_to(elsewhere,target_is_directory=True)
 reject('symlink parent rejected',lambda:m.store_projection(m.PROJECTION_PATH,raw));assert not list(elsewhere.iterdir())
with isolated()as(root,out):
 wrong=root/'wrong';wrong.mkdir()
 with patch.object(m.base,'OUT',wrong):reject('different engineering directory rejected',lambda:m.store_projection(m.PROJECTION_PATH,raw))
 assert not list(wrong.iterdir())
with isolated()as(root,out):
 target=out/m.PROJECTION_PATH;target.parent.mkdir(parents=True);target.write_bytes(raw)
 original_pin=m.base.pin
 def changed_pin(path):
  Path(path).write_bytes(b'concurrent changed projection')
  return original_pin(path)
 with patch.object(m.base,'pin',side_effect=changed_pin):reject('changed bytes between immutable comparison and final pin',lambda:m.store_projection(m.PROJECTION_PATH,raw))
with isolated()as(root,out):
 original_pin=m.base.pin
 def changed_new_pin(path):
  Path(path).write_bytes(b'concurrent changed newly stored projection')
  return original_pin(path)
 with patch.object(m.base,'pin',side_effect=changed_new_pin):reject('changed bytes between new immutable installation and final pin',lambda:m.store_projection(m.PROJECTION_PATH,raw))
original_store=m.base.store;store_source=inspect.getsource(original_store);configured=m.configured_base()
assert configured.store is original_store and inspect.getsource(configured.store)==store_source
assert configured.store_projection is m.store_projection
assert {'store_projection','store'}<=set(configured.capture.__code__.co_names)
outputs=m.engine(398);assert len(outputs)==14
results.append(dict(name='actual configured capture retains original store and adds only the projection route',status='PASS',original_store_cap=1_000_000,engine_roles=14,capture_executed=False))
# Every previously sealed artifact remains exact.
previous=read('campaign-code/theory397/closure-extension/seal-v3.json')
for row in previous['files']:assert pin(ROOT/row['path'])==row
results.append(dict(name='all previous sealed files unchanged',status='PASS',files=len(previous['files'])))
receipt=dict(schema='Theory398ProjectionStorageControls-v3',status='PASS',automatic_promotions=0,actual_capture_executed=False,authoritative_writes_performed=False,fixture_writes_only=True,implementation=pin(HERE/'transition_exact_closure_v3.py'),previous_transition=m.PREVIOUS_TRANSITION,actual_coverage=pointer['current_receiver_coverage'],actual_successor=pointer['commitment_scope'],actual_lifecycle=inputs['local_debt_lifecycle'],controls=results)
path=HERE/'projection-store-controls-v4.json';encoded=(json.dumps(receipt,indent=2)+'\n').encode()
if path.exists():assert path.read_bytes()==encoded
else:path.write_bytes(encoded)
print(json.dumps(dict(status='PASS',controls=len(results),actual_projection_bytes=len(raw),actual_capture_executed=False)))

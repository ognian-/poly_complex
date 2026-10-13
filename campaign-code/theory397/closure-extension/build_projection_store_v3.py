"""Add one allowlisted large JSON store; preserve every sealed predecessor byte."""
from pathlib import Path
from hashlib import sha256
import ast,json
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
previous=HERE/'transition_exact_closure_v2.py';raw=previous.read_bytes()
ref=dict(path=str(previous.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
text=raw.decode().replace('import argparse,ast,importlib.util,inspect,json,sys','import argparse,ast,importlib.util,inspect,json,sys,os,tempfile')
text=text.replace("manifest=json.loads((ROOT/MANIFEST_PATH).read_bytes())", "manifest=json.loads((ROOT/MANIFEST_PATH).read_bytes())\nPREVIOUS_TRANSITION="+repr(ref))
text=text.replace("def check_dependencies(installed=False):\n", "def check_dependencies(installed=False):\n need(pin(PREVIOUS_TRANSITION['path'])==PREVIOUS_TRANSITION,'Changed sealed transition predecessor')\n")
anchor='def configured_base():\n'
addition='''PROJECTION_PATH='captures-v1/theory398/operative-receiver-coverage-v1.json'
PROJECTION_CAP=100_000_000

def store_projection(path,raw):
 """The sole large capture artifact: immutable uncompressed exact pending view."""
 need(path==PROJECTION_PATH,'Large-artifact storage is limited to the exact operative projection')
 need(type(raw)is bytes and len(raw)<PROJECTION_CAP,'Projection must be bytes strictly below decimal100MB')
 root=Path(base.ROOT);out=Path(base.OUT)
 need(out==root/'campaign-code/theory395-398/engineering' and out.resolve()==out,'Exact nonsymlink engineering directory required')
 target=out/path
 need(target.resolve()==target and target.is_relative_to(out) and not target.is_symlink(),'Contained nonsymlink projection required')
 def checked_pin():
  need(target.resolve()==target and not target.is_symlink(),'Projection changed before pin')
  result=base.pin(target)
  need(result==dict(path=str(target.relative_to(root)),bytes=len(raw),sha256=sha256(raw).hexdigest()),'Stored projection bytes changed during final pin')
  need(target.resolve()==target and not target.is_symlink(),'Projection changed after pin')
  return result
 if target.exists():
  need(target.is_file()and target.read_bytes()==raw,'Immutable projection already differs')
  return checked_pin()
 target.parent.mkdir(parents=True,exist_ok=True)
 need(target.parent.resolve()==target.parent and target.resolve()==target and not target.is_symlink(),'Projection path changed during directory creation')
 fd,temp=tempfile.mkstemp(prefix='.'+target.name+'.',dir=target.parent)
 try:
  with os.fdopen(fd,'wb')as stream:stream.write(raw);stream.flush();os.fsync(stream.fileno())
  try:os.link(temp,target)
  except FileExistsError:
   need(not target.is_symlink()and target.resolve()==target and target.is_file()and target.read_bytes()==raw,'Concurrent immutable projection differs')
 finally:os.unlink(temp)
 return checked_pin()

'''
assert text.count(anchor)==1;text=text.replace(anchor,addition+anchor)
old="projection_ref=store(f'captures-v1/theory{n}/operative-receiver-coverage-v1.json'"
assert text.count(old)==1;text=text.replace(old,"projection_ref=store_projection(f'captures-v1/theory{n}/operative-receiver-coverage-v1.json'")
old='base.execution_dependencies=execution_dependencies;base.operative_coverage=operative_coverage'
assert text.count(old)==1;text=text.replace(old,old+';base.store_projection=store_projection')
ast.parse(text)
target=HERE/'transition_exact_closure_v3.py'
if target.exists():assert target.read_text()==text
else:target.write_text(text)
print(json.dumps(dict(path=str(target.relative_to(ROOT)),bytes=target.stat().st_size,sha256=sha256(target.read_bytes()).hexdigest(),previous=ref)))

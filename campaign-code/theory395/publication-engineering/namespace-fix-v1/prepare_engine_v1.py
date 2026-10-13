"""Prepare additive publication engine versions for explicit blind namespaces."""
from pathlib import Path
from hashlib import sha256
import ast,difflib,json
R=Path(__file__).resolve().parents[4];HERE=Path(__file__).resolve().parent;P=R/'campaign-code/theory395/publication-prep';OUT=HERE/'staged'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(path,raw):
 if path.exists():assert path.read_bytes()==raw,path
 else:path.write_bytes(raw)
def enc(j):return(json.dumps(j,sort_keys=True,indent=2)+'\n').encode()
def inventory(value,pointer=''):
 rows=[]
 if isinstance(value,dict):
  if {'path','bytes','sha256'}<=value.keys():rows.append(dict(json_pointer=pointer,reference={k:value[k]for k in ('path','bytes','sha256')}))
  for key,item in sorted(value.items()):rows+=inventory(item,pointer+'/'+key.replace('~','~0').replace('/','~1'))
 elif isinstance(value,list):
  for i,item in enumerate(value):rows+=inventory(item,pointer+'/'+str(i))
 return rows
packet=R/'campaign-code/theory395/blind/advisory-v1.json';occurrences=inventory(json.loads(packet.read_bytes()));assert len(occurrences)==9
for row in occurrences:
 ref=row['reference'];assert pin(R/ref['path'])==ref
namespace=dict(schema='ReferenceNamespaceDeclaration-v1',packet=pin(packet),namespace='repository-relative',reference_base=None,pin_occurrences=occurrences,pin_occurrence_count=9,automatic_promotions=0,authority='Explicit evidence-path namespace only; no mathematical promotion, source execution or benchmark gate discharge.',namespace_inferred_at_runtime=False)
write(OUT/'blind-reference-namespace-v1.json',enc(namespace))
old=(P/'preflight_v3.py').read_text()
addition='''
BLIND_NAMESPACE=D+'publication-prep/blind-reference-namespace-v1.json'

def reference_inventory(value, pointer=''):
    """Literal occurrences, not guessed resolution or recursive source imports."""
    rows=[]
    if isinstance(value,dict):
        if {'path','bytes','sha256'} <= value.keys():
            rows.append(dict(json_pointer=pointer,reference={k:value[k] for k in ('path','bytes','sha256')}))
        for key,child in sorted(value.items()):
            rows.extend(reference_inventory(child,pointer+'/'+key.replace('~','~0').replace('/','~1')))
    elif isinstance(value,list):
        for i,child in enumerate(value):
            rows.extend(reference_inventory(child,pointer+'/'+str(i)))
    return rows

def check_declared_packet_refs(path, seen=None, declaration=None):
    """A frozen packet declares one namespace; there is no existence fallback."""
    require(path==D+'blind/advisory-v1.json','Namespace declaration is scoped to the actual blind packet')
    declaration=read(BLIND_NAMESPACE) if declaration is None else declaration
    require(declaration.get('schema')=='ReferenceNamespaceDeclaration-v1','Unknown reference namespace schema')
    require(type(declaration.get('automatic_promotions')) is int and declaration['automatic_promotions']==0,'Namespace promotion boundary')
    require(declaration.get('namespace_inferred_at_runtime') is False,'Inferred namespaces are not accepted')
    require(declaration.get('packet')==pin(path),'Namespace declaration names stale or different packet bytes')
    value=read(path);occurrences=reference_inventory(value)
    require(type(declaration.get('pin_occurrence_count'))is int and declaration['pin_occurrence_count']==len(occurrences),'Reference occurrence count differs')
    require(declaration.get('pin_occurrences')==occurrences,'Literal reference inventory differs')
    namespace=declaration.get('namespace')
    require(namespace in ('repository-relative','basename-local'),'Unknown reference namespace')
    base=None if namespace=='repository-relative' else D+'blind'
    require(declaration.get('reference_base')==base,'Namespace and explicit base disagree')
    for row in occurrences:
        ref=row['reference'];source=Path(ref['path'])
        require(type(ref['path'])is str and not source.is_absolute() and '..'not in source.parts,'Namespace contains unsafe path')
        require(type(ref['bytes'])is int and ref['bytes']>=0,'Invalid reference byte count')
        if namespace=='repository-relative':
            target=ROOT/source
            require(target.resolve().is_relative_to(ROOT) and not target.is_symlink(),'Repository reference escapes root or is symlinked')
    return check_refs(value,seen,reference_base=base)

'''
needle="def validate(stage='publish'):";assert old.count(needle)==1;new=old.replace(needle,addition+needle)
needle="            check_refs(read(path), seen, reference_base=D+'blind' if path==D+'blind/advisory-v1.json' else None)";assert new.count(needle)==1
new=new.replace(needle,"            if path==D+'blind/advisory-v1.json':\n                check_declared_packet_refs(path,seen)\n            else:\n                check_refs(read(path),seen)")
versions={'preflight_v3.py':('preflight_v4.py',new),'run_publication_v13.py':('run_publication_v14.py',None),'publish_scoped_math_v8.py':('publish_scoped_math_v9.py',None),'assemble_records_v10.py':('assemble_records_v11.py',None),'finalize_continuity_v5.py':('finalize_continuity_v6.py',None)}
records=[]
for name,(target,value)in versions.items():
 source=(P/name).read_text()
 if value is None:
  assert source.count('from preflight_v3 import ')==1;value=source.replace('from preflight_v3 import ','from preflight_v4 import ')
  if name=='run_publication_v13.py':
   for x,y in [('publish_scoped_math_v8.py','publish_scoped_math_v9.py'),('assemble_records_v10.py','assemble_records_v11.py'),('finalize_continuity_v5.py','finalize_continuity_v6.py')]:assert value.count(x)==1;value=value.replace(x,y)
 ast.parse(value);write(OUT/target,value.encode());write(HERE/(target+'.diff'),''.join(difflib.unified_diff(source.splitlines(True),value.splitlines(True),fromfile=str((P/name).relative_to(R)),tofile='campaign-code/theory395/publication-prep/'+target)).encode())
 records.append(dict(source=pin(P/name),candidate=pin(OUT/target),destination='campaign-code/theory395/publication-prep/'+target))
records.append(dict(candidate=pin(OUT/'blind-reference-namespace-v1.json'),destination='campaign-code/theory395/publication-prep/blind-reference-namespace-v1.json'))
write(HERE/'install-plan-v1.json',enc(dict(schema='Theory395ExplicitNamespaceEnginePlan-v1',files=records,automatic_promotions=0,root_installation_required=True,authoritative_writes=0,namespace='repository-relative',actual_pin_occurrences=9,old_engine_files_unchanged=True)))
print('Staged5 additive engine versions and exact9-pin namespace declaration; no installation.')

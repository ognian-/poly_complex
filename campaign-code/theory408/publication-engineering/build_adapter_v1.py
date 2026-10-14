"""Flatten exact effective407 publication logic and final qualification closure.

Preparation only: outputs are restricted to408 engineering/prep; no root,
ledger, atlas, live alias, corpus or Git mutations. The final407 closure's
snapshot naming and qualification pointers receive explicit408 adaptations.
"""
from pathlib import Path
from hashlib import sha256
import ast, importlib.util, io, json, tokenize
ROOT=Path(__file__).resolve().parents[3]
PREFIX='campaign-code/theory408/'
OLD='campaign-code/theory407/publication-engineering/inherited_logic_v1.py'
OLD_SHA='a7e1752bf7dc69df22578b2a05df82186d51ae1fbca987e53d285aea1cb7f579'
FINAL='campaign-code/theory407/review-runtime/qualification-extension-v1/finish_with_qualification_v2.py'
FINAL_SHA='f475dec4431b32d06623de2b8d03dfb7d81ab883a587293e1bf972a237d6c9d7'
EXTENSION='campaign-code/theory407/review-runtime/qualification-extension-v1/extend_qualifications_v1.py'
EXTENSION_SHA='26f9a6caafaa691c747a8fc53ebd58c93614df6425440c3cf16a9bb8269d992c'

def pin(path):
 b=(ROOT/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(path,raw):
 if not path.startswith((PREFIX+'publication-engineering/',PREFIX+'publication-prep/')):raise ValueError('Engineering output boundary')
 p=ROOT/path
 if p.resolve()!=p or p.is_symlink():raise ValueError('Nonliteral output')
 p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists()and p.read_bytes()!=raw:raise ValueError('Immutable output differs: '+path)
 if not p.exists():p.write_bytes(raw)
 return pin(path)
def encode(v):return(json.dumps(v,indent=2,sort_keys=True)+'\n').encode()

LOADER='''"""Pinned effective407 implementations; explicit408 namespace and closure migration.

Historical evidence is never transposed. Runtime loads only these local source
snapshots, with exact hashes; no ancestor wrapper execution occurs.
"""
from pathlib import Path
from hashlib import sha256
import io,json,re,tokenize
ROOT=Path(__file__).resolve().parents[3]
MANIFEST=__MANIFEST__
def need(ok,message):
 if not ok:raise ValueError(message)
def raw(ref):
 path=ROOT/ref['path'];need(path.resolve()==path and not path.is_symlink(),'Pinned source is not a literal nonsymlink path')
 value=path.read_bytes();need(len(value)==ref['bytes'] and sha256(value).hexdigest()==ref['sha256'],'Changed exact implementation: '+ref['path']);return value
_spec=json.loads(raw(MANIFEST));SOURCES=_spec['sources']
def advance_token(value):
 mapping={'406':'407','407':'408','408':'409'}
 value=re.sub(r'(?i)(theory|(?<![A-Za-z0-9])t)(406|407|408)(?![0-9])',lambda m:m[1]+mapping[m[2]],value)
 return re.sub(r'(?<![A-Za-z0-9_])(406|407|408)(?![A-Za-z0-9_])',lambda m:mapping[m[1]],value)
def advance(text):
 kinds={tokenize.STRING,tokenize.NAME,tokenize.COMMENT}
 if hasattr(tokenize,'FSTRING_MIDDLE'):kinds.add(tokenize.FSTRING_MIDDLE)
 tokens=[]
 for token in tokenize.generate_tokens(io.StringIO(text).readline):
  value=token.string
  if token.type==tokenize.NUMBER and value in ('406','407','408'):value=str(int(value)+1)
  elif token.type in kinds:value=advance_token(value)
  tokens.append(token._replace(string=value))
 return tokenize.untokenize(tokens)
def source_for(role):
 need(role in SOURCES,'Unknown implementation role')
 text=advance(raw(SOURCES[role]).decode())
 if role=='publication-engineering/finish_campaign_v1.py':
  need(text.count('theory408-search-current-v2.json')==6 and text.count('theory408-search-manual-v2.md')==5,'Final407 closure snapshot sites differ')
  text=text.replace('theory408-search-current-v2.json','theory408-search-current-v1.json').replace('theory408-search-manual-v2.md','theory408-search-manual-v1.md')
  old=" refs.update(current_qualification_extension='campaign-code/theory408/root/current-qualification-extension-v1.json',current_qualified_record_manifest='campaign-code/theory408/root/reviewed-record-receiver-qualifications-v2.json')"
  new=" refs.update(current_qualified_record_manifest=read('theory408-search-current-v1.json')['reviewed_frontier']['current_receiver_qualifications']['path'])"
  need(text.count(old)==1,'Final407 qualification pointer site differs');text=text.replace(old,new)
  old=" for key in ['current_scope_qualification','current_search_deployment_repair']:"
  new=" for key in ['current_scope_qualification','current_search_deployment_repair','current_qualification_extension']:"
  need(text.count(old)==1,'Predecessor extension provenance site differs');text=text.replace(old,new)
 compile(text,str(ROOT/'campaign-code/theory408'/role),'exec')
 return text
def execute(role,namespace):
 path=ROOT/'campaign-code/theory408'/role
 need(Path(namespace['__file__']).resolve()==path,'Wrapper role/path mismatch')
 exec(compile(source_for(role),str(path),'exec'),namespace)
def dependencies():return[MANIFEST,*SOURCES.values(),*_spec['original_dependencies']]
'''

def main():
 for p,h in [(OLD,OLD_SHA),(FINAL,FINAL_SHA),(EXTENSION,EXTENSION_SHA)]:
  if pin(p)['sha256']!=h:raise ValueError('Predecessor implementation digest differs: '+p)
 spec=importlib.util.spec_from_file_location('verified407',ROOT/OLD);old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
 effective={};provenance=[];numeric=[]
 for role in old.SOURCES:
  wrapper='campaign-code/theory407/'+role;tree=ast.parse((ROOT/wrapper).read_text())
  if len(tree.body)!=11 or ast.unparse(tree.body[-1])!=f'_module.execute({role!r}, globals())':raise ValueError('Unreviewed role override: '+role)
  effective[role]=old.source_for(role);provenance.append(dict(role=role,wrapper=pin(wrapper),adapter=pin(OLD)))
 role='publication-engineering/finish_campaign_v1.py';original=effective[role]
 if sha256(original.encode()).hexdigest()!='23ac67b587443b2d62f0a363a6150cc8300daa4765e7924b6fbc8bf88e40fca8':raise ValueError('Final closure base differs')
 # Exact final407 wrapper's literal11-site revision and two-pointer insertion.
 if original.count('theory407-search-current-v1.json')!=6 or original.count('theory407-search-manual-v1.md')!=5:raise ValueError('Final closure sites differ')
 code=original.replace('theory407-search-current-v1.json','theory407-search-current-v2.json').replace('theory407-search-manual-v1.md','theory407-search-manual-v2.md')
 anchor=" for key in ['current_scope_qualification','current_search_deployment_repair']:"
 insertion=" refs.update(current_qualification_extension='campaign-code/theory407/root/current-qualification-extension-v1.json',current_qualified_record_manifest='campaign-code/theory407/root/reviewed-record-receiver-qualifications-v2.json')\n"+anchor
 if code.count(anchor)!=1:raise ValueError('Final closure frontier anchor differs')
 effective[role]=code.replace(anchor,insertion)
 provenance.append(dict(role=role,final_override=pin(FINAL),extension_implementation=pin(EXTENSION),reconstruction='Exact pinned final407 closure source, before explicit408 snapshot/pointer migration.'))
 sources={}
 for role,text in effective.items():
  if '_module.execute'in text:raise ValueError('Recursive wrapper remained')
  compile(text,role,'exec')
  for token in tokenize.generate_tokens(io.StringIO(text).readline):
   if token.type==tokenize.NUMBER and token.string in('406','407','408'):numeric.append(dict(role=role,line=token.start[0],column=token.start[1],old=token.string,new=str(int(token.string)+1),code=token.line.strip()))
  sources[role]=freeze(PREFIX+'publication-engineering/effective-theory407/'+role+'.txt',text.encode())
 # Original dependencies are provenance only. Local sources are the runtime inputs.
 manifest=dict(schema='Theory408EffectivePredecessorImplementation-v1',automatic_promotions=0,root_adjudicated=False,sources=sources,provenance=provenance,original_dependencies=old.dependencies()+[pin(FINAL),pin(EXTENSION)],numeric_campaign_sites=numeric,closure_migration=dict(predecessor_snapshots=['theory407-search-current-v2.json','theory407-search-manual-v2.md'],new_snapshots=['theory408-search-current-v1.json','theory408-search-manual-v1.md'],inherited_qualification_count=24,inherited_service_count=233,closure_conditions_removed=0,predecessor_extension_retained_under_inherited_pointer=True),scope='Exact effective407 engineering plus final v2 closure, locally materialized.408 inherits operative24 qualifications from captured final407 config; no fabricated current extension.')
 manifest_ref=freeze(PREFIX+'publication-engineering/effective-predecessor-manifest-v1.json',encode(manifest))
 loader_ref=freeze(PREFIX+'publication-engineering/inherited_logic_v1.py',LOADER.replace('__MANIFEST__',repr(manifest_ref)).encode())
 for role in sources:
  wrapper=f'''"""Theory408 adapter of exact flattened predecessor logic."""
from pathlib import Path as _Path
from hashlib import sha256 as _sha256
import importlib.util as _util
_loader=_Path(__file__).resolve().parents[3]/'campaign-code/theory408/publication-engineering/inherited_logic_v1.py'
_raw=_loader.read_bytes()
if _sha256(_raw).hexdigest()!={loader_ref['sha256']!r}:raise ValueError('Theory408 implementation adapter changed')
_spec=_util.spec_from_file_location('_theory408_inherited_logic',_loader)
_module=_util.module_from_spec(_spec)
exec(compile(_raw,str(_loader),'exec'),_module.__dict__)
_module.execute({role!r},globals())
'''
  freeze(PREFIX+role,wrapper.encode())
 helper='publication-engineering/json_command_output_v1.py';freeze(PREFIX+helper,(ROOT/'campaign-code/theory407'/helper).read_bytes())
 print(json.dumps(dict(status='PASS-ENGINEERING-ONLY',sources=len(sources),numeric_campaign_sites=len(numeric),manifest=manifest_ref,adapter=loader_ref,publication_run=False,ledger_mutations=0,automatic_promotions=0)))
if __name__=='__main__':main()

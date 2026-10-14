"""Freeze effective Theory405 publication logic and bind a Theory406 adapter.

Writes only this campaign's publication engineering/preparation directories.
Publication, authority adoption, ledger mutation, activation and Git are never
executed here. Historical sources and mathematical artifacts stay byte exact.
"""
from pathlib import Path
from hashlib import sha256
import ast, importlib.util, io, json, re, tokenize

ROOT = Path(__file__).resolve().parents[3]
PREFIX = 'campaign-code/theory406/'
OLD = 'campaign-code/theory405/publication-engineering/inherited_logic_v2.py'
OLD_SHA = 'd7d92fcfd7db4f9158db17f6da9d960415f0dbaa0ba5ecd8af3f384061c445c2'

def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

def freeze(path, raw):
    assert path.startswith((PREFIX+'publication-engineering/', PREFIX+'publication-prep/'))
    target = ROOT/path
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and target.read_bytes() != raw:
        raise ValueError('Immutable engineering output differs: '+path)
    target.write_bytes(raw)
    return pin(path)

def encode(value):
    return (json.dumps(value, indent=2, sort_keys=True)+'\n').encode()

LOADER = '''"""Digest-pinned effective Theory405 logic in the Theory406 namespace.

Only reviewed campaign tokens change. Frozen predecessor snapshots, mathematical
artifacts and source hashes do not. There is no recursive wrapper execution or
authority inference. Python 3.14 FSTRING_MIDDLE tokens are explicitly included.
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
 mapping={'404':'405','405':'406','406':'407'}
 value=re.sub(r'(?i)(theory|(?<![A-Za-z0-9])t)(404|405|406)(?![0-9])',lambda m:m[1]+mapping[m[2]],value)
 return re.sub(r'(?<![A-Za-z0-9_])(404|405|406)(?![A-Za-z0-9_])',lambda m:mapping[m[1]],value)
def advance(text):
 kinds={tokenize.STRING,tokenize.NAME,tokenize.COMMENT}
 if hasattr(tokenize,'FSTRING_MIDDLE'):kinds.add(tokenize.FSTRING_MIDDLE)
 tokens=[]
 for token in tokenize.generate_tokens(io.StringIO(text).readline):
  value=token.string
  if token.type==tokenize.NUMBER and value in ('404','405','406'):value=str(int(value)+1)
  elif token.type in kinds:value=advance_token(value)
  tokens.append(token._replace(string=value))
 return tokenize.untokenize(tokens)
def source_for(role):
 need(role in SOURCES,'Unknown implementation role')
 text=advance(raw(SOURCES[role]).decode())
 compile(text,str(ROOT/'campaign-code/theory406'/role),'exec')
 return text
def execute(role,namespace):
 path=ROOT/'campaign-code/theory406'/role
 need(Path(namespace['__file__']).resolve()==path,'Wrapper role/path mismatch')
 exec(compile(source_for(role),str(path),'exec'),namespace)
def dependencies():return [MANIFEST,*SOURCES.values(),*_spec['original_dependencies']]
'''

def main():
    assert pin(OLD)['sha256'] == OLD_SHA
    spec=importlib.util.spec_from_file_location('verified_theory405_logic',ROOT/OLD)
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    sources={};provenance=[];numeric=[]
    for role in old.SOURCES:
        wrapper='campaign-code/theory405/'+role
        wrapper_text=(ROOT/wrapper).read_text()
        tree=ast.parse(wrapper_text)
        # Every current role is precisely the pinned loader wrapper. Any future
        # wrapper override requires explicit reconstruction instead of omission.
        assert len(tree.body)==11 and ast.unparse(tree.body[-1])==f"_module.execute({role!r}, globals())", wrapper
        assert '_module.execute' not in old.source_for(role)
        text=old.source_for(role)
        for token in tokenize.generate_tokens(io.StringIO(text).readline):
            if token.type==tokenize.NUMBER and token.string in ('404','405','406'):
                numeric.append(dict(role=role,line=token.start[0],column=token.start[1],old=token.string,new=str(int(token.string)+1),code=token.line.strip()))
        ref=freeze(PREFIX+'publication-engineering/effective-theory405/'+role+'.txt',text.encode())
        sources[role]=ref
        provenance.append(dict(role=role,actual_wrapper=pin(wrapper),effective_snapshot=ref,source_adapter=pin(OLD),predecessor_source=old.SOURCES[role]))
    assert len(numeric)==15
    manifest=dict(schema='Theory406EffectivePredecessorImplementation-v1',automatic_promotions=0,root_adjudicated=False,sources=sources,provenance=provenance,original_dependencies=old.dependencies(),numeric_campaign_sites=numeric,scope='Exact effective405 bytes are materialized once; only engineering campaign tokens transpose. No mathematical data, hashes, or historical evidence is rewritten.')
    ref=freeze(PREFIX+'publication-engineering/effective-predecessor-manifest-v1.json',encode(manifest))
    loader=LOADER.replace('__MANIFEST__',repr(ref)).encode()
    loader_ref=freeze(PREFIX+'publication-engineering/inherited_logic_v1.py',loader)
    for role in sources:
        wrapper=f'''"""Theory406 adapter of exact flattened predecessor logic."""
from pathlib import Path as _Path
from hashlib import sha256 as _sha256
import importlib.util as _util
_loader=_Path(__file__).resolve().parents[3]/'campaign-code/theory406/publication-engineering/inherited_logic_v1.py'
_raw=_loader.read_bytes()
if _sha256(_raw).hexdigest()!={loader_ref['sha256']!r}:raise ValueError('Theory406 implementation adapter changed')
_spec=_util.spec_from_file_location('_theory406_inherited_logic',_loader)
_module=_util.module_from_spec(_spec)
exec(compile(_raw,str(_loader),'exec'),_module.__dict__)
_module.execute({role!r},globals())
'''
        freeze(PREFIX+role,wrapper.encode())
    helper='publication-engineering/json_command_output_v1.py'
    freeze(PREFIX+helper,(ROOT/'campaign-code/theory405'/helper).read_bytes())
    # The inherited executable regressions are independently inspectable; tests
    # exercise actual current f-strings, namespace roles and authority gates.
    ns={'__file__':str(ROOT/PREFIX/'publication-engineering/inherited_logic_v1.py')}
    exec(compile(loader,str(ROOT/PREFIX/'publication-engineering/inherited_logic_v1.py'),'exec'),ns)
    test_old='campaign-code/theory405/publication-engineering/test_engineering_v2.py'
    test=ns['advance']((ROOT/test_old).read_text()).replace('import inherited_logic_v2 as logic','import inherited_logic_v1 as logic')
    freeze(PREFIX+'publication-engineering/test_engineering_v1.py',test.encode())
    # These are fixture corrections, not implementation changes. Theory405
    # retained the exact404 context inventory instead of copying it. The token
    # fixture's predecessor number must itself advance into the current range.
    test=test.replace('name="Theory405 theory403 t406 abc404x 405"','name="Theory405 theory404 t406 abc404x 405"')
    test=test.replace("ROOT/'campaign-code/theory405/root/complete-opening-context-inventory-v1.json'","ROOT/'campaign-code/theory404/root/complete-opening-context-inventory-v1.json'")
    freeze(PREFIX+'publication-engineering/test_engineering_v2.py',test.encode())
    print(json.dumps(dict(status='PASS-ENGINEERING-ONLY',sources=len(sources),numeric_campaign_sites=len(numeric),manifest=ref,adapter=loader_ref,test_predecessor=pin(test_old),publication_run=False,ledger_mutations=0,automatic_promotions=0)))

if __name__=='__main__':main()

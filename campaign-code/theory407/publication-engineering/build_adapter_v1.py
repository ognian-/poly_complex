"""Flatten digest-pinned406 publication implementations into407 support.

Engineering outputs only. This builder never opens a campaign or invokes
publication, activation, root adoption, ledger writes, corpus reads or Git.
"""
from pathlib import Path
from hashlib import sha256
import ast, importlib.util, io, json, tokenize

ROOT = Path(__file__).resolve().parents[3]
PREFIX = 'campaign-code/theory407/'
OLD = 'campaign-code/theory406/publication-engineering/inherited_logic_v1.py'
OLD_SHA = '9585bdd171b55aed48370fc8e50e826d8db45e8a97e111dc206074fecc69282e'
ERRATA = 'campaign-code/theory406/publication-engineering/assemble_authorized_inputs_v2.py'
ERRATA_SHA = '4a8e71c37f527d0b11a2dff03cc18dc653c06bec3bc724290201112188eeef14'


def pin(path):
    raw = (ROOT/path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(path, raw):
    if not path.startswith((PREFIX+'publication-engineering/', PREFIX+'publication-prep/')):
        raise ValueError('Engineering output boundary: '+path)
    target = ROOT/path
    if target.resolve() != target or target.is_symlink():
        raise ValueError('Nonliteral output: '+path)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and target.read_bytes() != raw:
        raise ValueError('Immutable engineering output differs: '+path)
    if not target.exists():
        target.write_bytes(raw)
    return pin(path)


def encode(value):
    return (json.dumps(value, indent=2, sort_keys=True)+'\n').encode()


LOADER = '''"""Pinned effective406 code; one reviewed namespace transposition.

Historical evidence and source pins are immutable. Only Python engineering
tokens405/406/407 advance, including Python3.14 FSTRING_MIDDLE tokens.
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
 mapping={'405':'406','406':'407','407':'408'}
 value=re.sub(r'(?i)(theory|(?<![A-Za-z0-9])t)(405|406|407)(?![0-9])',lambda m:m[1]+mapping[m[2]],value)
 return re.sub(r'(?<![A-Za-z0-9_])(405|406|407)(?![A-Za-z0-9_])',lambda m:mapping[m[1]],value)
def advance(text):
 kinds={tokenize.STRING,tokenize.NAME,tokenize.COMMENT}
 if hasattr(tokenize,'FSTRING_MIDDLE'):kinds.add(tokenize.FSTRING_MIDDLE)
 tokens=[]
 for token in tokenize.generate_tokens(io.StringIO(text).readline):
  value=token.string
  if token.type==tokenize.NUMBER and value in ('405','406','407'):value=str(int(value)+1)
  elif token.type in kinds:value=advance_token(value)
  tokens.append(token._replace(string=value))
 return tokenize.untokenize(tokens)
def source_for(role):
 need(role in SOURCES,'Unknown implementation role')
 text=advance(raw(SOURCES[role]).decode())
 compile(text,str(ROOT/'campaign-code/theory407'/role),'exec')
 return text
def execute(role,namespace):
 path=ROOT/'campaign-code/theory407'/role
 need(Path(namespace['__file__']).resolve()==path,'Wrapper role/path mismatch')
 exec(compile(source_for(role),str(path),'exec'),namespace)
def dependencies():return [MANIFEST,*SOURCES.values(),*_spec['original_dependencies']]
'''


def main():
    if pin(OLD)['sha256'] != OLD_SHA or pin(ERRATA)['sha256'] != ERRATA_SHA:
        raise ValueError('Predecessor implementation digest differs')
    spec = importlib.util.spec_from_file_location('verified_theory406_logic', ROOT/OLD)
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    sources = {}
    provenance = []
    numeric = []
    effective = {}
    for role in old.SOURCES:
        wrapper = 'campaign-code/theory406/'+role
        tree = ast.parse((ROOT/wrapper).read_text())
        if len(tree.body) != 11 or ast.unparse(tree.body[-1]) != f"_module.execute({role!r}, globals())":
            raise ValueError('Predecessor role has a nontrivial override: '+role)
        effective[role] = old.source_for(role)
        provenance.append(dict(role=role, actual_wrapper=pin(wrapper),
                               source_adapter=pin(OLD), predecessor_source=old.SOURCES[role]))
    # Reconstruct the actual406 v2 override from its pinned literal patch.
    # No execution of its CLI, or guessing of current erratum admissions.
    constants = {n.targets[0].id: ast.literal_eval(n.value)
                 for n in ast.parse((ROOT/ERRATA).read_text()).body
                 if isinstance(n, ast.Assign) and len(n.targets) == 1
                 and isinstance(n.targets[0], ast.Name) and n.targets[0].id in ('old', 'new')}
    before = effective['publication-engineering/assemble_authorized_inputs_v1.py']
    if before.count(constants['old']) != 1:
        raise ValueError('Erratum override anchor differs')
    role = 'publication-engineering/assemble_authorized_inputs_v2.py'
    effective[role] = before.replace(constants['old'], constants['new'])
    provenance.append(dict(role=role, actual_wrapper=pin(ERRATA), source_adapter=pin(OLD),
                           reconstruction='Exact literal old/new patch from pinned406 v2 wrapper.'))
    for role, text in effective.items():
        if '_module.execute' in text:
            raise ValueError('Recursive wrapper remained: '+role)
        compile(text, role, 'exec')
        for token in tokenize.generate_tokens(io.StringIO(text).readline):
            if token.type == tokenize.NUMBER and token.string in ('405', '406', '407'):
                numeric.append(dict(role=role, line=token.start[0], column=token.start[1],
                                    old=token.string, new=str(int(token.string)+1), code=token.line.strip()))
        sources[role] = freeze(PREFIX+'publication-engineering/effective-theory406/'+role+'.txt', text.encode())
    manifest = dict(schema='Theory407EffectivePredecessorImplementation-v1',
                    automatic_promotions=0, root_adjudicated=False, sources=sources,
                    provenance=provenance, original_dependencies=old.dependencies()+[pin(ERRATA)],
                    numeric_campaign_sites=numeric,
                    scope='Exact effective406 engineering logic, including explicit v2 erratum assembler. Historical evidence and mathematics are not transposed.')
    manifest_ref = freeze(PREFIX+'publication-engineering/effective-predecessor-manifest-v1.json', encode(manifest))
    loader = LOADER.replace('__MANIFEST__', repr(manifest_ref)).encode()
    loader_ref = freeze(PREFIX+'publication-engineering/inherited_logic_v1.py', loader)
    for role in sources:
        wrapper = f'''"""Theory407 adapter of exact flattened predecessor logic."""
from pathlib import Path as _Path
from hashlib import sha256 as _sha256
import importlib.util as _util
_loader=_Path(__file__).resolve().parents[3]/'campaign-code/theory407/publication-engineering/inherited_logic_v1.py'
_raw=_loader.read_bytes()
if _sha256(_raw).hexdigest()!={loader_ref['sha256']!r}:raise ValueError('Theory407 implementation adapter changed')
_spec=_util.spec_from_file_location('_theory407_inherited_logic',_loader)
_module=_util.module_from_spec(_spec)
exec(compile(_raw,str(_loader),'exec'),_module.__dict__)
_module.execute({role!r},globals())
'''
        freeze(PREFIX+role, wrapper.encode())
    helper = 'publication-engineering/json_command_output_v1.py'
    freeze(PREFIX+helper, (ROOT/'campaign-code/theory406'/helper).read_bytes())
    print(json.dumps(dict(status='PASS-ENGINEERING-ONLY', sources=len(sources),
                          numeric_campaign_sites=len(numeric), manifest=manifest_ref,
                          adapter=loader_ref, publication_run=False, ledger_mutations=0,
                          automatic_promotions=0)))


if __name__ == '__main__':
    main()

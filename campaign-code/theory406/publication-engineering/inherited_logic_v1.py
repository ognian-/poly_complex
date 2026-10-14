"""Digest-pinned effective Theory405 logic in the Theory406 namespace.

Only reviewed campaign tokens change. Frozen predecessor snapshots, mathematical
artifacts and source hashes do not. There is no recursive wrapper execution or
authority inference. Python 3.14 FSTRING_MIDDLE tokens are explicitly included.
"""
from pathlib import Path
from hashlib import sha256
import io,json,re,tokenize
ROOT=Path(__file__).resolve().parents[3]
MANIFEST={'path': 'campaign-code/theory406/publication-engineering/effective-predecessor-manifest-v1.json', 'bytes': 52363, 'sha256': '25220418bea828e1caf99a4a1f13345313fc4a7183a2848566795a85adef1b4d'}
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

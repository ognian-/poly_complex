"""Pinned effective406 code; one reviewed namespace transposition.

Historical evidence and source pins are immutable. Only Python engineering
tokens405/406/407 advance, including Python3.14 FSTRING_MIDDLE tokens.
"""
from pathlib import Path
from hashlib import sha256
import io,json,re,tokenize
ROOT=Path(__file__).resolve().parents[3]
MANIFEST={'path': 'campaign-code/theory407/publication-engineering/effective-predecessor-manifest-v1.json', 'bytes': 53913, 'sha256': '0c5bff663b0bd81856b8e27a6bd659f0a751a126d1b8fc58c55702a7fe06a652'}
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

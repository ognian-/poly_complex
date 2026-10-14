"""Pinned effective407 implementations; explicit408 namespace and closure migration.

Historical evidence is never transposed. Runtime loads only these local source
snapshots, with exact hashes; no ancestor wrapper execution occurs.
"""
from pathlib import Path
from hashlib import sha256
import io,json,re,tokenize
ROOT=Path(__file__).resolve().parents[3]
MANIFEST={'path': 'campaign-code/theory408/publication-engineering/effective-predecessor-manifest-v1.json', 'bytes': 54902, 'sha256': 'c305a4ecee9b75a758e07b35891b83aef4b6ac10607af801882e96b14524f4df'}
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

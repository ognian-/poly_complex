"""Digest-pinned, flattened Theory404 logic in the Theory405 namespace.

Snapshots include actual predecessor wrapper overrides. Only campaign tokens,
three explicitly qualified display bugs, and the declared current opening path
change. Frozen old evidence is never rewritten. There is no authority inference.
"""
from pathlib import Path
from hashlib import sha256
import io,json,re,tokenize
ROOT=Path(__file__).resolve().parents[3]
MANIFEST={'path':'campaign-code/theory405/publication-engineering/effective-predecessor-manifest-v1.json','bytes':36192,'sha256':'c3f9871724cda884c4276e511b0fa50e57612322c5100af98f5423253e85e1cb'}
def need(ok,message):
 if not ok:raise ValueError(message)
def raw(ref):
 path=ROOT/ref['path'];need(path.resolve()==path and not path.is_symlink(),'Pinned source is not a literal nonsymlink path')
 b=path.read_bytes();need(len(b)==ref['bytes'] and sha256(b).hexdigest()==ref['sha256'],'Changed exact implementation: '+ref['path']);return b
_spec=json.loads(raw(MANIFEST));SOURCES=_spec['sources']
def advance_token(value):
 mapping={'403':'404','404':'405','405':'406'}
 value=re.sub(r'(?i)(theory|(?<![A-Za-z0-9])t)(403|404|405)(?![0-9])',lambda m:m[1]+mapping[m[2]],value)
 return re.sub(r'(?<![A-Za-z0-9_])(403|404|405)(?![A-Za-z0-9_])',lambda m:mapping[m[1]],value)
def advance(text):
 kinds={tokenize.STRING,tokenize.NAME,tokenize.COMMENT}
 if hasattr(tokenize,'FSTRING_MIDDLE'):kinds.add(tokenize.FSTRING_MIDDLE)
 tokens=[]
 for token in tokenize.generate_tokens(io.StringIO(text).readline):
  value=token.string
  if token.type==tokenize.NUMBER and value in ('403','404','405'):value=str(int(value)+1)
  elif token.type in kinds:value=advance_token(value)
  tokens.append(token._replace(string=value))
 return tokenize.untokenize(tokens)
def replace_once(text,old,new,label):
 need(text.count(old)==1,'Changed reviewed patch site: '+label)
 return text.replace(old,new)
def source_for(role):
 need(role in SOURCES,'Unknown implementation role')
 text=raw(SOURCES[role]).decode()
 # Three exact sites from root's frozen404 qualification; fixing the old label
 # before transposition is essential, otherwise403 would become404 again.
 if role=='publication-prep/publish_scoped_math_v1.py':
  text=replace_once(text,'f"Theory403 publishes ','f"Theory404 publishes ','configuration display')
 if role=='publication-prep/assemble_records_v1.py':
  text=replace_once(text,"f'evidence/Theory403-work-","f'evidence/Theory404-work-",'evidence namespace')
  text=replace_once(text,'\\n\\nTheory403 root-adjudicated mathematical phase.\\n\\n','\\n\\nTheory404 root-adjudicated mathematical phase.\\n\\n','work header')
 text=advance(text)
 if role=='publication-prep/compact_questions_v1.py':
  text=replace_once(text,"io.require(len(current)==1,'Exactly one adopted Theory405 discussion context addendum required')","io.require(len(current)<=1,'At most one adopted Theory405 discussion context addendum permitted')",'zero-or-one actual discussion addendum')
  text=replace_once(text,'discussion_context_addendum=current[0],','discussion_context_addendum=(current[0] if current else None),','no invented current context')
 if role=='publication-engineering/prepare_support_advisory_v1.py':
  text=replace_once(text,'from compact_questions_v1 import resolve_questions,current_contexts','from compact_questions_v1 import resolve_questions,current_contexts,context_inventory','exact current discussion capture')
  text=replace_once(text,"discussion_contexts=scope['question_addenda'][-1]","discussion_contexts=context_inventory(scope)['discussion_context_addendum']",'current discussion capture permits null')
  text=replace_once(text,"source_obligations=pin(D+'opening-continuity/source-obligations-v1.json')","source_obligations=prior['source_followups']",'exact inherited source-followup role; no duplicate source file')
 if role in ('publication-prep/preflight_v1.py','publication-engineering/prepare_support_advisory_v1.py'):
  text=replace_once(text,"D+'execution-scope-v1.json'","D+'root/execution-scope-v1.json'",'exact current opening path')
 compile(text,str(ROOT/'campaign-code/theory405'/role),'exec')
 return text
def execute(role,namespace):
 path=ROOT/'campaign-code/theory405'/role
 need(Path(namespace['__file__']).resolve()==path,'Wrapper role/path mismatch')
 exec(compile(source_for(role),str(path),'exec'),namespace)
def dependencies():return [MANIFEST,*SOURCES.values(),*_spec['original_dependencies']]

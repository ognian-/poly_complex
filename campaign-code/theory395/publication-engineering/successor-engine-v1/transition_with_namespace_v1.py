"""Narrow future engine overlay; actual clean predecessor gates stay unchanged.

Default plan is read-only. Root may later call capture/preview, which use the
existing reviewed staging workflow and never install an opening or publication.
A future blind namespace declaration remains separately required after its blind
packet exists; this adapter never carries Theory395's declaration forward.
"""
from pathlib import Path
from hashlib import sha256
import argparse,ast,importlib.util,io,json,re,tokenize
ROOT=Path(__file__).resolve().parents[4];HERE=Path(__file__).resolve().parent
ORIGINAL='campaign-code/theory395-398/engineering/transition_v1.py'
def need(ok,msg):
 if not ok:raise ValueError(msg)
def pin(path):
 b=(ROOT/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):return json.loads((ROOT/path).read_bytes())
def check(ref):need(pin(ref['path'])==ref,'Changed reviewed engine dependency: '+ref['path'])
manifest=read(str((HERE/'engine-overlay-sources-v1.json').relative_to(ROOT)));check(manifest['original_transition'])
spec=importlib.util.spec_from_file_location('original_four_campaign_transition',ROOT/ORIGINAL);original=importlib.util.module_from_spec(spec);spec.loader.exec_module(original)
def campaign(n):need(type(n)is int and n in (396,397,398),'Only unopened396–398 successors are supported')
def translate_395(source,n):
 campaign(n);mapping={394:n-1,395:n,396:n+1};tokens=[]
 for token in tokenize.generate_tokens(io.StringIO(source).readline):
  text=token.string
  if token.type==tokenize.NUMBER and text in map(str,mapping):text=str(mapping[int(text)])
  elif token.type in(tokenize.STRING,tokenize.COMMENT,tokenize.NAME,getattr(tokenize,'FSTRING_MIDDLE',-1)):
   historical={f'__UNCHANGED_RUNTIME_{i}__':name for i,name in enumerate(dict.fromkeys(re.findall(r'apoly/[A-Za-z0-9_]+\.py',text)))}
   for tag,name in historical.items():text=text.replace(name,tag)
   text=re.sub(r'(?i)(theory)(394|395|396)(?![0-9])',lambda m:m[1]+str(mapping[int(m[2])]),text)
   text=re.sub(r'\bt395(?=[-_])','t'+str(n),text)
   for tag,name in historical.items():text=text.replace(tag,name)
  tokens.append(token._replace(string=text))
 result=tokenize.untokenize(tokens);ast.parse(result)
 for runtime in re.findall(r'apoly/[A-Za-z0-9_]+\.py',source):need(result.count(runtime)==source.count(runtime),'Historical runtime changed')
 return result

def engine(n):
 campaign(n);outputs=original.engine(n);need(len(outputs)==12,'Inherited engine inventory differs')
 for row in manifest['overlays']:
  check(row['source']);old=f'campaign-code/theory{n}/publication-prep/'+row['replaces'];new=f'campaign-code/theory{n}/publication-prep/'+row['new_name']
  need(old in outputs and new not in outputs,'Unexpected inherited engine role')
  outputs.pop(old);outputs[new]=translate_395((ROOT/row['source']['path']).read_text(),n).encode()
 need(len(outputs)==12,'Overlay changed engine role count')
 need(not any(p.endswith('blind-reference-namespace-v1.json')for p in outputs),'Cannot reuse a predecessor blind declaration')
 return outputs

def configured_base():
 # Only the engine callback differs. Baseline cleanliness, actual predecessor
 # verification, goal identity, scope conservation and preview methods are the
 # exact functions already loaded by the reviewed four-campaign transition.
 original.base.engine=engine
 return original.base

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('stage',choices=['plan','capture','preview'],nargs='?',default='plan');ap.add_argument('--campaign',type=int,required=True);ap.add_argument('--request');a=ap.parse_args();campaign(a.campaign)
 if a.stage=='plan':
  outputs=engine(a.campaign);out=dict(schema='NamespaceAwareSuccessorEnginePlan-v1',status='ENGINE-PLAN-ONLY',campaign=a.campaign,generated_files=[dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())for p,b in outputs.items()],namespace_declaration_required_after_blind_freeze=f'campaign-code/theory{a.campaign}/publication-prep/blind-reference-namespace-v1.json',actual_campaign_opened=False,repository_writes=0,automatic_promotions=0)
 elif a.stage=='capture':out=configured_base().capture(a.campaign)
 else:need(a.request,'Root opening request required');out=configured_base().preview(a.campaign,a.request)
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

"""Versioned renderer audit, including Python's split f-string token stream."""
from pathlib import Path
from hashlib import sha256
import ast,importlib.util,io,json,re,sys,tokenize
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
checks=[]
def need(ok,why):
 if not ok:raise ValueError(why)
def check(name,ok,detail=None):need(ok,name);checks.append(dict(name=name,status='PASS',**({}if detail is None else dict(detail=detail))))
def pin(path):
 p=Path(path);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def load(name,path):
 spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
p3=OUT/'proposed-transition-v3/transition_v3.py';t3=load('proposal_transition_v3',p3);t3.ROOT=ROOT;t3.OUT=OUT/'proposed-transition-v3'
t2=load('original_transition_v2',ROOT/'campaign-code/theory390-394/engineering/transition_v2.py')
inventory=json.loads((t3.OUT/'engine-sources-v4.json').read_bytes());rendered=[];used_proposal_paths=[]
check('exact inventory has nine retained publication helpers and three Theory391 bases',len(inventory['sources'])==12 and sum(r['source_campaign']==390 for r in inventory['sources'])==9 and sum(r['source_campaign']==391 for r in inventory['sources'])==3)
check('versioned staging and capture paths leave v2 evidence untouched',"staging-v3/"in p3.read_text() and 'captures-v3/'in p3.read_text() and 'staging-v2/'not in p3.read_text() and 'captures-v2/'not in p3.read_text())
for row in inventory['sources']:
 path=ROOT/row['source']['path']
 if not path.exists():
  need(path.name in('assemble_records_v5.py','run_publication_v5.py'),'Unreviewed unavailable engine source')
  path=OUT/'proposed-publication-v5'/path.name;used_proposal_paths.append(str(path.relative_to(ROOT)))
 ref=pin(path);need({k:ref[k]for k in('bytes','sha256')}=={k:row['source'][k]for k in('bytes','sha256')},'Source pin differs')
for campaign in (392,393,394):
 outputs={};changes=[]
 for row in inventory['sources']:
  p=ROOT/row['source']['path'];p=p if p.exists()else OUT/'proposed-publication-v5'/p.name
  source=p.read_text();base=row['source_campaign'];old=t2.translate(source,campaign,base);new=t3.translate(source,campaign,base);ast.parse(new)
  ot=list(tokenize.generate_tokens(io.StringIO(old).readline));nt=list(tokenize.generate_tokens(io.StringIO(new).readline))
  need(len(ot)==len(nt),'Renderer changed token cardinality')
  changed=[]
  mapping={base-1:campaign-1,base:campaign,base+1:campaign+1};pattern='|'.join(map(str,sorted(mapping)))
  for a,b in zip(ot,nt):
   need(a.type==b.type,'Renderer changed executable token kind')
   if a.string!=b.string:
    need(a.type==getattr(tokenize,'FSTRING_MIDDLE',-1),'Unexpected non-fstring change')
    expected=re.sub(r'(?i)(theory)('+pattern+r')(?![0-9])',lambda m:m[1]+str(mapping[int(m[2])]),a.string)
    expected=re.sub(r'\bt'+str(base)+r'(?=[-_])','t'+str(campaign),expected)
    need(b.string==expected,'Unrelated f-string text changed');changed.append(dict(before=a.string,after=b.string))
  for historical in re.findall(r'apoly/[A-Za-z0-9_]+\.py',source):need(new.count(historical)==source.count(historical),'Historical runtime changed')
  destination=f'campaign-code/theory{campaign}/'+row['destination_role'];outputs[destination]=new.encode();changes.append(dict(role=row['destination_role'],fstring_campaign_fixes=changed))
 check(f'{campaign} all12 engine roles parse and retain executable tokens',len(outputs)==12)
 assembler=outputs[f'campaign-code/theory{campaign}/publication-prep/assemble_records_v5.py'].decode()
 check(f'{campaign} actual generated work path and prose are current',f"f'evidence/Theory{campaign}-work-{{n}}-v1.json'"in assembler and f'Theory{campaign} root-adjudicated mathematical phase.'in assembler and 'Theory391-work-'not in assembler)
 test=f"n=123;title='title'\npath=f'evidence/Theory391-work-{{n}}-v1.json'\ntext=f'# Work {{n}}: {{title}}\\n\\nTheory391 root-adjudicated mathematical phase.'\n"
 env={};exec(t3.translate(test,campaign,391),env)
 check(f'{campaign} rendered work f-strings evaluate correctly',env['path']==f'evidence/Theory{campaign}-work-123-v1.json' and env['text']==f'# Work 123: title\n\nTheory{campaign} root-adjudicated mathematical phase.')
 check(f'{campaign} v5 runner selects v5 assembler',"'assemble':'assemble_records_v5.py'"in outputs[f'campaign-code/theory{campaign}/publication-prep/run_publication_v5.py'].decode())
 check(f'{campaign} closure source growth and clean inventory preserved',"def source_growth_contract("in outputs[f'campaign-code/theory{campaign}/closure-prep/finish_campaign_v4.py'].decode() and "clean=True"in outputs[f'campaign-code/theory{campaign}/closure-prep/finish_campaign_v4.py'].decode())
 if not used_proposal_paths:check(f'{campaign} actual engine inventory path renders same bytes',t3.engine(campaign)==outputs)
 rendered.append(dict(campaign=campaign,files=[dict(path=k,bytes=len(v),sha256=sha256(v).hexdigest())for k,v in sorted(outputs.items())],literal_fstring_repairs=changes))
# The old version demonstrably leaves the documentary f-string stale; no old file is rewritten.
fixture="path=f'evidence/Theory391-work-{n}-v1.json'\n"
old=t2.translate(fixture,392,391);new=t3.translate(fixture,392,391)
check('regression demonstrates and repairs stale documentary f-string',('Theory391' in old and 'Theory392' in new) if hasattr(tokenize,'FSTRING_MIDDLE') else 'Theory392' in new)
fixture="s=f'theory390 theory391 theory392 theory3910 t391-example {391} apoly/current_atlas_search_389.py'\n"
out=t3.translate(fixture,394,391)
check('f-string literal and expression mappings are simultaneous and bounded',"theory393 theory394 theory395 theory3910 t394-example {394} apoly/current_atlas_search_389.py"in out)
# Non-renderer transition guards must be byte-identical ASTs to v2.
a=ast.parse((ROOT/'campaign-code/theory390-394/engineering/transition_v2.py').read_text());b=ast.parse(p3.read_text())
fa={x.name:x for x in a.body if isinstance(x,ast.FunctionDef)};fb={x.name:x for x in b.body if isinstance(x,ast.FunctionDef)}
for name in ('pin','read','campaign','predecessor_verifier','state_gate','compact_successor','dynamic_counts'):
 check('unchanged predecessor/history safety predicate '+name,ast.dump(fa[name],include_attributes=False)==ast.dump(fb[name],include_attributes=False))
report=dict(schema='Theory391TransitionV3ProposalReview-v1',status='PASS',automatic_promotions=0,root_adoption_required=True,checks=checks,count=len(checks),implementation=pin(__file__),proposed_transition=pin(p3),proposed_engine_manifest=pin(t3.OUT/'engine-sources-v4.json'),previous_transition=pin('campaign-code/theory390-394/engineering/transition_v2.py'),source_proposal_fallback_paths=sorted(set(used_proposal_paths)),rendered_engine_digests=rendered,real_successor_opened=False,authority_writes=0,limitations=['The only renderer delta changes campaign names inside split f-string literal tokens; all other token strings remain identical on the same reviewed source.','The new source inventory adopts separately reviewed assembler/runner v5 plus existing closure v4; historical v4 publications and v2 engineering artifacts are unchanged.','If source_proposal_fallback_paths is nonempty, the future installed source was tested from its exact-byte proposal rather than an installed authority path.'])
raw=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode();path=OUT/'transition-v3-proposal-review-v1.json';need(not path.exists()or path.read_bytes()==raw,'Immutable review differs');path.write_bytes(raw)
print(json.dumps(dict(status='PASS',checks=len(checks),receipt=pin(path),source_proposal_fallback_paths=report['source_proposal_fallback_paths']),indent=2))

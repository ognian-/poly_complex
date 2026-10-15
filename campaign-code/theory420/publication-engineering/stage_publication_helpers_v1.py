"""Stage exact final419 publisher at420; root alone may install or apply."""
from pathlib import Path
from hashlib import sha256
import ast,re,json,difflib
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent;OLD=R/'campaign-code/theory419';STAGE=E/'proposed-helpers-v1'
old=ast.parse((OLD/'publication-engineering/prepare_publication_helpers_v1.py').read_text())
FILES=next(ast.literal_eval(n.value)for n in old.body if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='FILES'for t in n.targets))
FILES['publication-engineering']=[{'prepare_support_advisory_v1.py':'prepare_support_advisory_v2.py','prepare_closure_inputs_v1.py':'prepare_closure_inputs_v3.py'}.get(n,n)for n in FILES['publication-engineering']]
IDENTICAL={'compact_ledger_events_v1.py','native_admission_history_415_v1.py','native_admission_history_416_v1.py','native_admission_history_417_v1.py'}
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def transform(s,name):
 if name in IDENTICAL:return s
 # Only current, predecessor and successor identities move. Historical native417 remains.
 s=re.sub(r'(Theory|theory|t)(418|419|420)(?![0-9])',lambda m:m[1]+str(int(m[2])+1),s)
 replacements={'CAMPAIGN=419':'CAMPAIGN=420','PREVIOUS=418':'PREVIOUS=419','CAMPAIGN = 419':'CAMPAIGN = 420','INDEX = 2':'INDEX = 3','C=419;NEXT=420':'C=420;NEXT=421','==(419,418,420)':'==(420,419,421)','campaign=419,previous_campaign=418,successor_campaign=420':'campaign=420,previous_campaign=419,successor_campaign=421','campaign=419,':'campaign=420,',"['successor_campaign'] = 420":"['successor_campaign'] = 421",' + [419]':' + [420]',"<=419,'Future discussion":"<=420,'Future discussion","addon['campaign']==419":"addon['campaign']==420","successor['successor_campaign']==420":"successor['successor_campaign']==421"}
 for a,b in replacements.items():s=s.replace(a,b)
 # Prior qualification paths must match the actual420 opening receipts.
 s=s.replace('opening-guard-validation-v2.json','opening-stage-tests-v1.json').replace('opening-continuity/operational-routing-comparison-v1.json','opening-continuity/advisory-v1.json')
 if name=='prepare_closure_inputs_v3.py':
  for a,b in [('all six new separately callable services','all four new separately callable services'),('reviewable419','reviewable420'),('Actual419','Actual420'),('activated419','activated420'),('postactivation419','postactivation420'),('unopened420','unopened421')]:s=s.replace(a,b)
 return s
rows=[];patch=[]
for directory,names in FILES.items():
 (STAGE/directory).mkdir(parents=True,exist_ok=True)
 for name in names:
  src=OLD/directory/name;dst=STAGE/directory/name;a=src.read_text();b=transform(a,name);ast.parse(b);dst.write_text(b)
  rows.append(dict(source=pin(src),staged=pin(dst),destination='campaign-code/theory420/'+directory+'/'+name,byte_identical=a==b))
  patch.extend(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=str(src.relative_to(R)),tofile=rows[-1]['destination']))
(E/'publication-helper-stage-map-v1.json').write_text(json.dumps(dict(schema='Theory420ProposedPublicationHelpers-v1',status='STAGED-PENDING-CURRENT-TRAJECTORY-SCHEMA-REVIEW',files=rows,automatic_promotions=0,root_adjudicated=False,mathematical_credit=0),indent=2)+'\n')
(E/'publication-helper-stage-diff-v1.patch').write_text(''.join(patch))
print(json.dumps(dict(staged=len(rows),root_adjudicated=False,automatic_promotions=0)))

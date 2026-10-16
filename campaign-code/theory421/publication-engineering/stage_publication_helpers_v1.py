"""Stage final operative420 helpers for421; root alone may install/apply."""
from pathlib import Path
from hashlib import sha256
import ast,re,json,difflib
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent;OLD=R/'campaign-code/theory420';STAGE=E/'proposed-helpers-v1'
old=json.loads((OLD/'publication-engineering/publication-helper-stage-map-v3.json').read_bytes())
FILES=[Path(r['destination']).relative_to('campaign-code/theory420') for r in old['files']]
FILES=[p.with_name({'prepare_support_advisory_v2.py':'prepare_support_advisory_v3.py','prepare_closure_inputs_v3.py':'prepare_closure_inputs_v4.py'}.get(p.name,p.name)) for p in FILES]
IDENTICAL={'compact_ledger_events_v1.py','native_admission_history_415_v1.py','native_admission_history_416_v1.py','native_admission_history_417_v1.py'}
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def transform(s,name):
 if name in IDENTICAL:return s
 s=re.sub(r'(Theory|theory|t)(419|420|421)(?![0-9])',lambda m:m[1]+str(int(m[2])+1),s)
 replacements={'CAMPAIGN=420':'CAMPAIGN=421','PREVIOUS=419':'PREVIOUS=420','CAMPAIGN = 420':'CAMPAIGN = 421','INDEX = 3':'INDEX = 4','C=420;NEXT=421':'C=421;NEXT=422','==(420,419,421)':'==(421,420,422)','==(419,420,421)':'==(420,421,422)','campaign=420,previous_campaign=419,successor_campaign=421':'campaign=421,previous_campaign=420,successor_campaign=422',"['successor_campaign'] = 421":"['successor_campaign'] = 422",' + [420]':' + [421]',"<=420,'Future discussion":"<=421,'Future discussion","addon['campaign']==420":"addon['campaign']==421","successor['successor_campaign']==421":"successor['successor_campaign']==422","idx['campaign']==420":"idx['campaign']==421","development<=419; evaluation420":"development<=420; evaluation421"}
 for a,b in replacements.items():s=s.replace(a,b)
 s=re.sub(r'(?<![A-Za-z_])campaign=420,','campaign=421,',s)
 if name=='prepare_support_advisory_v3.py':
  s=s.replace("pin(D+'publication-engineering/opening-stage-tests-v1.json')","pin(D+'root/opening-helper-adoption-v1.json')").replace("pin(D+'opening-continuity/advisory-v1.json')","pin(D+'review-opening/advisory-v1.json')")
 if name=='prepare_closure_inputs_v4.py':
  s=s.replace('all four new separately callable services','all current newly admitted separately callable services').replace('reviewable420','reviewable421').replace('Actual420','Actual421').replace('activated420','activated421').replace('postactivation420','postactivation421').replace('unopened421','unopened422')
 return s
assert not (E/'publication-helper-stage-map-v2.json').exists(),'Final reviewed stage exists: never rerun bootstrap over adapted helpers; create a new versioned stage.'
rows=[];patch=[]
for rel in FILES:
 src=OLD/rel;dst=STAGE/rel;dst.parent.mkdir(parents=True,exist_ok=True);a=src.read_text();b=transform(a,rel.name);ast.parse(b);dst.write_text(b)
 rows.append(dict(source=pin(src),staged=pin(dst),destination='campaign-code/theory421/'+str(rel),byte_identical=a==b))
 patch.extend(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=str(src.relative_to(R)),tofile=rows[-1]['destination']))
(E/'publication-helper-stage-map-v1.json').write_text(json.dumps(dict(schema='Theory421ProposedPublicationHelpers-v1',status='STAGED-PENDING-CURRENT-RUNTIME-TRAJECTORY-ADAPTATION',files=rows,automatic_promotions=0,root_adjudicated=False,mathematical_credit=0,actual_final420_overrides=['prepare_support_advisory_v3.py','prepare_closure_inputs_v4.py']),indent=2)+'\n')
(E/'publication-helper-stage-diff-v1.patch').write_text(''.join(patch))
print(json.dumps(dict(staged=len(rows),root_adjudicated=False,automatic_promotions=0)))

"""Add exact actual blind packet routing; never rewrite prior sealed candidates."""
from pathlib import Path
from hashlib import sha256
import ast,json
R=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent

def pin(path):
 raw=path.read_bytes();return dict(path=str(path.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest())

def freeze(path,data):
 raw=data.encode()if isinstance(data,str)else(json.dumps(data,indent=2)+'\n').encode()
 if path.exists():assert path.read_bytes()==raw,'Immutable candidate differs: '+str(path)
 else:path.write_bytes(raw)
 return pin(path)

old=json.loads((HERE/'candidate-plan-v1.json').read_bytes())
changes={'preflight_v5.py':'preflight_v6.py','publish_scoped_math_v10.py':'publish_scoped_math_v11.py','assemble_records_v12.py':'assemble_records_v13.py','finalize_continuity_v7.py':'finalize_continuity_v8.py','run_publication_v15.py':'run_publication_v16.py'}
outputs=[]
for row in old['outputs']:
 name=Path(row['candidate']['path']).name
 if name not in changes:
  assert pin(R/row['candidate']['path'])==row['candidate'];outputs.append(row);continue
 source=R/row['candidate']['path'];text=source.read_text()
 if name=='preflight_v5.py':
  assert text.count("D+'blind/advisory-v1.json'")==3
  text=text.replace("D+'blind/advisory-v1.json'","D+'blind/advisory-packet-v1.json'")
 else:
  assert 'from preflight_v5 import'in text
  text=text.replace('from preflight_v5 import','from preflight_v6 import')
  if name=='run_publication_v15.py':
   for before,after in changes.items():text=text.replace(before,after)
 ast.parse(text);candidate=freeze(HERE/changes[name],text)
 outputs.append(dict(source=pin(source),candidate=candidate,destination=str(Path(row['destination']).with_name(changes[name]))))
manifest=dict(old,schema='Theory397ExactClosureEngineeringCandidate-v2',previous_revision=pin(HERE/'candidate-plan-v1.json'),outputs=outputs,preserved_originals=[r['source']for r in outputs],change='Route the three preflight blind packet paths to the actual frozen advisory-packet-v1.json. Dependent code only updates module/script versions. No blind evidence or namespace is rewritten.',blind_packet=pin(R/'campaign-code/theory397/blind/advisory-packet-v1.json'),blind_namespace=pin(R/'campaign-code/theory397/publication-prep/blind-reference-namespace-v1.json'))
freeze(HERE/'candidate-plan-v2.json',manifest)
text=(HERE/'install_candidates_v1.py').read_text().replace("'candidate-plan-v1.json'","'candidate-plan-v2.json'")
text=text.replace(" assert json.loads((HERE/'controls-v1.json').read_bytes())['status']=='PASS'", " assert json.loads((HERE/'controls-v1.json').read_bytes())['status']=='PASS'\n assert json.loads((HERE/'blind-routing-controls-v2.json').read_bytes())['status']=='PASS'")
freeze(HERE/'install_candidates_v2.py',text)
text=(HERE/'transition_exact_closure_v1.py').read_text().replace("'successor-sources-v1.json'","'successor-sources-v2.json'")
freeze(HERE/'transition_exact_closure_v2.py',text)
previous=json.loads((HERE/'successor-sources-v1.json').read_bytes())
byold={Path(r['candidate']['path']).name:r for r in previous['code_roles']};rows=[]
for row in outputs:
 name=Path(row['candidate']['path']).name;oldname=next((k for k,v in changes.items()if v==name),name)
 original=byold[oldname]
 item=dict(original,**row)
 if oldname in changes:item['successor_destination_relative']=str(Path(item['successor_destination_relative']).with_name(name))
 rows.append(item)
successor=dict(previous,schema='Theory398ExactClosureSuccessorSources-v2',previous_revision=pin(HERE/'successor-sources-v1.json'),candidate_plan=pin(HERE/'candidate-plan-v2.json'),code_roles=rows)
freeze(HERE/'successor-sources-v2.json',successor)
print(json.dumps(dict(status='ADDITIVE-CANDIDATES-ONLY',changed_code_files=len(changes),outputs=len(outputs),automatic_promotions=0)))

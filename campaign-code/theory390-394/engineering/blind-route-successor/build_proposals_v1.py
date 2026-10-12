from pathlib import Path
from hashlib import sha256
import ast,json
OUT=Path(__file__).resolve().parent;ENG=OUT.parent;ROOT=OUT.parents[3]
s=(ENG/'transition_v6.py').read_text()
for old,new in [('run_publication_v8.py','run_publication_v9.py'),('publish_scoped_math_v6.py','publish_scoped_math_v7.py'),('assemble_records_v6.py','assemble_records_v7.py'),('source_campaign in(390,391)','source_campaign in(390,391,392)'),('engine-sources-v7.json','engine-sources-v8.json'),('staging-v6/','staging-v7/'),('captures-v6/','captures-v7/')]:
 if old not in s:raise ValueError('Expected amendment operand absent: '+old)
 s=s.replace(old,new)
ast.parse(s);path=OUT/'transition_v7.py'
if path.exists()and path.read_text()!=s:raise ValueError('Immutable transition proposal differs')
path.write_text(s)
def pin(path):
 b=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
m=json.loads((ENG/'engine-sources-v7.json').read_bytes());m['schema']='SequentialCampaignEngineSources-v8'
replacements={'run_publication_v8.py':'run_publication_v9.py','publish_scoped_math_v6.py':'publish_scoped_math_v7.py','assemble_records_v6.py':'assemble_records_v7.py'}
for row in m['sources']:
 old=row['destination_role'].rsplit('/',1)[1]
 if old in replacements:
  name=replacements[old];role='publication-prep/'+name
  row.update(destination_role=role,source_campaign=392,source=pin(ROOT/'campaign-code/theory392'/role))
b=(json.dumps(m,indent=2,sort_keys=True)+'\n').encode();path=OUT/'engine-sources-v8.json'
if path.exists()and path.read_bytes()!=b:raise ValueError('Immutable manifest proposal differs')
path.write_bytes(b)
print('Two future engine proposals prepared; captured Theory392 evidence untouched.')

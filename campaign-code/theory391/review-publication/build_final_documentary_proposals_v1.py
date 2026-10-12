from pathlib import Path
from hashlib import sha256
import ast,json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
p=(ROOT/'campaign-code/theory391/publication-prep/publish_scoped_math_v4.py').read_text()
if p.count('Theory390 publishes ')!=1:raise ValueError('Unexpected documentary label count')
p=p.replace('Theory390 publishes ','Theory391 publishes ')
r=(OUT/'proposed-publication-v5/run_publication_v5.py').read_text().replace("'publish':'publish_scoped_math_v4.py'","'publish':'publish_scoped_math_v5.py'")
t=(OUT/'proposed-transition-v3/transition_v3.py').read_text().replace("'run_publication_v5.py','publish_scoped_math_v4.py'","'run_publication_v6.py','publish_scoped_math_v5.py'").replace('engine-sources-v4.json','engine-sources-v5.json').replace('staging-v3/','staging-v4/').replace('captures-v3/','captures-v4/')
for path,raw in [(OUT/'proposed-publication-v6/publish_scoped_math_v5.py',p),(OUT/'proposed-publication-v6/run_publication_v6.py',r),(OUT/'proposed-transition-v4/transition_v4.py',t)]:
 ast.parse(raw)
 if path.exists()and path.read_text()!=raw:raise ValueError('Immutable proposal differs')
 path.write_text(raw)
def pin(path):
 b=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
m=json.loads((OUT/'proposed-transition-v3/engine-sources-v4.json').read_bytes());m['schema']='SequentialCampaignEngineSources-v5'
for row in m['sources']:
 if row['destination_role']in('publication-prep/run_publication_v5.py','publication-prep/publish_scoped_math_v4.py'):
  name='run_publication_v6.py'if'run_publication' in row['destination_role']else'publish_scoped_math_v5.py';role='publication-prep/'+name;ref=pin(OUT/'proposed-publication-v6'/name);ref['path']='campaign-code/theory391/'+role
  row.update(destination_role=role,source_campaign=391,source=ref)
b=(json.dumps(m,indent=2,sort_keys=True)+'\n').encode();path=OUT/'proposed-transition-v4/engine-sources-v5.json'
if path.exists()and path.read_bytes()!=b:raise ValueError('Immutable proposal differs')
path.write_bytes(b)
print('Four narrow final proposals written only in review-publication.')

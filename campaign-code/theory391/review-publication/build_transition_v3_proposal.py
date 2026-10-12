from pathlib import Path
from hashlib import sha256
import ast,json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
s=(ROOT/'campaign-code/theory390-394/engineering/transition_v2.py').read_text()
s=s.replace("'preflight_v1.py','run_publication_v4.py','publish_scoped_math_v4.py',","'preflight_v1.py','run_publication_v5.py','publish_scoped_math_v4.py',")
s=s.replace(" 'assemble_records_v4.py','finalize_continuity_v1.py')"," 'assemble_records_v5.py','finalize_continuity_v1.py')")
s=s.replace("elif token.type in(tokenize.STRING,tokenize.COMMENT):","elif token.type in(tokenize.STRING,tokenize.COMMENT,getattr(tokenize,'FSTRING_MIDDLE',-1)):")
s=s.replace('engine-sources-v3.json','engine-sources-v4.json').replace('staging-v2/','staging-v3/').replace('captures-v2/','captures-v3/')
ast.parse(s)
p=OUT/'proposed-transition-v3/transition_v3.py'
if p.exists()and p.read_text()!=s:raise ValueError('Immutable transition proposal differs')
p.write_text(s)
def pin(path):
 b=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
manifest=json.loads((ROOT/'campaign-code/theory390-394/engineering/engine-sources-v3.json').read_bytes())
manifest['schema']='SequentialCampaignEngineSources-v4'
for row in manifest['sources']:
 old=row['destination_role']
 if old in('publication-prep/run_publication_v4.py','publication-prep/assemble_records_v4.py'):
  name=old.rsplit('/',1)[1].replace('_v4.py','_v5.py');role='publication-prep/'+name
  ref=pin(OUT/'proposed-publication-v5'/name);ref['path']='campaign-code/theory391/'+role
  row.update(destination_role=role,source_campaign=391,source=ref)
raw=(json.dumps(manifest,indent=2,sort_keys=True)+'\n').encode();p=OUT/'proposed-transition-v3/engine-sources-v4.json'
if p.exists()and p.read_bytes()!=raw:raise ValueError('Immutable inventory proposal differs')
p.write_bytes(raw)
print('Prepared versioned successor transition and mixed-base manifest; no engineering/authority file changed.')

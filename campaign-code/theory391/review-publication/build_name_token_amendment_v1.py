from pathlib import Path
from hashlib import sha256
import ast,json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
fin=(OUT/'proposed-publication-v7/finalize_continuity_v2.py').read_text()
for old in ('root_theory390_result','root_theory390_next_action','actual_theory390_receiver_passes','root_theory390_precise_residual_record_ids'):
 if fin.count(old)!=1:raise ValueError('Unexpected documentary keyword count '+old)
 fin=fin.replace(old,old.replace('390','391'))
run=(OUT/'proposed-publication-v7/run_publication_v7.py').read_text().replace("'continuity':'finalize_continuity_v2.py'","'continuity':'finalize_continuity_v3.py'")
t=(OUT/'proposed-transition-v5/transition_v5.py').read_text().replace("in(tokenize.STRING,tokenize.COMMENT,getattr(tokenize,'FSTRING_MIDDLE',-1))","in(tokenize.STRING,tokenize.COMMENT,tokenize.NAME,getattr(tokenize,'FSTRING_MIDDLE',-1))").replace('run_publication_v7.py','run_publication_v8.py').replace('finalize_continuity_v2.py','finalize_continuity_v3.py').replace('engine-sources-v6.json','engine-sources-v7.json').replace('staging-v5/','staging-v6/').replace('captures-v5/','captures-v6/')
for p,raw in [(OUT/'proposed-publication-v8/finalize_continuity_v3.py',fin),(OUT/'proposed-publication-v8/run_publication_v8.py',run),(OUT/'proposed-transition-v6/transition_v6.py',t)]:
 ast.parse(raw)
 if p.exists()and p.read_text()!=raw:raise ValueError('Immutable proposal differs')
 p.write_text(raw)
def pin(path):
 b=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
m=json.loads((OUT/'proposed-transition-v5/engine-sources-v6.json').read_bytes());m['schema']='SequentialCampaignEngineSources-v7'
for row in m['sources']:
 old=row['destination_role'].rsplit('/',1)[1]
 if old in('run_publication_v7.py','finalize_continuity_v2.py'):
  name='run_publication_v8.py'if old.startswith('run_')else'finalize_continuity_v3.py';role='publication-prep/'+name;ref=pin(OUT/'proposed-publication-v8'/name);ref['path']='campaign-code/theory391/'+role
  row.update(destination_role=role,source_campaign=391,source=ref)
b=(json.dumps(m,indent=2,sort_keys=True)+'\n').encode();p=OUT/'proposed-transition-v6/engine-sources-v7.json'
if p.exists()and p.read_bytes()!=b:raise ValueError('Immutable manifest differs')
p.write_bytes(b)
print('Prepared final documentary NAME-token amendment; prior sealed proposals untouched.')

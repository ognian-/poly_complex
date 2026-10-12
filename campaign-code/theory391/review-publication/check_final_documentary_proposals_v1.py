from pathlib import Path
from hashlib import sha256
import ast,importlib.util,json,re,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
checks=[]
def need(ok,why):
 if not ok:raise ValueError(why)
def check(name,ok):need(ok,name);checks.append(dict(name=name,status='PASS'))
def pin(path):
 p=Path(path);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
p=OUT/'proposed-publication-v6/publish_scoped_math_v5.py';r=OUT/'proposed-publication-v6/run_publication_v6.py';t=OUT/'proposed-transition-v4/transition_v4.py';m=OUT/'proposed-transition-v4/engine-sources-v5.json'
oldp=(ROOT/'campaign-code/theory391/publication-prep/publish_scoped_math_v4.py').read_text();oldr=(OUT/'proposed-publication-v5/run_publication_v5.py').read_text();oldt=(OUT/'proposed-transition-v3/transition_v3.py').read_text()
check('publisher changes exactly one current391 documentary campaign label',p.read_text()==oldp.replace('Theory390 publishes ','Theory391 publishes ')and oldp.count('Theory390 publishes ')==1)
check('runner changes only publisher target from reviewed v5',r.read_text()==oldr.replace("'publish':'publish_scoped_math_v4.py'","'publish':'publish_scoped_math_v5.py'"))
check('transition changes only explicit source-role and staging/manifest versions',t.read_text()==oldt.replace("'run_publication_v5.py','publish_scoped_math_v4.py'","'run_publication_v6.py','publish_scoped_math_v5.py'").replace('engine-sources-v4.json','engine-sources-v5.json').replace('staging-v3/','staging-v4/').replace('captures-v3/','captures-v4/'))
spec=importlib.util.spec_from_file_location('final_transition_proposal',t);engine=importlib.util.module_from_spec(spec);spec.loader.exec_module(engine)
manifest=json.loads(m.read_bytes());check('final inventory keeps12 explicit roles and8 unchanged Theory390 sources',len(manifest['sources'])==12 and sum(row['source_campaign']==390 for row in manifest['sources'])==8)
lookup={x.name:x for x in [p,r,OUT/'proposed-publication-v5/assemble_records_v5.py']}
rendered=[]
for campaign in (392,393,394):
 files=[];bodies={}
 for row in manifest['sources']:
  source=ROOT/row['source']['path'];source=source if source.exists()else lookup[source.name]
  ref=pin(source);need((ref['bytes'],ref['sha256'])==(row['source']['bytes'],row['source']['sha256']),'Manifest source digest mismatch')
  original=source.read_text();raw=engine.translate(original,campaign,row['source_campaign']);ast.parse(raw);role=row['destination_role'];bodies[role]=raw
  for runtime in re.findall(r'apoly/[A-Za-z0-9_]+\.py',original):need(raw.count(runtime)==original.count(runtime),'Historical runtime identity changed')
  files.append(dict(path=f'campaign-code/theory{campaign}/'+role,bytes=len(raw.encode()),sha256=sha256(raw.encode()).hexdigest()))
 check(f'{campaign} publisher label and all work documentary strings advance',f'Theory{campaign} publishes 'in bodies['publication-prep/publish_scoped_math_v5.py'] and f'evidence/Theory{campaign}-work-'in bodies['publication-prep/assemble_records_v5.py'] and f'Theory{campaign} root-adjudicated mathematical phase.'in bodies['publication-prep/assemble_records_v5.py'])
 check(f'{campaign} final runner selects both reviewed serializers',"'publish':'publish_scoped_math_v5.py','assemble':'assemble_records_v5.py'"in bodies['publication-prep/run_publication_v6.py'])
 check(f'{campaign} actual trajectory qualification remains mandatory',"qualification_ref=pin(D+'review-runtime/trajectory/publication-qualification-v1.json')"in bodies['publication-prep/assemble_records_v5.py'])
 check(f'{campaign} unchanged historical router and closure source-growth boundary retained','def source_growth_contract'in bodies['closure-prep/finish_campaign_v4.py'])
 rendered.append(dict(campaign=campaign,files=files))
report=dict(schema='Theory391FinalDocumentaryProposalReview-v1',status='PASS',automatic_promotions=0,root_adoption_required=True,checks=checks,count=len(checks),implementation=pin(__file__),proposals=[dict(source=pin(x),destination=dest)for x,dest in [(p,'campaign-code/theory391/publication-prep/publish_scoped_math_v5.py'),(r,'campaign-code/theory391/publication-prep/run_publication_v6.py'),(t,'campaign-code/theory390-394/engineering/transition_v4.py'),(m,'campaign-code/theory390-394/engineering/engine-sources-v5.json')]],retained_assembler=pin(OUT/'proposed-publication-v5/assemble_records_v5.py'),previous_qualified_assembler_review=pin(OUT/'publication-v5-proposal-review-v1.json'),previous_fstring_renderer_review=pin(OUT/'transition-v3-proposal-review-v1.json'),rendered=rendered,authority_writes=0,real_successor_opened=False,limitations=['Root must install exact reviewed proposal bytes at listed destinations and run actual publication plan.','No historical artifact or frozen proposal was rewritten; publisher mathematics and raw trajectory arithmetic are unchanged.'])
b=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode();path=OUT/'final-documentary-proposal-review-v1.json';need(not path.exists()or path.read_bytes()==b,'Immutable review differs');path.write_bytes(b)
print(json.dumps(dict(status='PASS',checks=len(checks),receipt=pin(path),proposals=report['proposals']),indent=2))

from pathlib import Path
from hashlib import sha256
import ast,importlib.util,io,json,re,sys,tokenize
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
checks=[]
def need(ok,why):
 if not ok:raise ValueError(why)
def check(name,ok):need(ok,name);checks.append(dict(name=name,status='PASS'))
def reject(name,fn):
 try:fn()
 except(ValueError,KeyError):checks.append(dict(name=name,status='PASS',hostile='REJECTED'));return
 raise ValueError('Hostile accepted: '+name)
def pin(path):
 p=Path(path);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def load(name,path):
 spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
fin=OUT/'proposed-publication-v8/finalize_continuity_v3.py';run=OUT/'proposed-publication-v8/run_publication_v8.py';tp=OUT/'proposed-transition-v6/transition_v6.py';mp=OUT/'proposed-transition-v6/engine-sources-v7.json'
engine=load('name_amended_transition',tp);old=load('name_previous_transition',OUT/'proposed-transition-v5/transition_v5.py')
expected=(OUT/'proposed-publication-v7/finalize_continuity_v2.py').read_text()
keys=('root_theory390_result','root_theory390_next_action','actual_theory390_receiver_passes','root_theory390_precise_residual_record_ids')
for key in keys:expected=expected.replace(key,key.replace('390','391'))
check('current391 finalizer changes exactly four mislabeled documentary keys',fin.read_text()==expected and all(k.replace('390','391')in expected and k not in expected for k in keys))
check('runner changes only finalizer target from sealed v7',run.read_text()==(OUT/'proposed-publication-v7/run_publication_v7.py').read_text().replace("'continuity':'finalize_continuity_v2.py'","'continuity':'finalize_continuity_v3.py'"))
manifest=json.loads(mp.read_bytes());lookup={p.name:p for folder in('proposed-publication-v7','proposed-publication-v8')for p in(OUT/folder).glob('*.py')};rendered=[]
for campaign in(392,393,394):
 bodies={};files=[];namechanges=[]
 for row in manifest['sources']:
  p=ROOT/row['source']['path'];p=p if p.exists()else lookup[p.name];ref=pin(p);need((ref['bytes'],ref['sha256'])==(row['source']['bytes'],row['source']['sha256']),'Source pin differs')
  original=p.read_text();previous=old.translate(original,campaign,row['source_campaign']);current=engine.translate(original,campaign,row['source_campaign']);ast.parse(current)
  ot=list(tokenize.generate_tokens(io.StringIO(previous).readline));nt=list(tokenize.generate_tokens(io.StringIO(current).readline));need(len(ot)==len(nt),'Token count changed')
  base=row['source_campaign'];mapping={base-1:campaign-1,base:campaign,base+1:campaign+1};pattern='|'.join(map(str,sorted(mapping)))
  for a,b in zip(ot,nt):
   need(a.type==b.type,'Token kind changed')
   if a.string!=b.string:
    need(a.type==tokenize.NAME,'Unexpected non-NAME delta from reviewed previous renderer')
    expected=re.sub(r'(?i)(theory)('+pattern+r')(?![0-9])',lambda m:m[1]+str(mapping[int(m[2])]),a.string)
    expected=re.sub(r'\bt'+str(base)+r'(?=[-_])','t'+str(campaign),expected)
    need(b.string==expected,'Unrelated identifier changed');namechanges.append(dict(role=row['destination_role'],before=a.string,after=b.string))
  for runtime in re.findall(r'apoly/[A-Za-z0-9_]+\.py',original):need(current.count(runtime)==original.count(runtime),'Historical runtime identity changed')
  bodies[row['destination_role']]=current;files.append(dict(path=f'campaign-code/theory{campaign}/'+row['destination_role'],bytes=len(current.encode()),sha256=sha256(current.encode()).hexdigest()))
 check(f'{campaign} NAME correction leaves all other executable tokens unchanged',True)
 check(f'{campaign} all four current addendum keys rendered correctly',all(k.replace('390',str(campaign))in bodies['publication-prep/finalize_continuity_v3.py']for k in keys))
 check(f'{campaign} all documentary f-string labels remain correct',f'Theory{campaign} publishes 'in bodies['publication-prep/publish_scoped_math_v6.py'] and f'evidence/Theory{campaign}-work-'in bodies['publication-prep/assemble_records_v6.py'])
 check(f'{campaign} every current publication consumer imports preflight2',all('from preflight_v2 import'in bodies['publication-prep/'+name]for name in('run_publication_v8.py','publish_scoped_math_v6.py','assemble_records_v6.py','finalize_continuity_v3.py')))
 check(f'{campaign} generic actual clean closure authority retained',"actual_clean_closure=receipt"in bodies['closure-prep/finish_campaign_v4.py'])
 rendered.append(dict(campaign=campaign,files=files,name_corrections=namechanges))
fixture="root_theory391_result=1\nroot_theory391_next_action=2\nactual_theory391_receiver_passes=3\nroot_theory391_precise_residual_record_ids=[]\nsource391=5\ntheory3910=6\ncurrent_atlas_search_389=7\n"
new=engine.translate(fixture,394,391)
check('NAME fixture maps current campaign without cascading or changing lookalikes',all(k.replace('390','394')in new for k in keys)and all(x in new for x in('source391=5','theory3910=6','current_atlas_search_389=7')))
reject('invalid source campaign still rejected',lambda:engine.translate(fixture,394,True))
reject('outside authorized campaign still rejected',lambda:engine.translate(fixture,395,391))
# The final installation is one exact seven-file amendment; unchanged preflight,
# assembler and publisher remain the previously hostile-tested proposal bytes.
current=[OUT/'proposed-publication-v7/preflight_v2.py',OUT/'proposed-publication-v7/publish_scoped_math_v6.py',OUT/'proposed-publication-v7/assemble_records_v6.py',fin,run]
proposals=[dict(source=pin(p),destination='campaign-code/theory391/publication-prep/'+p.name)for p in current]+[dict(source=pin(tp),destination='campaign-code/theory390-394/engineering/transition_v6.py'),dict(source=pin(mp),destination='campaign-code/theory390-394/engineering/engine-sources-v7.json')]
report=dict(schema='Theory391FinalPublicationEngineAmendmentReview-v1',status='PASS',automatic_promotions=0,root_adoption_required=True,count=len(checks),checks=checks,proposals=proposals,implementation=pin(__file__),contained_blind_pin_review=pin(OUT/'blind-pin-amendment-review-v1.json'),trajectory_qualification_review=pin(OUT/'publication-v5-proposal-review-v1.json'),rendered=rendered,closure_alias_qualification='The redundant current391 actual_Theory390_clean_closure alias remains historical documentary compatibility only. Generic actual_clean_closure is authoritative; future token rendering maps the alias as a predecessor-named identifier, never substitutes it for the generic pointer.',historical_opening_and_publication_bytes_unchanged=True,authority_writes=0,real_successor_opened=False,limitations=['Root must install the seven exact proposal files and run full actual publication preflight/plan.','This amendment changes documentary campaign labels, explicit blind-pin qualification and exact trajectory display; it creates no mathematical execution or promotion.'])
b=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode();p=OUT/'final-publication-engine-amendment-review-v1.json';need(not p.exists()or p.read_bytes()==b,'Immutable review differs');p.write_bytes(b)
print(json.dumps(dict(status='PASS',checks=len(checks),receipt=pin(p),proposals=proposals),indent=2))

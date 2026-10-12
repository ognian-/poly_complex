"""Admitted public retrieval and rejection of deliberately incomplete local config copies."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,copy
D=Path(__file__).resolve().parent;R=next(p for p in D.parents if (p/'apoly/checked_source_service_qualified.py').is_file())

def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(name,x):
 p=D/name;assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)

def main():
 assert(R/'search-current.json').read_bytes()==(R/'theory387-search-current-v2.json').read_bytes()
 cfg=read('search-current.json');cappin=pin('search-current.json');manifest=read(cfg['checked_source_services']['manifest']['path']);qdoc=read(manifest['receiver_qualifications']['path']);quals={q['service_id']:q for q in qdoc['qualifications']};records={r['id']:r for r in manifest['services']};rows=[]
 freeze=write('qualification-boundary-frozen-v1.json',dict(schema='Theory387QualificationBoundaryFreeze-v1',config=cappin,implementation=pin(Path(__file__)),qualified_services=sorted(quals),cases=['qualified inherited discovery','qualified inherited execution','missing receiver qualification reference','missing required qualifier identities','changed manifest digest','point service given distance schema'],automatic_promotions=0))
 def call(name,cmd,code):
  p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=360);op=D/(name+'-stdout.json');ep=D/(name+'-stderr.txt');assert not op.exists();op.write_text(p.stdout);ep.write_text(p.stderr)
  assert p.returncode==code,(name,p.returncode,p.stderr)
  out=json.loads(p.stdout if p.stdout.strip()else p.stderr);rows.append(dict(case=name,command=cmd,returncode=p.returncode,stdout=pin(op),stderr=pin(ep),status=out.get('status','discovery')));return out
 out=call('qualified-inherited-discovery',['python3','apoly/checked_source_service_qualified.py','list','--query','t384-angular'],0)
 q=next(r for r in out['matches']if r['id']=='t384-angular');assert q['current_receiver_qualification']==quals['t384-angular']and 'historical_service_contract'in q
 sid='t384-angular';out=call('qualified-inherited-execution',['python3','apoly/checked_source_service_qualified.py','execute',sid,'--input',records[sid]['positive_example']['path']],0)
 assert out['current_receiver_qualification']==quals[sid]and out['output']['schema']=='ReceiverQualifiedCheckedOutput-v1'and not out['output']['original_cyclic_same_reference_claim_valid']and 'historical_checker_output'in out
 for name,key in [('missing-service-qualifications','receiver_qualifications'),('missing-required-qualifiers','required_qualification_service_ids')]:
  bad=copy.deepcopy(manifest);del bad[key];ref=write(name+'-manifest.json',bad);test=copy.deepcopy(cfg);test['checked_source_services']['manifest']=ref;c=write(name+'-config.json',test)
  out=call(name,['python3','apoly/checked_source_service_qualified.py','--config',c['path'],'list'],2);assert out['status']=='rejected'
 bad=copy.deepcopy(cfg);bad['checked_source_services']['manifest']['sha256']='0'*64;ref=write('changed-manifest-pin-config.json',bad);out=call('changed-manifest-pin',['python3','apoly/checked_source_service_qualified.py','--config',ref['path'],'list'],2);assert out['status']=='rejected'
 wrong=write('wrong-schema-input.json',dict(schema='ExactSquaredDistancesInput-v1',squared_distances=[[0,1],[1,0]],simplices=[[0,1]]))
 out=call('literal-service-schema',['python3','apoly/checked_source_service_qualified.py','execute','t387-exact-metric-profile','--input',wrong['path']],2);assert out['status']=='rejected'
 assert pin('search-current.json')==cappin
 write('qualification-boundary-review-v1.json',dict(schema='Theory387PublicQualificationBoundaryReview-v1',status='PASS',actual_public_invocations=len(rows),freeze=freeze,inherited_service_replays=1,reason_for_inherited_replay='New current registry/configuration must preserve mandatory historical receiver qualification through actual dispatch.',rows=rows,admission_unchanged=pin(cfg['checked_source_services']['admission']['path']),forged_admission=False,current_config_unchanged=True,automatic_promotions=0));print(json.dumps(dict(status='PASS',actual_public_invocations=len(rows))))
if __name__=='__main__':main()

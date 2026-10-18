from pathlib import Path
import json,subprocess,sys,copy
D=Path(__file__).resolve().parent
base=json.loads((D/'requests/projector-positive.json').read_text());cases=[]
variants=[('positive',base,'PASS'),('changed',dict(base,factors=['rational-9','rational-11']),'PASS'),('cm15-partial',dict(base,factors=['rational-9'],goal='primitive-CM15-H1'),'PARTIAL'),('integral-hostile',dict(base,coefficient_ring='Z'),'REJECT'),('oldmark-hostile',dict(base,receiver='original98-ribbon'),'REJECT'),('unknown-hostile',dict(base,factors=['rational-100']),'REJECT'),('duplicate-hostile',dict(base,factors=['rational-1','rational-1']),'REJECT'),('extra-hostile',dict(base,automatic_promotions=1),'REJECT'),('bool-hostile',dict(base,factors=[True]),'REJECT'),('DGR-holdout',dict(base,receiver='actual-DGR-GU'),'REJECT')]
for name,req,status in variants:
 p=subprocess.run([sys.executable,str(D/'projector_service_v1.py'),'-'],input=json.dumps(req),text=True,capture_output=True,timeout=30);r=json.loads(p.stdout);assert r['status']==status and p.returncode==(2 if status=='REJECT'else 0)
 (D/('projector-'+name+'-output-v1.json')).write_text(json.dumps(r,indent=2)+'\n');cases.append(dict(name=name,expected=status,actual=r['status'],exit=p.returncode,image_rank=r.get('H1_image_rank')))
assert cases[0]['image_rank']==8 and cases[1]['image_rank']==32 and cases[2]['image_rank']==16
(D/'projector-service-validation-v1.json').write_text(json.dumps(dict(schema='Theory433ProjectorServiceValidation-v1',status='PASS',cases=cases,automatic_promotions=0),indent=2)+'\n');print(json.dumps(cases))

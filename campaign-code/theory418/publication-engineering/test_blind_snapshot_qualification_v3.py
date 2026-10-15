from pathlib import Path
import sys,importlib.util,json,copy,hashlib
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent;D='campaign-code/theory418/'
sys.path.insert(0,str(R/D/'publication-prep'));sys.path.insert(0,str(E))
p=E/'proposed-helpers-v3/publication-prep/preflight_v3.py';sp=importlib.util.spec_from_file_location('blind_snapshot_test_preflight',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
original=json.loads((R/D/'blind/advisory-v1.json').read_text());before=(R/D/'blind/advisory-v1.json').read_bytes();seen=m.check_refs(original);assert len(seen)>0
checks=[]
def reject(label,fn):
 try:fn()
 except Exception as e:checks.append(dict(name=label,rejected=True,error=str(e)));return
 raise AssertionError('hostile accepted: '+label)
x=copy.deepcopy(m.BLIND_EXTERNAL_ORIGINAL);x['bytes']+=1;reject('same-path-wrong-byte-count',lambda:m.check_refs(x))
x=copy.deepcopy(m.BLIND_EXTERNAL_ORIGINAL);x['sha256']='0'*64;reject('same-path-wrong-digest',lambda:m.check_refs(x))
x=copy.deepcopy(m.BLIND_EXTERNAL_ORIGINAL);x['path']=x['path'].replace('theory417','theory416');reject('other-external-view',lambda:m.check_refs(x))
x=copy.deepcopy(m.BLIND_EXTERNAL_ORIGINAL);x['path']='/etc/passwd';reject('arbitrary-absolute-file',lambda:m.check_refs(x))
assert (R/D/'blind/advisory-v1.json').read_bytes()==before
out=dict(schema='Theory418BlindSnapshotQualificationValidation-v1',status='PASS-ADVISORY',raw_blind_packet=dict(path=D+'blind/advisory-v1.json',bytes=len(before),sha256=hashlib.sha256(before).hexdigest()),unique_verified_pins=len(seen),exact_external_projection=m.BLIND_EXTERNAL_SNAPSHOT,hostile_controls=checks,raw_packet_changed=False,external_view_changed=False,automatic_promotions=0,root_adjudicated=False)
(E/'blind-snapshot-qualification-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'pins':len(seen),'hostiles':len(checks)}))

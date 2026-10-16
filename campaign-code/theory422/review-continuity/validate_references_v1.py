"""Check every pinned file and JSON pointer in this advisory output, without replaying mathematics."""
from common_v1 import *
import time,argparse
ap=argparse.ArgumentParser();ap.add_argument('--version',type=int,default=1);ap.add_argument('--prior');a=ap.parse_args()
prior=read(a.prior)if a.prior else None
priorpins={p['path']:p for p in prior['input_files']}if prior else {}
unchanged=[]
start=time.monotonic();inputs=[];manifests={};references=0;pin_occurrences=0;errors=[]
def walk(x,origin):
 global references,pin_occurrences
 if isinstance(x,list):
  for z in x:walk(z,origin)
 elif isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   try:
    px=pin(x);manifests[px['path']]=px;pin_occurrences+=1
   except Exception as e:errors.append(dict(origin=origin,path=x['path'],error=str(e)))
  if 'manifest'in x and 'json_pointer'in x:
   try:resolve(x);references+=1
   except Exception as e:errors.append(dict(origin=origin,reference=x,error=str(e)))
  for z in x.values():walk(z,origin)
for f in sorted(O.glob('*.json*')):
 if f.name.startswith(('reference-validation','seal-')):continue
 p=pin(str(f));inputs.append(p)
 if priorpins.get(p['path'])==p:
  unchanged.append(p);continue
 try:walk(read(p),p['path'])
 except Exception as e:errors.append(dict(origin=p['path'],error=str(e)))
j=dict(schema='Theory422ContinuityReferenceValidation-v1',status='PASS-ADVISORY'if not errors else'FAIL',input_files=inputs,prior_validation=pin(a.prior)if a.prior else None,unchanged_files_checked_by_digest_only=unchanged,pin_occurrences=pin_occurrences,unique_files=len(manifests),json_pointers=references,errors=errors,all_own_files_below_decimal100MB=all(p['bytes']<100000000 for p in inputs),elapsed_seconds=round(time.monotonic()-start,3),no_mathematical_reexecution=True,automatic_promotions=0)
save('reference-validation-v'+str(a.version),j);print(json.dumps({k:v for k,v in j.items()if k not in ['input_files','unchanged_files_checked_by_digest_only']},indent=2));assert not errors

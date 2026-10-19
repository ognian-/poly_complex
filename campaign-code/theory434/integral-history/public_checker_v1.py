"""Separately callable434 integralcheckers; no atlas mutations or nativecomposition."""
from pathlib import Path
import json,sys,argparse,hashlib,os
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def evaluate(req):
 if type(req)is not dict or req.get('schema')!='Theory434IntegralRequest-v1':raise ValueError('exactrequestschema required')
 svc=req.get('service')
 if svc=='actual-Gamma-exp-step':
  if set(req)!={'schema','service','operation_index'}:raise ValueError('exactarithmeticfields required')
  import arithmetic_schedule_v1 as A
  z=A.evaluate(req['operation_index']);return dict(schema='Theory434IntegralResponse-v1',status='PASS',request=req,result=z,native_composable=False,automatic_promotions=0)
 if svc=='conditional98-polynomial-Smith':
  if set(req)!={'schema','service','sign','power'}or type(req['sign'])is not int or req['sign']not in[-1,1]or type(req['power'])is not int or not 1<=req['power']<=8:raise ValueError('sign±1 andpower1..8 exactintegersrequired')
  from sage.all import matrix,ZZ,identity_matrix
  p=R/'campaign-code/theory433/integral-history/nielsen-integral-model-output-v1.json';z=json.load(open(p));Z=matrix(ZZ,z['central_involution_matrix']);M=(identity_matrix(ZZ,98)+req['sign']*Z)**req['power'];S=M.smith_form(transformation=False);ds=[abs(int(S[i,i]))for i in range(98)if S[i,i]]
  return dict(schema='Theory434IntegralResponse-v1',status='PASS',request=req,receiver_pin=pin(p),nonzero_Smith=ds,free_cokernel_rank=98-len(ds),actual_original_ribbon_marking=False,native_composable=False,automatic_promotions=0)
 raise ValueError('registeredservice required')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('request');p.add_argument('--output');a=p.parse_args()
 try:z=evaluate(json.load(open(a.request)))
 except ValueError as e:print(json.dumps(dict(status='GUARD-REJECTED',reason=str(e),automatic_promotions=0)));sys.exit(2)
 b=json.dumps(z,indent=2)+'\n'
 if a.output:Path(a.output).write_text(b)
 else:print(b,end='')

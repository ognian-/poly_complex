"""Exact factorization criterion on the literal two-map Hermitian receiver."""
import json,sys,re,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent
PIN='af0b159bfa240ca90a86914668d3a1dcf799ed372cc3a0c28feb78abf9e68c31'
SCHEMA='Theory405HermitianHalfInput-v1'
RECEIVER='F729-H28-G56-H98-M12M23-M12M23M12-v1'
def run(d):
 if not isinstance(d,dict)or set(d)!={'schema','receiver','numerator_coefficients','denominator'}:raise ValueError('exact keys required')
 if d['schema']!=SCHEMA or d['receiver']!=RECEIVER:raise ValueError('unprovided receiver')
 if type(d['denominator'])is not int or d['denominator']!=2:raise ValueError('only division by2 is proved')
 a=d['numerator_coefficients']
 if not isinstance(a,list)or len(a)!=2 or any(type(v)is not int or abs(v)>10**6 for v in a):raise ValueError('two bounded exact integer coefficients required')
 if hashlib.sha256((P/'Hermitian-torsion-output-v1.json').read_bytes()).hexdigest()!=PIN:raise ValueError('changed geometric torsion evidence')
 m,n=a
 if n%2:return {'status':'rejected','reason':'Numerator acts nontrivially on actual geometric J(C7)[2] because N does and M does not','automatic_promotions':0}
 norm=9*m*m-3*m*n+15*n*n
 return {'status':'checked','actual_map_recipe':f'{m}*(M/2)+{n//2}*N','division_identity':f'2*alpha={m}*M+{n}*N','Rosati_composition_scalar':norm,'field':'F729 with the pinned compatible curve identifications','existence_authority':'Actual etale2torsion factorization through[2]; unique map descends overF729','equations_serialized':False,'delta7_kernel_computed':False,'full_Hom_basis':False,'automatic_promotions':0}
def strict(raw):
 def pairs(p):
  d={}
  for k,v in p:
   if k in d:raise ValueError('duplicate key')
   d[k]=v
  return d
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda s:(_ for _ in ()).throw(ValueError('nonfinite')))
if __name__=='__main__':
 try:r=run(strict(sys.stdin.read()));print(json.dumps(r,sort_keys=True));sys.exit(0 if r['status']=='checked'else 2)
 except (ValueError,TypeError,KeyError)as e:print(json.dumps({'status':'rejected','reason':str(e),'automatic_promotions':0}));sys.exit(2)

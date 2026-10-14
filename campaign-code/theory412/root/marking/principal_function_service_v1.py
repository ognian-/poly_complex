"""Exact factorized principal functions on the fixed36-divisor receiver."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import argparse,json,sys
ROOT=Path(__file__).resolve().parents[4]
DATA='campaign-code/theory412/root/marking/norm-branch-principal-data-v1.json'
RECEIVER='Theory412-actual-common-K192-anti24-35-48-59-branch102-113'
SCHEMA='Theory412PrincipalFunctionRequest-v1'
def need(ok,msg):
 if not ok:raise ValueError(msg)
def unique(pairs):
 out={}
 for k,v in pairs:
  need(k not in out,'Duplicate JSON key');out[k]=v
 return out
def verify_pin(ref):
 p=ROOT/ref['path'];need(not Path(ref['path']).is_absolute() and p.resolve().is_relative_to(ROOT),'Invalid dependency path')
 raw=p.read_bytes();need(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],'Changed dependency: '+ref['path'])
def rowmul(v,M):return [sum(v[k]*M[k][j] for k in range(len(v)))for j in range(len(M[0]))]
def construct(req):
 need(type(req)is dict and set(req)=={'schema','receiver','divisor_coefficients'},'Exact request fields required')
 need(req['schema']==SCHEMA and req['receiver']==RECEIVER,'Wrong schema or receiver')
 r=req['divisor_coefficients'];need(type(r)is list and len(r)==36 and all(type(c)is int and abs(c)<=100000 for c in r),'Exactly36 genuine integers, absolute value<=100000 required')
 raw=(ROOT/DATA).read_bytes();data=json.loads(raw)
 for ref in data['source_pins']:verify_pin(ref)
 H=data['relation_basis'];inv=[[Fraction(x)for x in row]for row in data['pivot_matrix_inverse']];piv=data['pivot_columns'];coeff=rowmul([r[i]for i in piv],inv)
 residue=[a-b for a,b in zip(r,rowmul(coeff,H))]
 if any(residue):
  return dict(schema='Theory412PrincipalFunctionResponse-v1',status='CHECKED-NONRELATION',automatic_promotions=0,receiver=RECEIVER,relation=False,residual=[str(c)for c in residue],function=None)
 need(all(c.denominator==1 for c in coeff),'Integral saturated relation coordinates required')
 coeff=[int(c)for c in coeff];exps=rowmul(coeff,data['relation_function_exponents']);need(rowmul(exps,data['function_divisors'])==r,'Exact divisor reconstruction failed')
 weights=data['homogeneous_weights'];degree_num=sum(max(0,e)*w for e,w in zip(exps,weights));degree_den=sum(max(0,-e)*w for e,w in zip(exps,weights));need(degree_num==degree_den,'Projective homogeneous weight mismatch')
 factors=[dict(index=i,exponent=e,**f)for i,(e,f)in enumerate(zip(exps,data['generator_functions']))if e]
 return dict(schema='Theory412PrincipalFunctionResponse-v1',status='CONSTRUCTED',automatic_promotions=0,receiver=RECEIVER,relation=True,divisor_coefficients=r,relation_coordinates=coeff,function=dict(representation='Product of the following exact homogeneous factors to the indicated signed integer powers',factors=factors,numerator_degree_before_cancellation=degree_num,denominator_degree_before_cancellation=degree_den),data=dict(path=DATA,bytes=len(raw),sha256=sha256(raw).hexdigest()),authority='Exact rational-function factor recipe using independently reviewed fixed conic factorization and saturated relation lattice; no automatic promotion.',limits=['Fixed36divisor receiver and retained commonK192 place only.','This is not the full174divisor catalog, arbitraryCH2, a native composition rule, or a family/monodromy comparison.'])
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);a=ap.parse_args()
 try:
  raw=Path(a.input).read_bytes();need(len(raw)<=20000,'Input byte limit exceeded');req=json.loads(raw,object_pairs_hook=unique);out=construct(req)
 except (ValueError,TypeError,KeyError,OSError,ZeroDivisionError)as e:
  print(json.dumps(dict(schema='Theory412PrincipalFunctionResponse-v1',status='GUARD-REJECTED',automatic_promotions=0,reason=str(e)),sort_keys=True));return 2
 print(json.dumps(out,indent=2,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())

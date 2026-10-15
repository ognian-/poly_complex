"""Exact factorized principal functions on the declared192-divisor receiver."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import argparse,json,sys
ROOT=Path(__file__).resolve().parents[4]
DATA='campaign-code/theory415/root/marking/catalog-section-expansion-output-v1.json'
DATA_SHA256='532b1e7864e5703dde0959160c671702aae41195c3b6cd8a8a0a37ed46b454ff'
RECEIVER='Theory415-actual-catalog192-rank90-retained-individual-places'
SCHEMA='Theory415CatalogPrincipalFunctionRequest-v1'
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
def verify_embedded(x):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=set(x):verify_pin(x)
  for v in x.values():verify_embedded(v)
 elif type(x)is list:
  for v in x:verify_embedded(v)
def rowmul(v,M):return [sum(v[k]*M[k][j] for k in range(len(v)))for j in range(len(M[0]))]
def construct(req):
 need(type(req)is dict and set(req)=={'schema','receiver','divisor_coefficients'},'Exact request fields required')
 need(req['schema']==SCHEMA and req['receiver']==RECEIVER,'Wrong schema or receiver')
 r=req['divisor_coefficients'];need(type(r)is list and len(r)==192 and all(type(c)is int and abs(c)<=100000 for c in r),'Exactly192 genuine integers, absolute value<=100000 required')
 raw=(ROOT/DATA).read_bytes();need(sha256(raw).hexdigest()==DATA_SHA256,'Changed construction data');data=json.loads(raw)
 for ref in data['pins']:verify_pin(ref)
 verify_embedded(data['generator_functions'])
 H=data['relation_basis'];inv=[[Fraction(x)for x in row]for row in data['pivot_matrix_inverse']];piv=data['pivot_columns'];coeff=rowmul([r[i]for i in piv],inv)
 residue=[a-b for a,b in zip(r,rowmul(coeff,H))]
 if any(residue):
  return dict(schema='Theory415CatalogPrincipalFunctionResponse-v1',status=('CHECKED-NONRELATION' if any(rowmul(r,data['NS_class_matrix'])) else 'UNCONSTRUCTED-RELATION'),automatic_promotions=0,receiver=RECEIVER,relation=not any(rowmul(r,data['NS_class_matrix'])),residual=[str(c)for c in residue],class_residual=rowmul(r,data['NS_class_matrix']),function=None,guard='A true class relation outside the constructed rank90 is pending; this is not a proof of nonprincipality.')
 need(all(c.denominator==1 for c in coeff),'Integral saturated relation coordinates required')
 coeff=[int(c)for c in coeff];exps=rowmul(coeff,data['relation_function_exponents']);need(rowmul(exps,data['function_divisors'])==r,'Exact divisor reconstruction failed')
 weights=data['homogeneous_weights'];degree_num=sum(max(0,e)*w for e,w in zip(exps,weights));degree_den=sum(max(0,-e)*w for e,w in zip(exps,weights));need(degree_num==degree_den,'Projective homogeneous weight mismatch')
 factors=[dict(index=i,exponent=e,**f)for i,(e,f)in enumerate(zip(exps,data['generator_functions']))if e]
 return dict(schema='Theory415CatalogPrincipalFunctionResponse-v1',status='CONSTRUCTED',automatic_promotions=0,receiver=RECEIVER,relation=True,divisor_coefficients=r,relation_coordinates=coeff,function=dict(representation='Product of the following exact homogeneous factors to the indicated signed integer powers',factors=factors,numerator_degree_before_cancellation=degree_num,denominator_degree_before_cancellation=degree_den),data=dict(path=DATA,bytes=len(raw),sha256=sha256(raw).hexdigest()),authority='Exact rational-function factor recipe using literal sections on all96 anti-conics and the retained branch/tau/quartic supports, pending independent review and saturated relation lattice; no automatic promotion.',limits=['Declared192divisor receiver; rank90 constructed sublattice and individually retained algebraic places only.','The full rank174 relation lattice is not constructed; no arbitraryCH2, native composition or family/monodromy comparison.'])
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);a=ap.parse_args()
 try:
  raw=Path(a.input).read_bytes();need(len(raw)<=20000,'Input byte limit exceeded');req=json.loads(raw,object_pairs_hook=unique);out=construct(req)
 except (ValueError,TypeError,KeyError,OSError,ZeroDivisionError)as e:
  print(json.dumps(dict(schema='Theory415CatalogPrincipalFunctionResponse-v1',status='GUARD-REJECTED',automatic_promotions=0,reason=str(e)),sort_keys=True));return 2
 print(json.dumps(out,indent=2,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())

"""Checked signed divisor equations for the original anti8 projection.

The exact catalog is manually reviewed separately. No implicit native input,
full compact marking, or original invariant-class algebraization is claimed.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
import json,sys,argparse
D=Path(__file__).resolve().parent
def need(ok,msg):
 if not ok:raise ValueError(msg)
def rational(x):
 need(type(x)in(int,str),'Exact integer or rational string required')
 need(len(str(x))<=64,'Rational input too long')
 try:q=Q(x)
 except (ValueError,ZeroDivisionError):raise ValueError('Malformed rational')
 need(abs(q.numerator)<=10**12 and q.denominator<=10**12,'Rational bound10^12 exceeded')
 return q
def mv(A,x):return [sum(Q(v)*y for v,y in zip(row,x))for row in A]
def check(req):
 need(type(req)is dict and set(req)=={'schema','original16','embedding'},'Exact request fields required')
 need(req['schema']=='Theory406OriginalAntiDivisorRequest-v1','Wrong request schema')
 need(req['embedding']=='explicit-complex-conic-catalog','Exact complex coefficient embedding required; old joint Hensel labels are not supplied')
 need(type(req['original16'])is list and len(req['original16'])==16,'Exactly16 original coefficients required')
 x=list(map(rational,req['original16']))
 refs=json.loads((D/'conic-service-dependencies-v1.json').read_text())
 data_ref=refs['catalog'];raw=(D/data_ref['filename']).read_bytes()
 need(len(raw)==data_ref['bytes']and sha256(raw).hexdigest()==data_ref['sha256'],'Changed exact catalog')
 data=json.loads(raw);a=mv(data['coordinate_map_8_by16'],x);projected=mv(data['anti_projector_16_by16'],x)
 coeff=mv(data['integral_cycle_right_inverse_96_by8'],a);residual=[v-w for v,w in zip(x,projected)]
 actual=[sum(q*Q(curve['original16'][j])for q,curve in zip(coeff,data['curves']))for j in range(16)]
 need(actual==projected,'Exact original class reconstruction failed')
 cycles=[]
 for q,curve in zip(coeff,data['curves']):
  if not q:continue
  cycles.append(dict(coefficient=str(q),catalog_index=curve['index'],ideal_generators=curve['ideal_generators'],field=curve['field'],coordinates=curve['coordinates'],projective_weights=curve['projective_weights'],dimension=1,multiplicity=1,saturated=True))
 correction=-sum(coeff)
 if correction:cycles.append(dict(coefficient=str(correction),ideal_generators=['z'],ambient='V²+u⁶-t*z*(t²-z²)*(t²-4z²)',dimension=1,multiplicity=1,components='Two reduced boundary curves; both retained',field='Q',saturated=True))
 return dict(schema='Theory406OriginalAntiDivisorResponse-v1',status='PASS',automatic_promotions=0,
  receiver='Fixed rho18 surface S and literal Theory396 original16 marking',input_original16=list(map(str,x)),anti_coordinates=list(map(str,a)),constructed_original16=list(map(str,projected)),remaining_original16=list(map(str,residual)),
  complete_requested_class=not any(residual),exact_class_residual_zero=actual==projected,cycles=cycles,
  class_identity='Sum signed curve classes equals the exact anti8 projection of the supplied original16 vector. Each catalog curve represents R-h; the displayed hyperplane correction is retained.',
  integral_on_integral_anti_input=not any(residual)and all(v.denominator==1 for v in x)and all(q.denominator==1 for q in coeff),
  native_composable=False,full_compact134=False,old_joint_Hensel_embedding=False,
  remaining='Invariant original component is reported, not silently algebraized. Named old eight branch alignment, invariant NS columns, compact gluing and full134 remain.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
 try:
  raw=Path(args.input).read_bytes();need(len(raw)<=16384,'Input byte bound exceeded')
  def pairs(v):
   out={}
   for k,x in v:need(k not in out,'Duplicate input field');out[k]=x
   return out
  req=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))
  print(json.dumps(check(req),indent=2))
 except (ValueError,TypeError,KeyError)as e:
  print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)),file=sys.stderr);sys.exit(2)

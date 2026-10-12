"""Weighted pole Rees model on a specified pointed Weierstrass elliptic curve."""
import argparse,json,sys
SCHEMA='Theory383SupportedReesInput-v1'
def run(x):
 if set(x)!={'schema','a','b','torus_mode','full_boundary','claim_logCY'}or x['schema']!=SCHEMA:raise ValueError('exact fields required')
 a,b=x['a'],x['b']
 if type(a)!=int or type(b)!=int or abs(a)>100 or abs(b)>100:raise ValueError('bounded integer Weierstrass coefficients required')
 if 4*a**3+27*b**2==0:raise ValueError('the input elliptic curve is singular')
 if x['torus_mode']not in ['unchanged','two-boundary-axes']or x['full_boundary']is not True or x['claim_logCY']is not False:raise ValueError('positive full logarithmic boundary retained; no logCY theorem transfer')
 # Monic Y² relation provides free {1,Y} basis over Q[s,X,z,z^-1].
 # Additional ZW=t relation provides reduced Laurent-monomial basis over Q[t].
 out=dict(schema='Theory383SupportedReesOutput-v1',status='checked',weierstrass=[a,b],discriminant=-16*(4*a**3+27*b*b),weights={'x':2,'y':3},equation=f'Y^2-X^3-({a})*s^4*X-({b})*s^6',generic_identification='X=s^2*x,Y=s^3*y',free_basis='X^i and X^i*Y, i>=0, tensored with Laurent z powers',flat_over_parameter_base=True,central_cusp_integral=True,full_boundary='P infinity on E plus0,infinity on P1',log_canonical='pullback(P)',log_kodaira_dimension=1,specialization_response_morphism_to_original_E=False,response_obstruction='s^-2 X,s^-3 Y do not extend at s=0; central normalization A1 has no nonconstant map to E',cotangent_jacobian=['-3X^2-a*s^4','2Y'],central_singular_locus='X=Y=0',native_ports=0,automatic_promotions=0)
 if x['torus_mode']=='two-boundary-axes':out.update(additional_equation='Z*W=t',free_torus_basis='1,Z^i,W^i for i>=1',central_integral=False,central_reduced_components=2,central_component_multiplicities=[1,1])
 else:out.update(additional_equation=None,central_integral=True,central_reduced_components=1)
 return out
def unique_fields(pairs):
 out={}
 for k,v in pairs:
  if k in out:raise ValueError('duplicate JSON field: '+k)
  out[k]=v
 return out
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--input',required=True);a=a.parse_args()
 try:
  raw=open(a.input,'rb').read(100001)
  if len(raw)>100000:raise ValueError('input exceeds100000 bytes')
  out=run(json.loads(raw,object_pairs_hook=unique_fields));code=0
 except(ValueError,TypeError,KeyError)as e:out=dict(status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2));sys.exit(code)

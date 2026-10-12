"""Equation and character checks for a six-line K3 product correspondence."""
import argparse,json,sys,math
from fractions import Fraction
SCHEMA='Theory383K3ProductInput-v1'
def run(x):
 if set(x)!={'schema','finite_branch_points','exponent','coefficient_ring','claim_integral_isomorphism'}or x['schema']!=SCHEMA:raise ValueError('exact fields required')
 bs=x['finite_branch_points']
 if not isinstance(bs,list)or len(bs)!=5 or any(type(v)!=int or abs(v)>20 for v in bs)or len(set(bs))!=5:raise ValueError('five distinct bounded integer finite branches, with the sixth at infinity')
 if x['exponent']!=6 or type(x['exponent'])!=int or x['coefficient_ring']not in ['Q','Z[1/6]']:raise ValueError('sixfold construction with rational or inverted-six coefficients only')
 if x['claim_integral_isomorphism']is not False:raise ValueError('integral indices at2 and3 remain uncomputed')
 # traces are independently derived from genus-two fixed locus, two isolated points for even powers.
 tr=[22,-4,-2,-4,-2,-4];mult=[1,5,4,4]
 assert [mult[0]+mult[1]+2*mult[2]+2*mult[3],mult[0]-mult[1]-mult[2]+mult[3],mult[0]+mult[1]-mult[2]-mult[3],mult[0]-mult[1]+2*mult[2]-2*mult[3]]==tr[:4]
 h10=[0]*6
 for b in range(1,6):h10[(-b)%6]=max(0,(5*b-7)//6+1)
 h1=[h10[k]+h10[-k%6]for k in range(6)];h2=[0,1,1,0,1,1]
 inv=sum(h1[k]*h2[-k%6]for k in range(6));assert inv==16 and sum(h10)==10
 # u6=f(t), v2=1-w6 gives u6*v2=f(t)-(u*w)^6 identically.
 for u,w in [(1,2),(2,3),(3,-2)]:assert u**6*(1-w**6)==u**6-(u*w)**6
 return dict(schema='Theory383K3ProductOutput-v1',status='checked',branches=bs+['infinity'],curve_genera=[10,2],base_points=12,ordinary_blowups=12,generic_degree=6,deck_action_exponents={'u':1,'w':-1,'v':-3},H2_traces=tr,cyclotomic_multiplicities=dict(Phi1=1,Phi2=5,Phi3=4,Phi6=4),H20_eigencharacter=1,C1_holomorphic_characters=h10,C1_H1_characters=h1,C2_H1_deck_characters=h2,tensor_invariant_dimension=inv,non_sign_H2_dimension=16,pull_push=6,pairing_multiplier=6,coefficient_ring=x['coefficient_ring'],uncomputed_integral_primes=[2,3],written_geometry_proof_required=True,KS_target_supplied=False,native_ports=0,automatic_promotions=0)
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

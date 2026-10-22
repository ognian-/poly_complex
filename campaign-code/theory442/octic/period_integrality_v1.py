"""Supplied-target integrality in the proved rank37 octic sector.
Python standard library only. This consumes normalized geometric period data;
it does not infer integrality from a Gram matrix or certify another receiver.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import lcm
import argparse,json,re,hashlib,sys
P=Path(__file__).resolve().parent;S=P/'supplement'
RECEIVER='signed-Fermat-octic-fourfold:rank37-hyperplane-plus-residual'
ORIENTATION='source-standard-Omega;zeta8=exp(2pi*i/8);c=zeta8*positive-fourth-root2'
COMPLEMENT='degree-one-plane:x2=x0,x5=x3,x4=zeta16*x1'
SCHEMA='Theory442OcticPeriodIntegralityInput-v1'
def strict_object(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate JSON field '+k)
  d[k]=v
 return d
def parse(s):
 if not isinstance(s,str)or len(s)>64 or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',s):raise ValueError('canonical rational strings of at most64 characters required')
 q=Q(s)
 if str(q)!=s:raise ValueError('noncanonical rational')
 return q
def mat(a):return [[Q(x)for x in row]for row in a]
def rowmul(v,A):return [sum(x*r[j]for x,r in zip(v,A))for j in range(len(A[0]))]
def check(req):
 expected={'schema','receiver','orientation','projective_complement','hyperplane_coefficient','residual_basis_coefficients'}
 if not isinstance(req,dict)or set(req)!=expected:raise ValueError('strict request fields required')
 if req['schema']!=SCHEMA or req['receiver']!=RECEIVER:raise ValueError('wrong schema or geometric sector')
 if req['orientation']!=ORIENTATION:raise ValueError('wrong period embedding or orientation')
 if req['projective_complement']!=COMPLEMENT:raise ValueError('actual projective complement required')
 coeff=req['residual_basis_coefficients']
 if not isinstance(coeff,list)or len(coeff)!=36:raise ValueError('exactly 36 basis coefficients required')
 a=list(map(parse,coeff));h=parse(req['hyperplane_coefficient'])
 pins=json.loads((P/'period-data-pins-v1.json').read_text());data={}
 for pin in pins:
  raw=(P/pin['path']).read_bytes()
  if len(raw)!=pin['bytes']or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('changed pinned period certificate')
  data[Path(pin['path']).name]=json.loads(raw)
 f=data['full-pham-output-v2.json'];old=data['orbit-lattice-output-v1.json'];top=data['rank37-corollary-v1.json']
 B=mat(f['integral_basis_Pham_period_matrix']);U=mat(f['integral_dual_cycles_in_Pham_plus_plane']);M=[[Q(0)]*128+[Q(1)]]+[r+[Q(0)]for r in B]
 D=mat(top['explicit_dual_cycles_in_Pham_plus_plane'])
 # The actual topological unit dual is checked, rather than trusting its status.
 if any(sum(x*y for x,y in zip(row,col))!=int(i==j)for i,row in enumerate(M)for j,col in enumerate(D)):raise ValueError('unit dual certificate failed')
 periods=rowmul(a,B)+[h];integral=all(x.denominator==1 for x in periods)
 if integral!=all(q.denominator==1 for q in [h]+a):raise ValueError('period/basis comparison inconsistent')
 N=lcm(*(q.denominator for q in [h]+a));sep=None
 for j,q in enumerate(periods):
  if q.denominator!=1:
   sep={'cycle_type':'degree-one-plane'if j==128 else 'integral-Pham-translate','period':str(q),'column':j}
   if j<128:sep['phase']=f['Pham_phases'][j]
   break
 orbit=rowmul(a,mat(old['Aoki']['integral_basis_in_orbit_generators']))
 terms=[{'phase':old['Aoki']['phases'][j],'coefficient':str(N*q)}for j,q in enumerate(orbit)if q]
 hcycle=N*(h-2*sum(orbit))
 assert hcycle.denominator==1 and all(Q(t['coefficient']).denominator==1 for t in terms)
 G=mat(old['Aoki']['Gram']);internal=rowmul(a,G)
 return {'schema':'Theory442OcticPeriodIntegralityOutput-v1','status':'checked','receiver':RECEIVER,'integral':integral,'least_positive_integral_multiplier':N,'all_affine_periods_integral':all(q.denominator==1 for q in periods[:-1]),'projective_plane_period':str(h),'separating_integral_cycle':sep,'all_pairings_with_residual_algebraic_basis_integral':all(q.denominator==1 for q in internal),'multiple_cycle_recipe':{'class_multiple':N,'actual_residual_translates':terms,'hyperplane_square_coefficient':str(hcycle)},'authority':'separately callable exact checker in the proved rank37 sector; written geometric normalization and dual construction required','automatic_promotions':0,'native_constructor':False}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
 try:
  raw=Path(args.input).read_bytes()
  if len(raw)>16384:raise ValueError('request exceeds 16384 bytes')
  req=json.loads(raw,object_pairs_hook=strict_object,parse_constant=lambda s:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
  out=check(req)
 except (ValueError,TypeError,KeyError,OSError,AssertionError)as exc:
  print(json.dumps({'schema':'Theory442OcticPeriodIntegralityOutput-v1','status':'guard-rejected','error':str(exc),'automatic_promotions':0}));sys.exit(2)
 print(json.dumps(out,indent=2))

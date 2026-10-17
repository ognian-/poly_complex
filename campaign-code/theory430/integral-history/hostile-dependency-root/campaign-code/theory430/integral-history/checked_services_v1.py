"""Strict separately callable original receiver constructors; no atlas mutation."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations,permutations
from hashlib import sha256
import json,sys
D=Path(__file__).resolve().parent;R=D.parents[2]
PIN_SHA='afe0c08664ed33d8a70455561dbd77102e8993a1b3ee7b557dbbaff2f91b4706'
def verify():
 raw=(D/'service-pins-v1.json').read_bytes()
 if sha256(raw).hexdigest()!=PIN_SHA:raise ValueError('dependency manifest changed')
 for p in json.loads(raw)['pins']:
  b=(R/p['path']).read_bytes()
  if len(b)!=p['bytes']or sha256(b).hexdigest()!=p['sha256']:raise ValueError('changed dependency '+p['path'])
def q(x):
 if type(x)is not str or len(x)>80:raise ValueError('bounded rational string')
 z=Q(x)
 if max(abs(z.numerator).bit_length(),z.denominator.bit_length())>128:raise ValueError('rational128bit bound')
 return z
def det(M):
 n=len(M);return sum((-1)**sum(p[i]>p[j]for i in range(n)for j in range(i+1,n))*__import__('functools').reduce(lambda a,b:a*b,(M[i][p[i]]for i in range(n)),Q(1))for p in permutations(range(n)))
def execute(z):
 if type(z)is not dict or set(z)!={'schema','operation','receiver','input','claim'}or z['schema']!='Theory430IntegralServiceRequest-v1'or z['claim']!='scoped-checked-instance':raise ValueError('exact schema/claim')
 op=z['operation'];x=z['input'];out={}
 if op=='cm3-marked-top-transport':
  if z['receiver']!='original-punctured-CM3-H3-84'or type(x)is not dict or set(x)!={'homology84'}:raise ValueError('CM3 receiver/input')
  v=x['homology84']
  if type(v)is not list or len(v)!=84 or any(type(a)is not int or abs(a)>10**6 for a in v):raise ValueError('bounded integral84mark')
  dat=json.load(open(D/'cm3-marked-transport-output-v1.json'));M=[[int(a)for a in row]for row in dat['full84_matrix']];out=dict(transformed84=[sum(a*b for a,b in zip(row,v))for row in M],real_and_residue_orientation=-1,integral_map=True,root_CM3_carrier_dependency_retained=True,original_Work2_metric_identity=False,target_basis="F_T target T+A[3]; root F_0 uses exactly tau_-T pushforward of these cycles, puncture labelj atj/3; no other zero-puncture basis identification")
 elif op=='whitney-radial-residue':
  if z['receiver']!='original-punctured-cubical-U'or type(x)is not dict or set(x)!={'cube','cochain324','cone_axis','cone_side','local_point'}:raise ValueError('Whitney receiver/input')
  cube=x['cube'];m=x['cone_axis'];eps=x['cone_side'];co=x['cochain324'];loc=x['local_point']
  if type(cube)is not int or not 0<=cube<81 or type(m)is not int or not 0<=m<4 or type(eps)is not int or eps not in[0,1]:raise ValueError('literal cube/cone')
  if type(co)is not list or len(co)!=324 or any(type(a)is not int or abs(a)>10**6 for a in co):raise ValueError('bounded cochain324')
  if type(loc)is not list or len(loc)!=4:raise ValueError('four rational local coordinates')
  v=list(map(q,loc));tm=v[m]-Q(1,2)
  if any(a<0 or a>1 for a in v)or(2*eps-1)*tm<=0 or any(abs(a-Q(1,2))>abs(tm)for a in v):raise ValueError('excluded puncture or wrong radial cone')
  vertex=[];tmp=cube
  for i in range(4):vertex.insert(0,tmp%3);tmp//=3
  def address(v,missing):return 4*sum(v[i]*3**(3-i)for i in range(4))+(3-missing)
  ff=[]
  for i in range(4):
   up=vertex[:];up[i]=(up[i]+1)%3;ff.append((co[address(vertex,i)],co[address(up,i)]))
  coeff=ff[m][eps];sg=2*eps-1;den=2*v[m]-1;lam=Q(sg)/den;others=[i for i in range(4)if i!=m];J=[[lam*int(i==j)-Q(2*sg)*(v[i]-Q(1,2))/den**2*int(j==m)for j in range(4)]for i in others]
  forms={','.join(map(str,aa)):str(coeff*det([[J[i][j]for j in aa]for i in range(3)]))for aa in combinations(range(4),3)}
  out=dict(rational3form_coefficients=forms,localization_residue=sum((-1)**i*(b-a)for i,(a,b)in enumerate(ff)),closed_on_cone=True,regularity='compatible piecewise rational form; noHodgefiltration assertion',cellular_integration_recovers_face_coefficient=coeff)
 elif op=='twisted-sq2-defect':
  if z['receiver']!='original-puncture-module-mod2'or type(x)is not dict or set(x)!={'cochain3'}:raise ValueError('twisted coefficient receiver/input')
  from twisted_cupi_core_v1 import delta,cupi,add,clean
  co=x['cochain3'];a={}
  if type(co)is not list or len(co)>35:raise ValueError('at most35ordered3faces')
  for r in co:
   if type(r)is not dict or set(r)!={'face','labels'}:raise ValueError('face row')
   f=r['face'];ll=r['labels']
   if type(f)is not list or len(f)!=4 or any(type(v)is not int or not 0<=v<=6 for v in f)or f!=sorted(set(f))or tuple(f)in a:raise ValueError('distinct ordered simplex face')
   if type(ll)is not list or len(ll)>16:raise ValueError('finite coefficient support')
   ss=[]
   for la in ll:
    if type(la)is not list or len(la)!=5 or any(type(v)is not int for v in la)or not 0<=la[0]<81 or any(abs(v)>100 for v in la[1:]):raise ValueError('actual puncture/deck label')
    ss.append(tuple(la))
   if len(ss)!=len(set(ss)):raise ValueError('distinct labels modulo2')
   a[tuple(f)]=frozenset(ss)
  k=delta(3,a);b=add(cupi(3,a,3,a,1),cupi(3,a,4,k,2));lhs=clean(delta(5,b));rhs=clean(cupi(4,k,4,k,2));assert lhs==rhs
  out=dict(defect=[dict(face=list(f),labels=[list(v)for v in sorted(ss)])for f,ss in lhs.items()],candidate_closed=not lhs,global_Postnikov_model_supplied=False,actual_coefficient_module=True,identity='delta(c cup1 c+c cup2 delta c)=delta c cup2 delta c')
 elif op=='initialized-joint-machine':
  if z['receiver']!='original411-joint-finite-machine':raise ValueError('initialized joint receiver')
  from joint_machine_v1 import execute as joint
  out=joint(x)
 else:raise ValueError('unknown operation')
 return dict(schema='Theory430IntegralServiceResponse-v1',status='PASS',operation=op,receiver=z['receiver'],result=out,native_Source_composition=False,physical_clock=False,root_adjudicated=False,automatic_promotions=0)
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate JSON key')
  d[k]=v
 return d
def main():
 try:
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>32768:raise ValueError('request bound32768')
  z=json.loads(raw,object_pairs_hook=unique,parse_constant=lambda v:(_ for _ in()).throw(ValueError('nonfinite JSON')));verify();out=execute(z);verify()
  if Path(sys.argv[1]).read_bytes()!=raw:raise ValueError('request changed during execution')
 except Exception as e:
  print(json.dumps(dict(schema='Theory430IntegralServiceResponse-v1',status='GUARD_REJECTED',error=str(e),automatic_promotions=0)));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())

"""Strict receiver-bound standalone Theory429 integral/history calculations."""
from pathlib import Path
from hashlib import sha256
import json,sys
from sage.all import *
D=Path(__file__).resolve().parent;R=D.parents[2]
PIN_SHA='d60a8afbb37ad3e3d99e1e61b261766dd61c298b60662eb0c3dcbd0558abd86a'
def verify():
 raw=(D/'service-pins-v1.json').read_bytes()
 if sha256(raw).hexdigest()!=PIN_SHA:raise ValueError('changed dependency manifest')
 for p in json.loads(raw)['pins']:
  raw=(R/p['path']).read_bytes()
  if len(raw)!=p['bytes']or sha256(raw).hexdigest()!=p['sha256']:raise ValueError('changed dependency '+p['path'])
def label(x):
 if type(x)is not list or len(x)!=5 or any(type(z)is not int for z in x)or not 0<=x[0]<81 or any(abs(z)>100 for z in x[1:]):raise ValueError('bounded actual universal-cover puncture label')
 return tuple(x)
def execute(q):
 if type(q)is not dict or set(q)!={'schema','receiver','operation','input','claim'}or q['schema']!='Theory429IntegralServiceRequest-v1'or q['claim']!='scoped-checked-instance':raise ValueError('exact schema claim')
 op=q['operation'];x=q['input'];out={}
 if op=='q8-integral-section':
  if q['receiver']!='original-H3-84-affine-Q8'or type(x)is not dict or set(x)!={'choices'}:raise ValueError('q8 receiver/input')
  c=x['choices']
  if type(c)is not list or len(c)!=10 or any(type(z)is not int or not 0<=z<8 for z in c):raise ValueError('ten retained orbit choices')
  p=json.load(open(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'));a=json.load(open(D/'q8-splitting-output-v1.json'));K=zero_matrix(ZZ,80,4)
  for orb,z in zip(a['orbits'],c):
   rep=orb[z]
   for row in p['rows']:
    j=row['puncture_permutation'][rep];K[j-1]=matrix(ZZ,row['residue_extension']).row(j-1)*matrix(ZZ,row['compact']).inverse()
  for row in p['rows']:
   F=matrix(ZZ,row['full84']);assert matrix(ZZ,row['residue_extension'])+F[4:,4:]*K==K*matrix(ZZ,row['compact'])
  out=dict(section_shear=[list(map(int,r))for r in K],all_eight_squares=True,unimodular=True,mixed_Hodge_splitting_claimed=False)
 elif op=='actual-boundary-density':
  if q['receiver']!='original-P2-Q2-boundary'or type(x)is not dict or set(x)!={'word','point'}:raise ValueError('boundary receiver/input')
  w=x['word'];v=x['point']
  if type(w)is not str or not 1<=len(w)<=8 or any(z not in'ghlGHL'for z in w)or type(v)is not list or len(v)!=3 or any(type(z)is not int or abs(z)>64 for z in v)or not any(v):raise ValueError('bounded actual word/projective point')
  gs={'g':diagonal_matrix(QQ,[2,1,1]),'h':matrix(QQ,[[1,1,0],[0,1,0],[0,0,1]]),'l':matrix(QQ,[[1,0,0],[1,1,0],[0,0,1]])};gs.update({k.upper():z.inverse()for k,z in list(gs.items())});A=identity_matrix(QQ,3)
  for z in w:A=A*gs[z]
  v=vector(QQ,v);v*=QQ(2)**(-min(z.valuation(2)for z in v if z));z=A.inverse()*v;k=min(t.valuation(2)for t in z if t);rho=QQ(2)**(-A.inverse().det().valuation(2)+3*k)
  out=dict(density=str(rho),word_matrix=[list(map(str,r))for r in A],same_reference_invariant=bool(rho==1),global_invariance_not_inferred_from_single_point=True,physical_clock_identified=False)
 elif op=='retained-history-pair-prefix':
  if q['receiver']!='initialized411-two-history-couplings'or type(x)is not dict or set(x)!={'case','bits'}or type(x['case'])is not int or x['case']not in[0,1]or type(x['bits'])is not str or len(x['bits'])>64 or any(z not in'01'for z in x['bits']):raise ValueError('history receiver/case/finitebits')
  row=json.load(open(D/'coupling-chain-output-v1.json'))['rows'][x['case']];law=row['coupling'];cdf=[];s=QQ(0)
  for i,j,v in law:cdf.append(((i,j),s,s+QQ(v)));s+=QQ(v)
  assert s==1;prefix=0;ans=None;b=0
  for b,bit in enumerate(x['bits'],1):
   prefix=2*prefix+int(bit);lo=QQ(prefix)/2**b;hi=QQ(prefix+1)/2**b;hits=[ij for ij,a,z in cdf if a<=lo and hi<=z]
   if hits:ans=hits[0];break
  out=dict(decision='ACCEPT'if ans else'REFINE',pair=ans,consumed_bits=b,TV=row['TV'],joint_atoms=len(law),refine_probability_upper_bound=str(min(QQ(1),QQ(len(law)-1)/2**b)),both_registers_retained=True,physical_clock_identified=False,native_combined_machine=False)
 elif op=='original-pi5-action':
  if q['receiver']!='original-U-universal-cover-pi5'or type(x)is not dict or set(x)!={'group','torsion','pairs'}or type(x['group'])is not int or not 0<=x['group']<8:raise ValueError('pi5 receiver/group')
  if type(x['torsion'])is not list or type(x['pairs'])is not list or len(x['torsion'])+len(x['pairs'])>32:raise ValueError('finite support cap')
  r=json.load(open(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'))['rows'][x['group']]
  def act(t):return(r['puncture_permutation'][t[0]],*(sum(r['linear'][i][k]*t[k+1]for k in range(4))+r['deck_seams'][t[0]][i]for i in range(4)))
  tors=set();pairs={}
  for t in x['torsion']:
   z=act(label(t));tors.symmetric_difference_update([z])
  for entry in x['pairs']:
   if type(entry)is not list or len(entry)!=3 or type(entry[2])is not int or not 0<abs(entry[2])<=10**6:raise ValueError('signed integral pair coefficient')
   a,b=act(label(entry[0])),act(label(entry[1]));n=entry[2]
   if a==b:raise ValueError('mixed pair must have distinct spheres')
   if a>b:a,b,n=b,a,-n
   pairs[a,b]=pairs.get((a,b),0)+n
  out=dict(torsion=[list(z)for z in sorted(tors)],pairs=[[list(a),list(b),n]for(a,b),n in sorted(pairs.items())if n],global_twisted_k5_supplied=False)
 else:raise ValueError('unknown operation')
 return dict(schema='Theory429IntegralServiceResponse-v1',status='PASS',receiver=q['receiver'],operation=op,result=out,native_composable=False,automatic_promotions=0)
def pairs(items):
 d={}
 for k,v in items:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
if __name__=='__main__':
 try:
  verify();raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>16384:raise ValueError('request size cap')
  q=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite')));out=execute(q);verify()
 except(Exception)as e:out=dict(schema='Theory429IntegralServiceResponse-v1',status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(out,default=int))

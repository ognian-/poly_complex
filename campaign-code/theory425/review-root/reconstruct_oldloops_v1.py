"""Independent direct-six-turn lift with analytic root charts and exact crossings.
No author continuation functions or coordinate code are imported.
"""
from sage.all import *
from pathlib import Path
import itertools,json,time
D=Path(__file__).resolve().parent
REPO=D.parents[2]
C=ComplexIntervalField(224);R=C.real_field();A=QQbar;I=A.gen();ci=C.gen()
base=A(4)+5*I
bs=[A(0),I,-I,3*I,-3*I]+(polygen(QQ)**4+6*polygen(QQ)**2-3).roots(A,multiplicities=False)
bs.sort(key=lambda b:AA((b-base).imag()/(b-base).real()))
labels=list(itertools.product(range(2),range(2),range(3),range(3)))
ZETA=A.zeta(3)
counts={'accepted_chart_steps':0,'max_depth':0}
def overlap(a,b):return a.real().overlaps(b.real()) and a.imag().overlaps(b.imag())
def roots_exact(z,n):
 r=(polygen(A)**n-z).roots(multiplicities=False)
 return sorted(r,key=lambda x:(AA(x.real()),AA(x.imag())))
def rad(v,w):
 t=((v*v+1)*w-8*v)/(16*v)
 return [(t+1)/v,1/t,(2*t+1)/t]
def f(v):return (v*v+1)*(v*v+9)
wbase=roots_exact(f(base),2)
refexact=[[w]+[roots_exact(x,n)[0] for x,n in zip(rad(base,w),[2,3,3])] for w in wbase]
refs=[[C(x) for x in z] for z in refexact]
def chart(root0,z0,za,z1,n):
 # Select a single log chart for the full radicand path box, then match the
 # initial exact branch. Endpoint and arc derive from the same chart.
 rot=None
 for u in [A(1),I,A(-1),-I]:
  if (C(u)*za).real().lower()>0:rot=u;break
 if rot is None:raise ArithmeticError('no common log chart')
 us=(polygen(A)**n-1/rot).roots(multiplicities=False)
 def candidates(z):return [((C(rot)*z).log()/n).exp()*C(u) for u in us]
 starts=candidates(z0);match=[j for j,x in enumerate(starts) if overlap(x,root0)]
 if len(match)!=1:raise ArithmeticError('ambiguous initial branch')
 j=match[0]
 return candidates(z1)[j],candidates(za)[j]
def advance(state,fun,a,b,depth=0):
 try:
  v0,va,v1=[fun(t) for t in [R(a),R(a,b),R(b)]]
  w,wa=chart(state[0],f(v0),f(va),f(v1),2)
  z0,za,z1=rad(v0,state[0]),rad(va,wa),rad(v1,w)
  result=[w]+[chart(old,a0,aa,a1,n)[0] for old,a0,aa,a1,n in zip(state[1:],z0,za,z1,[2,3,3])]
  counts['accepted_chart_steps']+=1;counts['max_depth']=max(counts['max_depth'],depth)
  return result
 except (ArithmeticError,ValueError,ZeroDivisionError):
  assert depth<28,(a,b,depth)
  m=(a+b)/2
  return advance(advance(state,fun,a,m,depth+1),fun,m,b,depth+1)
def move(state,start,end):
 return advance(state,lambda q:start+(end-start)*q,QQ(0),QQ(1))
def shifts(state,h,s,p):return [state[0],(-1)**h*state[1],C(ZETA**s)*state[2],C(ZETA**p)*state[3]]
data=json.load(open(REPO/'campaign-code/theory424/root/ns-ribbon-homology-output-v2.json'))
H=matrix(ZZ,98,324,{(i,j):x for i,j,x in data['integral_basis_sparse']});J=matrix(ZZ,data['basis_intersection'])
d2=matrix(ZZ,324,36,{(i,j):x for i,j,x in data['d2_sparse']})
author=json.load(open(REPO/'campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json'))
rows=[];records=[];starttime=time.time()
for name,center,radius in [('A',A(0),QQ(2)),('B',2*I,QQ(5)/4)]:
 crossings=[]
 for bi,b in enumerate(bs):
  d=b-base;a=base-center;q=polygen(AA)
  poly=AA(d*d.conjugate())*q*q+2*AA((a*d.conjugate()).real())*q+AA(a*a.conjugate())-radius**2
  assert poly(0)!=0 and poly(1)!=0
  for u,mult in poly.roots():
   if 0<u<1:
    assert mult==1
    v=base+A(u)*d;tan=I*(v-center)
    det=AA(tan.real()*d.imag()-tan.imag()*d.real());assert det!=0
    theta=C((v-center)/radius).argument()
    if theta.upper()<0:theta+=2*R.pi()
    assert theta.lower()>0 and theta.upper()<(2*R.pi()).lower()
    stems=[move(r,C(base),C(v)) for r in refs]
    crossings.append(dict(bi=bi,u=u,v=v,theta=theta,sign=1 if det>0 else -1,stems=stems))
 crossings.sort(key=lambda x:x['theta'].center())
 assert all(crossings[j]['theta'].upper()<crossings[j+1]['theta'].lower() for j in range(len(crossings)-1))
 v0=C(center+radius)
 if name=='A':w0=3*v0*(1+1/v0**2).sqrt()*(1+v0**2/9).sqrt()
 else:
  rr=C(radius);w0=ci*R(15).sqrt()*rr*(1+1/rr**2).sqrt()*(1+rr/(3*ci)).sqrt()*(1+rr/(5*ci)).sqrt()
 state=[w0]+[(x.log()/n).exp() for x,n in zip(rad(v0,w0),[2,3,3])];initial=list(state)
 pair=zero_matrix(ZZ,3,324);matches=[];last=R(0)
 for turn in range(6):
  for item in crossings:
   angle=item['theta']+turn*2*R.pi()
   fun=lambda q:C(center)+C(radius)*(ci*(last+(angle-last)*q)).exp()
   state=advance(state,fun,QQ(0),QQ(1))
   for pshift in range(3):
    expected=shifts(state,0,0,pshift);found=[]
    for j,(wi,hh,ss,pp) in enumerate(labels):
     got=shifts(item['stems'][wi],hh,ss,pp)
     if all(overlap(x,y) for x,y in zip(expected,got)):found.append(j)
    assert len(found)==1,(name,turn,item['bi'],pshift,found)
    pair[pshift,36*item['bi']+found[0]]+=item['sign']
    matches.append([turn,item['bi'],str(item['u']),pshift,found[0],item['sign']])
   last=angle
 end=12*R.pi();fun=lambda q:C(center)+C(radius)*(ci*(last+(end-last)*q)).exp()
 state=advance(state,fun,QQ(0),QQ(1))
 assert all(overlap(x,y) for x,y in zip(state,initial))
 assert pair*d2==0
 pairing=pair*H.T;M=pairing*J.inverse();assert all(x in ZZ for x in M.list());M=matrix(ZZ,M)
 expected=author['components'][len(records)]
 assert pair==matrix(ZZ,expected['edge_pairings'])
 assert M==matrix(ZZ,expected['coordinates'])
 rows.extend(M.rows());records.append(dict(loop=name,exact_crossing_count=len(crossings),all_sheet_matches=matches,positive_complex_signs_match=True,face_annihilation=True,direct_six_turn_closure=True))
 print(name,'all crossings independently matched',len(crossings),flush=True)
M=matrix(ZZ,rows);S=M.row_module().saturation().basis_matrix();P=S*J*S.T
relations=M.left_kernel().basis_matrix();smith=[int(abs(x)) for x in M.smith_form(transformation=False).diagonal() if x]
Diff=matrix(ZZ,[M[1]-M[0],M[2]-M[0],M[4]-M[3],M[5]-M[3]])
Rad=P.left_kernel().basis_matrix()*S
idx=abs(Rad.solve_left(Diff).det())
# The only nontrivial mod2 dependence supplies the missing saturation class.
k2=M.change_ring(GF(2)).left_kernel().basis_matrix();assert k2.nrows()==1
half=[int(x) for x in k2[0]];halfcoord=vector(QQ,half)*M/2;assert all(x in ZZ for x in halfcoord)
assert M.rank()==6 and smith==[1,1,1,1,1,2] and Diff.rank()==4 and idx==1
assert Diff*J*M.T==0
out=dict(schema='Theory425IndependentOldSixReview-v1',status='PASS',precision_bits=224,algorithm='Exact algebraic crossings; independent common-log-chart continuation through all six turns, without deck-shift extrapolation; dual integral recovery.',input_basis='Frozen Theory424 integral98; not reproved',records=records,rank=int(M.rank()),smith=smith,integral_relations=relations.rows(),saturated_pairing_smith=[int(abs(x)) for x in P.smith_form(transformation=False).diagonal() if x],difference_radical_index=int(idx),mod2_dependence=half,halfcombo_coordinates=list(halfcoord),counts=counts,seconds=time.time()-starttime,automatic_promotions=0,chain_homotopy_certificate=False)
(D/'old-six-independent-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('PASS',smith,'halfcombo',half,'seconds',out['seconds'],flush=True)

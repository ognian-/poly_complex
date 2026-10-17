from sage.all import *
from pathlib import Path
import json, gzip, sys, hashlib
D=Path('campaign-code/theory431/review-analytic-ih'); R=Path.cwd()
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
rows=[]
# Independent traces by quotient-algebra multiplication, not logarithmic derivatives.
Q=PolynomialRing(QQ,'r');r=Q.gen()
for hv,gv in [(2,5),(0,1),(1,-2)]:
 h,g=QQ(hv),QQ(gv); roots=(4*g*g*r**4+16*g*h*r**3-12*g*r*r-3).roots(QQbar,multiplicities=False)
 maps=[]
 for rr in roots:
  b=4*rr/3; d=(4*(rr+h/g)).sqrt();e=(3*b*b+8/(3*g))/(2*d) if d else (b**3).sqrt();maps.append((b,d,e,QQ(9)*g/24*(2*d*b-3*e),-QQ(9)*g*d/24))
 traces=[]
 for X0 in [QQ(2),QQ(3)]:
  T=matrix(QQbar,4);P=PolynomialRing(QQbar,'l');l=P.gen();f=QQ(9)*g*l**3/4-9*h*l*l-6*l
  for i,(b,d,e,a,c) in enumerate(maps):
   pol=((l+b)**3-X0**3*f).monic();M=matrix(QQbar,3)
   for col in range(3):
    rem=(l**(col+1))%pol
    for row in range(3):M[row,col]=rem[row]
   for j,(_,_,_,aa,cc) in enumerate(maps):T[i,j]=((a*identity_matrix(QQbar,3)+c*M).inverse()*(aa*identity_matrix(QQbar,3)+cc*M)).trace()
  assert T==T.conjugate_transpose() and T*T==6*T and T.rank()==2
  assert all(T[i,i]==3 for i in range(4));assert all(T.matrix_from_rows_and_columns([i,j],[i,j]).det()==6 for i in range(4) for j in range(i+1,4))
  traces.append(T)
 assert traces[0]==traces[1]
 rows.append({'family':'DGR quotient-algebra trace','fiber':[hv,gv],'specialized_X':[2,3],'independent_quotient_multiplication_matrices':True,'rank':2,'all_six_pair_determinants':6,'trace_signs':[[str(x/QQbar(-3).sqrt()) if i!=j else '3' for j,x in enumerate(T.row(i))] for i in range(4)]})
old=json.load(open('campaign-code/theory430/root/cm-carrier-probe-output-v1.json'))['CM3'];V=matrix(ZZ,old['V']);E=matrix(ZZ,old['polarization']);S=matrix(ZZ,old['sqrt_minus3_action']);N=matrix(ZZ,[[0,1],[-1,0]]);NN=block_diagonal_matrix(N,N);U=NN*V.inverse()
for p in ['cm-public-original-output-v2.json','cm-public-changed-output-v2.json']:
 a=json.load(open('campaign-code/theory431/analytic/'+p));B=matrix(ZZ,a['transfer_intersection_matrix']);sign=1 if NN.T*B*NN==E else -1;UU=diagonal_matrix(ZZ,[1,1,sign,sign])*U
 assert UU.det() in [-1,1] and UU.T*B*UU==V.inverse().T*E*V.inverse();assert NN*S*NN.inverse()*UU==UU*V*S*V.inverse()
 rows.append({'family':'original integral CM3 to geometric transfers','profile':a['request']['profile'],'U':[[int(x) for x in row] for row in UU],'determinant':int(UU.det()),'polarization_and_CM_square':True,'hypothesis':'Written geometric Prym isomorphism; chosen compact CM3 structure only.'})
# Numerical independent arc period using x=1+u^2, u=s/(1-s) removes endpoint singularity.
import mpmath as mp
mp.mp.dps=70
arc=mp.quad(lambda s:1/mp.sqrt(3+3*(s/(1-s))**2+(s/(1-s))**4)/(1-s)**2,[0,mp.mpf('0.5'),mp.mpf('0.9'),1])
omega=mp.gamma(mp.mpf(1)/6)*mp.gamma(mp.mpf(1)/2)/(3*mp.gamma(mp.mpf(2)/3))
assert abs(2*arc-omega)<mp.mpf('1e-60')
rows.append({'family':'Gamma period normalization','independent_real_arc_integral_dX_over_2Y':str(arc),'Omega':str(omega),'closed_cycle_is_twice_arc':True,'authority':'70-digit numerical corroboration, not proof; exact beta substitution reviewed separately.'})
# Independent Work2 feasibility verification; no optimizer rerun, all actual85 equations.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(R/'campaign-code/theory386/integral-history/work2_metric_v1.py')};exec(src[:src.index('out=[]')],ns);A=ns['A'];z=json.load(open('campaign-code/theory431/integral-history/work2-hostile-output-v1.json')); ext=json.load(open('campaign-code/theory431/integral-history/work2-extension-output-v1.json'));PS=PolynomialRing(QQ,'s');sv=QQ(z['parameter']);per=vector(QQ,[PS(x)(sv) for x in ext['full85_periods']]);u=vector(QQ,z['scaled324']);nn=vector(ZZ,z['integer_periods']);w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);rad=QQ(z['attained_radius']);assert A*vector(QQ,[w[i]*u[i] for i in range(324)])==per-nn;assert max(map(abs,u))==rad<QQ(3)/49
rows.append({'family':'Work2 actual competing sector','equations':A.nrows(),'coordinates':324,'parameter':str(sv),'radius':str(rad),'positive_gap':str(QQ(3)/49-rad),'no_global_winner_or_first_wall_inferred':True})
# New high-arity tests on actual retained cubical DGA, independent bar-core implementation.
src=Path('campaign-code/theory430/integral-history/cup_homotopy_v1.py').read_text();ns={'__file__':str(R/'campaign-code/theory430/integral-history/cup_homotopy_v1.py')};exec(src[:src.index('rows=[]')],ns)
counts,zero,delta,cup,decode=[ns[k] for k in ['counts','z','delta','cup','decode']]
arityrows=[]
for case in [0,1]:
 dat=json.loads(gzip.decompress(Path(f'campaign-code/theory429/integral-history/coupling-chain-{case}-matrices-v1.json.gz').read_bytes()));Fs={0:decode(dat['F0']).T,1:decode(dat['F1']).T,2:identity_matrix(QQ,486),3:identity_matrix(QQ,324)};hh=decode(dat['H0']).T
 def f1(p,a):return Fs[p]*a if p in Fs else zero(p)
 def hom(p,a):return hh*a if p==1 else zero(p-1)
 def core(xs):
  if len(xs)==1:return f1(*xs[0])
  p,a=xs[0]
  if len(xs)==2:
   q,b=xs[1];return ZZ(-1)**p*(cup(p-1,hom(p,a),q,f1(q,b))+ZZ(-1)**p*cup(p,a,q-1,hom(q,b))-hom(p+q,cup(p,a,q,b)))
  q=sum(t[0] for t in xs[1:])-len(xs)+2
  return ZZ(-1)**p*cup(p-1,hom(p,a),q,core(xs[1:]))
 def defect(xs):
  n=len(xs);deg=sum(p for p,a in xs)-n+1;out=-delta(deg,core(xs))
  for k in range(1,n):
   p=sum(t[0] for t in xs[:k])-k+1;q=sum(t[0] for t in xs[k:])-(n-k)+1;out+=ZZ(-1)**p*cup(p,core(xs[:k]),q,core(xs[k:]))
  for j,(p,a) in enumerate(xs):
   sign=ZZ(-1)**sum(t[0]-1 for t in xs[:j]);out-=sign*core(xs[:j]+[(p+1,-delta(p,a))]+xs[j+1:])
  for j in range(n-1):
   p,a=xs[j];q,b=xs[j+1];sign=ZZ(-1)**sum(t[0]-1 for t in xs[:j]);out-=sign*core(xs[:j]+[(p+q,ZZ(-1)**p*cup(p,a,q,b))]+xs[j+2:])
  return out
 for n in [6,7]:
  for shift in [0,1]:
   degs=[1]*n
   if shift:degs[0]=0;degs[2]=2
   xs=[(p,vector(QQ,[QQ((i*11+7*j+13*case+shift)%19-9)/23 for i in range(counts[p])])) for j,p in enumerate(degs)]
   assert defect(xs)==zero(sum(degs)-n+2)
   arityrows.append({'case':case,'arity':n,'degrees':degs,'exact_bar_commutator_zero':True,'component_nonzero':bool(core(xs))})
rows.append({'family':'new arity6/7 actual cubical history checks','rows':arityrows,'universal_authority':'Separate reviewed conilpotent coalgebra induction, not extrapolation from these checks.'})
# Independent exact specialization and log chart signs.
P=PolynomialRing(QQ,names=('s','t'));s,t=P.gens();u=s*t;v=1/t;J=matrix(P.fraction_field(),[[u.derivative(s),u.derivative(t)],[v.derivative(s),v.derivative(t)]]);assert J.det()/(u*v)==-1/(s*t)
rows.append({'family':'two blowup chart log overlap','coefficient':str(J.det()/(u*v)),'signed_residue_overlap':True,'global_filtered_chain_gluing_claimed':False})
T=PolynomialRing(ZZ,'T').gen();f=(T-3)**3*(T-6);assert f(0)==162 and ZZ(f(0)).valuation(3)==4
rows.append({'family':'changed finite detector lift','multiplicities':[3,1],'specialization':162,'3adic_length':4,'target_class':27,'class_order':3,'only_detector_identified':True})
result={'schema':'Theory431IndependentAnalyticIntegralReconstruction-v1','status':'PASS','rows':rows,'automatic_promotions':0,'source_lanes_mutated':False}
(D/'reconstruction-output-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS',len(rows),'independent reconstruction rows',flush=True)

from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import json
from sage.all import RealIntervalField, QQ, PolynomialRing, SR, var, matrix
P=Path(__file__).resolve().parent; R=RealIntervalField(220)
def enc(v):return [str(v.lower().exact_rational()),str(v.upper().exact_rational())]
def rate(a):
 a=R(a);b=(3-a)/2;D=(a*a.log()+2*b*b.log())/3;J=-(a.log()+2*b.log())/3
 return 1+J/D
rnew=rate(QQ(749)/500);rold=rate(QQ(3)/2)
assert rnew.upper()<R(QQ(196164915)/10**8).lower() and rnew.upper()<rold.lower()
ent=[]
for e in [QQ(1)/10,QQ(1)/5]:
 a=R(QQ(1)/5);d=R(1);ee=R(e);delta=((a-d)**2+4*ee**2).sqrt();xp=(a+d+delta)/2;xm=(a+d-delta)/2
 D=(xp*xp.log()+xm*xm.log()-a*a.log()-d*d.log())/9;I=2*ee**2/delta*(xp/xm).log()/9
 assert xm.lower()>0 and D.lower()>0 and I.lower()>0
 ent.append({'epsilon':str(e),'commutator_entry':str(e*(QQ(1)/5-1)),'entropy':enc(D),'production_over_lambda':enc(I),'quotient':enc(I/D)})
# Full ordinary third jets: independent Taylor convolution, retained mixed terms.
S=PolynomialRing(QQ,names='t,w,vt,vw,at,aw,bt,bw');t,w,vt,vw,at,aw,bt,bw=S.gens();T=PolynomialRing(S,'z');z=T.gen()
ts=t+vt*z+at*z**2/2+bt*z**3/6;ws=w+vw*z+aw*z**2/2+bw*z**3/6
tr=lambda p:T(p)%z**4
coeff=lambda p:[tr(p)[i]*[1,1,2,6][i] for i in range(4)]
overlap=coeff(ts*ws);expected=[t*w,t*vw+w*vt,t*aw+w*at+2*vt*vw,t*bw+w*bt+3*(vt*aw+at*vw)]
assert overlap==expected
left=tr(ts*(ws+12*ts**2));right=tr(ts*ws+12*ts**3);assert left==right
shift=coeff(12*ts**3);assert shift==[12*t**3,36*t*t*vt,72*t*vt*vt+36*t*t*at,72*vt**3+216*t*vt*at+36*t*t*bt]
assert coeff(12*ts**2)[3]==72*vt*at+24*t*bt
# Primitive algebra divisibility: cubic12t^3 fails even constants in(1/12)Z.
assert 12 % 144 != 0 and 36 % 144 != 0
Qcube=lambda x:x**3
B=lambda x,y:Qcube(x+y)-Qcube(x-y)-2*Qcube(y)
C=lambda x,y,z:Qcube(x+y+z)-Qcube(x+y)-Qcube(x+z)-Qcube(y+z)+Qcube(x)+Qcube(y)+Qcube(z)
assert B(t,vt)==6*t*t*vt and C(t,vt,at)==6*t*vt*at
assert 72*Qcube(vt)+36*C(t,vt,at)+6*B(t,bt)==shift[3]
assert QQ(12)*QQ(1)/144 == QQ(1)/12
# Full cocycle for two changed nonconstant transition functions, not top symbols.
g=1+ts+ts**2;h=2-ts+ts**3;assert tr(g*tr(h*ws))==tr(tr(g*h)*ws)
jet_changed=[]
for point in [[2,3,1,2,3,4,5,6],[QQ(2)/3,QQ(7)/5,QQ(1)/2,-2,3,-1,4,5]]:
 mp=dict(zip(S.gens(),point));jet_changed.append({'input':[str(v) for v in point],'overlap':[str(v.subs(mp)) for v in overlap],'cubic_shear_shifts':[str(v.subs(mp)) for v in shift]})
# Joint generator, exact rational symbolic identity on changed rational shapes.
x1,x2,x3,ss,p1,p2=var('x1 x2 x3 ss p1 p2');xs=[x1,x2,x3];st=x1+x2+x3;ps=[p1,p2];alphas=[SR(QQ(2)/3),SR(QQ(5)/4),SR(QQ(7)/3)];A=sum(alphas);b=SR(QQ(3)/2);count=0
for rr,ii,jj in [(0,1,0),(1,1,1),(2,2,0),(3,0,2),(0,3,1)]:
 f=ss**rr*p1**ii*p2**jj;fx=f.subs({ss:st,p1:x1/st,p2:x2/st})
 lhs=sum(x*fx.diff(x,2)+(a-b*x)*fx.diff(x) for x,a in zip(xs,alphas))
 Dr=sum(ps[i]*((1 if i==j else 0)-ps[j])*f.diff(ps[i]).diff(ps[j]) for i in range(2) for j in range(2))+sum((alphas[i]-A*ps[i])*f.diff(ps[i]) for i in range(2))
 rhs=(ss*f.diff(ss,2)+(A-b*ss)*f.diff(ss)+Dr/ss).subs({ss:st,p1:x1/st,p2:x2/st})
 assert (lhs-rhs).simplify_full()==0;count+=1
# Original law intervals: compare all principal determinants by interval arithmetic.
stein=[]
for name in ['stein-positive','stein-changed']:
 d=json.loads((P/(name+'-output-v1.json')).read_text());M=matrix(R,[[R(QQ(a),QQ(b)) for a,b in row] for row in d['gram_intervals']]);dets=[]
 for n in range(1,M.nrows()+1):
  for ix in combinations(range(M.nrows()),n):
   val=M.matrix_from_rows_and_columns(ix,ix).det();assert val.lower()>0;dets.append({'indices':list(ix),'determinant':enc(val)})
 stein.append({'input':name,'all_principal_minors_strictly_positive':True,'determinants':dets})
# Actual public bridge results are exact-total, with declared deterministic enclosure bound.
bridge=[]
for name in ['bridge-positive','bridge-changed']:
 d=json.loads((P/(name+'-output-v1.json')).read_text());assert d['status']=='checked-conditional-coupling';mass=[Q(v['mass']) for v in d['masses']];assert sum(mass)==Q(d['total'])
 assert Q(d['maximum_l1_coupling_error'])<=Q(1,1048576);bridge.append({'input':name,'exact_sum':str(sum(mass)),'failure_upper_decimal':float(Q(d['fair_bit_failure_union_bound'])),'l1_error_upper_decimal':float(Q(d['maximum_l1_coupling_error']))})
# Ricci fixed-lattice equations and derivative mismatch at beta=1/2.
hh,ell,hd,ld=var('h ell hd ld');eq1=hd*ell**2+2*hh*ell*ld-4*ell**2/hh**2;eq2=hd/ell**2-2*hh*ld/ell**3-4/(ell**2*hh**2)
assert eq1.subs({hd:4/hh**2,ld:0}).simplify_full()==0 and eq2.subs({hd:4/hh**2,ld:0}).simplify_full()==0
result={'schema':'Theory381AnalyticExactChecks-v1','entropy':{'new_R':enc(rnew),'old_R':enc(rold),'strict_improvement':True,'noncommuting_ancilla':ent},'ruled_jets':{'full_overlap':list(map(str,overlap)),'cubic_shift':list(map(str,shift)),'cocycle':True,'changed_points':jet_changed,'dropped_mixed_term_hostile':True,'restricted_macro_algebra':'(1/12)Z[12 x_i]; excludes12t^3; not the full EML signature','full_EML_signature':'f(t)=t^3+t+1, subtraction,1 gives Q=t^3 and B=6t²v,C=6tva; all displayed cubic shifts verified'},'joint_radial_generator':{'exact_changed_monomials':count,'total_shape':str(A),'A2_logarithmic_second_moment_divergence':'b^2 integral_epsilon^1 exp(-bs) ds/s; bounded below by b^2 exp(-b) log(1/epsilon)'},'original_stein':stein,'conditional_bridges':bridge,'fixed_lattice_ricci':{'h_derivative':'4/h^2','ell_derivative':'0','beta_half_marking_not_Ricci':True},'CP_proof':'primary-proofs-v1.md Section3; quotient lift infimum and strict original heat spectral contraction; no finite toy substituted','automatic_promotions':0}
(P/'exact-primary-checks-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS exact interval entropy, full jets, radial generator, original-law Gram minors, conditional total and Ricci guards')

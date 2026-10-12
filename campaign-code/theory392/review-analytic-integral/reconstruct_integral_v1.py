"""Review exact new certificates without rerunning historical searches."""
from pathlib import Path
from collections import Counter
from fractions import Fraction
from itertools import combinations
import gzip,json,sys,runpy
from sage.all import QQ,ZZ,GF,PolynomialRing,EllipticCurve,matrix,vector,sage_eval,gcd
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;P=R/'campaign-code/theory392/integral-history';sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
load=lambda n:json.load(gzip.open(P/n,'rt') if n.endswith('gz') else open(P/n))
out={'schema':'Theory392IndependentIntegralChecks-v1','automatic_promotions':0}
# Independently reconstruct the sphere's simplex incidences and oriented boundary.
s=load('actual-spherical-prisms-v2.json.gz');faces=[set()for _ in range(4)];bd=Counter()
def parity(p):return (-1)**sum(p[i]>p[j]for i in range(len(p))for j in range(i+1,len(p)))
for tet,c in zip(s['sphere3_tetrahedra'],s['oriented_coefficients']):
 assert len(set(tet))==4
 for k in range(4):faces[k].update(tuple(sorted(x))for x in combinations(tet,k+1))
 for i in range(4):
  f=tet[:i]+tet[i+1:];sf=sorted(f);bd[tuple(sf)]+=c*(-1)**i*parity([sf.index(v)for v in f])
assert not any(bd.values()) and len(faces[3])==len(s['sphere3_tetrahedra'])
assert list(map(len,faces))==s['sphere3_fvector']==[958,4774,7632,3816]
out['sphere_incidence']={'fvector':list(map(len,faces)),'oriented_boundary_zero':True,'distinct_tetrahedra':True,'topology_authority':'double-cone on boundary of stated prism ball reviewed separately'}
# Correct wavelet ranks at every newly published prefix and all35 start vertices.
f=load('four-colour-phase-wavelets-v2.json');n=0
for v in f['all35_phase_wavelets']:
 for z in v['tensor_levels']:
  m,k=z['levels'];assert z['tensor_detail_dimension']==2*2**m*3**k;n+=1
 for z in v['colours']:
  rr=z['branching'];H=matrix(QQ,z['contrasts']);G=H*H.transpose()/rr;assert G==matrix(QQ,z['Gram']) and H.rank()==rr-1
out['wavelet_rank']={'version':2,'start_vertices':35,'checked_prefix_rows':n,'first_tensor_detail_rank':f['all35_phase_wavelets'][0]['tensor_levels'][0]['tensor_detail_dimension'],'superseded_v1_missing_factor':2}
# Explicit saved finite Tate points, preserving the original embedding and marking.
a=load('artin-schreier-mod8-compatible-v1.json');Z=PolynomialRing(GF(3),'x');x=Z.gen();K=GF(3**12,'c',modulus=sage_eval(a['field_modulus'],locals={'x':x}));c=K.gen();tate=[]
for z in a['quotients']:
 E=EllipticCurve(K,[0,0,0,-1,K((z['j']+1)**2)])
 pt=lambda k:E([sage_eval(v,locals={'c':c})for v in z[k]])
 P8,Q8,P4,Q4=[pt(k)for k in ['P8','Q8','P4','Q4']];assert 2*P8==P4 and 2*Q8==Q4
 w=P8.weil_pairing(Q8,8);assert w.multiplicative_order()==8 and w**2==P4.weil_pairing(Q4,4)
 assert len({i*P8+j*Q8 for i in range(8)for j in range(8)})==64
 tate.append({'quotient':z['j'],'orders':[int(P8.order()),int(Q8.order())],'pairing_order':8,'marked_doubling_and_pairing_compatibility':True})
out['finite_Tate_marking']=tate
# W1 deRham class independently reconstructs the nonzero-restriction premise.
F=GF(4,'a');a0=F.gen();Z=PolynomialRing(F,'e');ee=Z.gen();W=Z.quotient(ee**10,'e');e=W.gen();v=e+a0*e**2+e**4;unit=1+v;form=(unit**-1) # derivative(v)=1 in characteristic2
odd=[i for i in range(1,10,2)if form[i]!=0];assert odd
out['Witt_restriction']={'odd_powers_surviving_mod_exact_W1_forms':odd,'dlog_coefficient':str(form),'reason':'In characteristic2 the exact derivatives of e^n have even exponent; a nonzero odd coefficient certifies non-exactness. W2 restriction proof is written, not executed.'}
# Same source probability through the reciprocal chart: exact symbolic integration.
import sympy as sp
z,u=sp.symbols('z u');rho=(1-z*z)**2*(1-u*u);norm=sp.integrate(rho,(z,-1,1),(u,-1,1))*2;num=sp.integrate(sp.integrate(rho,(u,z,1)),(z,0,1))*2
assert norm==sp.Rational(128,45) and sp.factor(num/norm)==sp.Rational(73,512)
out['source_cube_probability']={'normalizer':str(norm),'event_probability':str(num/norm),'uniform_probability':'1/8'}
# Work2 actual period matrices loaded as necessary immutable input; no old search replay.
t=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(t[:t.index('out=[]')],ns);A,Ar,rr=[ns[k]for k in ['A','Ar','rows']];weights=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(weights)
pts=load('work2-pivot-samples-v1.json.gz')['points'];checks=[]
for point in pts:
 period=vector(QQ,point['radius']['periods']);rad=QQ(point['radius']['feasible_radius']);energies=[]
 for rec in point['sector_metrics']:
  uu=vector(QQ,rec['scaled_minimizer']);lam=vector(QQ,rec['equality_multipliers']);rhs=period-vector(QQ,rec['integer_periods']);gr=2*uu+B.transpose()*lam;active=dict(rec['active_bounds']);free=[i for i in range(324)if i not in active]
  assert A*matrix.diagonal(weights)*uu==rhs and max(map(abs,uu))<=rad
  assert all(gr[i]==0 for i in free) and all(sg*gr[i]<=0 and uu[i]==sg*rad for i,sg in active.items())
  assert uu*uu==QQ(rec['energy']);energies.append(uu*uu)
 assert [i for i,en in enumerate(energies)if en==min(energies)]==point['best_indices']==[40]
 checks.append({'parameter':point['t'],'complete_secondary_certificate_count':len(energies),'winner':40,'all_periods_KKT_energies_exact':True,'primary_enumeration_audit':'new stored exhaustive status and original solver code reviewed; enumeration not rerun here'})
out['Work2_secondary_certificates']=checks
new=load('work2-after163-v1.json');Z=PolynomialRing(QQ,'t');t=Z.gen();us=vector(Z,[sage_eval(v,locals={'t':t}) for v in new['new_u']]);uw=vector(Z,[QQ(x)+(t-281)*(QQ(y)-QQ(x))for x,y in zip(pts[0]['sector_metrics'][40]['scaled_minimizer'],pts[1]['sector_metrics'][40]['scaled_minimizer'])]);g=Z.zero()
for i in range(324):
 for j in range(i+1,324):
  minor=us[i]*uw[j]-us[j]*uw[i]
  if minor:g=gcd(g,minor)
  if g.degree()==0:break
 if g and g.degree()==0:break
assert g and g.degree()==0
rhs=vector(QQ,new['integral_rhs']);fill=vector(QQ,new['integral_filler']);d=matrix(QQ,324,486,{(i,j):q for j in range(486)for i,q in C.delta(2,{j:1}).items()});assert d*fill==rhs and A*rhs==0
out['Work2_new_face']={'all_marked_periods_zero_for_integral_increment':True,'full_486_filler_verified':True,'Gram_minors_polynomial_gcd':str(g),'Gram_positive_all_real_for_declared_affine_pair':True,'winner_globality_guard':'Algebraic interpolation is not a global optimizer claim outside the checked samples.'}
(D/'integral-independent-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))

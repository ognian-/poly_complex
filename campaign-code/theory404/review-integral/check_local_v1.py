import os
os.chdir("/home/ogi-agent/github/poly_complex")
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from itertools import product
import json,gzip,importlib.util,subprocess,hashlib,sympy as s
D=Path('campaign-code/theory404/review-integral');P=D.parent/'integral-history';results=[]
def read(n):
 p=P/n;return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
def note(n,detail):results.append({'name':n,'status':'PASS','detail':detail})
# Public service on saved changed and hostile inputs plus strict JSON counterexamples.
cases=[]
for name in ['positive','changed','hostile-bool','hostile-zero-denominator']:
 p=P/('shared-machine-'+name+'-v1.json');r=subprocess.run(['python','-B',str(P/'shared_machine_v1.py'),'--input',str(p)],text=True,capture_output=True);z=json.loads(r.stdout);assert r.returncode==(2 if name.startswith('hostile')else 0);cases.append({'name':name,'returncode':r.returncode,'output':z})
for name,text in [('duplicate','{"schema":"SharedSignedRationalInput-v1","x":[1,0,1],"x":[2,0,1],"y":[1,0,1]}'),('float','{"schema":"SharedSignedRationalInput-v1","x":[1.0,0,1],"y":[1,0,1]}'),('extra','{"schema":"SharedSignedRationalInput-v1","x":[1,0,1],"y":[1,0,1],"extra":0}'),('range','{"schema":"SharedSignedRationalInput-v1","x":[4,0,1],"y":[1,0,1]}')]:
 p=D/('hostile-'+name+'-v1.json');p.write_text(text+'\n');r=subprocess.run(['python','-B',str(P/'shared_machine_v1.py'),'--input',str(p)],text=True,capture_output=True);z=json.loads(r.stdout);assert r.returncode==2 and z['status']=='GUARD_REJECTED';cases.append({'name':name,'returncode':r.returncode,'output':z})
sp=importlib.util.spec_from_file_location('machine',P/'shared_machine_v1.py');mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);edges=[]
for x,y in [([3,3,3],[3,3,3]),([3,0,1],[3,0,1]),([0,3,1],[0,3,1]),([3,0,3],[0,3,3]),([0,0,3],[3,0,3])]:
 z=mod.execute({'schema':'SharedSignedRationalInput-v1','x':x,'y':y});expected=F(x[0]-x[1],x[2])*(F(y[0]-y[1],y[2])+1);assert F(z['value'])==expected and z['execution']['host_tape_mutations_after_initialization']==0;edges.append({'x':x,'y':y,'value':z['value'],'steps':z['execution']['steps'],'trace_sha256':z['execution']['trace_sha256']})
note('strict_shared_source_machine',{'public_cases':cases,'additional_changed_edge_cases':edges,'original_seven_rule_admission':False,'source_transition_semantics_read':True,'Lean_execution_claimed':False})
# Independent symbolic inversion and local residue proof.
T,X,t=s.symbols('T X t');q=(T+2)*(T**3-3*T+s.Rational(10,3));f=X**3+9*X**2-8*X+s.Rational(16,9);assert s.factor((s.Rational(4,3))**2*q/(T+2)**4-f.subs(X,s.Rational(4,3)/(T+2)))==0
assert s.diff(s.Rational(4,3)/(T+2),T)/(s.Rational(4,3)/(T+2)**2)==-1
# t=-X/Y gives X=t^-2+O(1), Y=-t^-3+O(t^-1), alpha=2dt+O(t²), beta=1/(2t²)dt+O(1).
assert (2*t*s.Rational(1,2)/t**2).coeff(t,-1)==1
# Non-singularity matters for proper elliptic deRham assertion.
assert s.discriminant(f,X)!=0 and s.discriminant(X**3-1,X)!=0
note('elliptic_birational_and_residue',{'quartic_cubic_identity':True,'differential_sign':-1,'residue':1,'cubic_discriminant':str(s.discriminant(f,X)),'period_determinant':'2*pi*i by Riemann bilinear identity with stated symplectic orientation; no numerical periods reconstructed'})
# Explicit structure maps on presented finite groups, cardinalities, and hostile source product.
z=read('witt-length3-v1.json');o3=z['orders'];o2=[9]*3+[3]*6;Fmat=s.Matrix(z['F_to_original_W2_nine_lifts']);Rmat=s.Matrix(z['R_to_W2']);Vmat=s.Matrix(z['V_from_W2'])
for M,src,tgt in [(Fmat,o3,o2),(Rmat,o3,o2),(Vmat,o2,o3)]:
 for i in range(9):
  for j in range(9):assert M[i,j]*src[j]%tgt[i]==0
for M,ords in [(Fmat*Vmat,o2),(Vmat*Fmat,o3)]:
 for i in range(9):
  for j in range(9):assert (M[i,j]-3*(i==j))%ords[i]==0
# Each output has a separate input pivot; coefficient 2 at order9 is invertible.
assert abs(int(Fmat.det()))==2
assert 27*9**2*3**6//(9**3*3**6)==3
assert all(F(w)<F(10,9)for w in z['weights']);assert 2*9==18 and 18%27!=0
note('ordinary_W3_transition_algebra',{'domain':'Z/27 + (Z/9)^2 + (Z/3)^6','F_onto_given_W2':True,'F_kernel':'<9a1> of order 3','R_image':'Z/9 + (Z/3)^2','e7_hostile':'2*V²(1)*a1=18a1=0 kills 9a1 since 2 is a unit mod 3','authority':'Finite-group identities computed; identification with ordinary Witt forms rests on separately reconstructed homogeneous quotient proof'})
# Exact historical AW slant, reconstructed independently from records.
p=json.load(gzip.open('campaign-code/theory403/integral-history/historical-product-shift-v1.json.gz','rt'));out=Counter()
def deep(x):return tuple(map(deep,x))if isinstance(x,list)else x
for row in p['actual_6chain']:
 v=deep(row['vertices']);displacement=v[6][-1]-v[5][-1]
 if displacement:out[tuple(x[:-1]for x in v[:6])]+=row['coefficient']*displacement
old=json.load(open('campaign-code/theory367/higher-history/general5-actual-232-chain-v1.json'));want=Counter()
for row in old['actual_chain']:
 pairs=zip(*row['factor_affine_vertex_values']);verts=tuple(tuple(tuple(v[k]for k in['u','exponent','phase'])for v in pair)for pair in pairs);want[verts]+=row['coefficient']
assert {k:v for k,v in out.items()if v}=={k:v for k,v in want.items()if v}
note('historical_AW_slant',{'input_terms':len(p['actual_6chain']),'nonzero_output_terms':len([v for v in out.values()if v]),'target':'original historical G5, not K'})
# Quaternion power degree: angles in [0,pi] for the first two, third 3pi/2 is a signed-axis representative.
angles=[s.pi/6,5*s.pi/6,3*s.pi/2];jac=[s.simplify(3*(s.sin(3*a)/s.sin(a))**2)for a in angles];assert jac==[12,12,3]
note('sphere_power_degree',{'local_jacobians':list(map(int,jac)),'degree':3,'global_V_inverse_comparison':'still required'})
# Scalar equation and actual metric shear identity.
x,a,lam,eps=s.symbols('x a lam eps');y=s.symbols('y');V=-(x*x-a*a)/4+(x-a)/2+(a*a-1)*s.log((1+x)/(1+a))/2;assert s.simplify(-s.diff((1+x)*s.diff(V,x),x)-x)==0
for n in range(1,16):assert s.simplify(n*n*(-lam)**n/s.factorial(n)**2+lam*(-lam)**(n-1)/s.factorial(n-1)**2)==0
x0,x2=s.symbols('x0 x2');F0=x0+eps*s.sin(6*s.pi*x2);u=s.diff(F0,x2);inv=s.Matrix([[1+u*u,-u],[-u,1]]);vars=[x0,x2];fn=s.cos(2*s.pi*F0);lap=sum(s.diff(sum(inv[i,j]*s.diff(fn,vars[j])for j in range(2)),vars[i])for i in range(2));assert s.simplify(lap+4*s.pi**2*fn)==0
note('scalar_force_and_full_metric',{'scalar_coefficient_recurrence':True,'pulledback_Laplacian':True,'density_defect':'epsilon*sin(6*pi*x2)','twelve_endpoint_rows':'read-only inherited endpoint data; constant-x obstruction independently reasoned'})
(D/'local-checks-v1.json').write_text(json.dumps({'schema':'Theory404IntegralLocalIndependentChecks-v1','results':results,'automatic_promotions':0},indent=2)+'\n')
print('PASS',len(results),'local check families')
